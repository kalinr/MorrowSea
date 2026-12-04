"""Shared helpers for the Morrow Sea tools: read the game's markdown into
entries and rule cards, and find the links between them.

Entry format (see CLAUDE.md):
    ## 101 · The counting-house      <- number, optional " · title"
    ::: silent                        <- silent box, closed by a line ":::"
    ::: silent entry                  <- a whole silent entry
    ::: silent Read to yourself, then choose   <- custom label
"""
import re
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GAME = ROOT / "game"
BOOK_DIR = GAME / "books"

# (key, file, display name): the World Book first, then the characters in Start Here order.
BOOKS = [
    ("wb", "world-book.md", "World Book"),
    ("mother", "mother-and-minnow.md", "The mother and Minnow"),
    ("carpenter", "carpenter.md", "The carpenter"),
    ("casimir", "casimir.md", "Casimir"),
    ("tamsin", "tamsin.md", "Tamsin"),
]
CHARACTERS = [key for key, _, _ in BOOKS[1:]]
BOOK_NAMES = {key: name for key, _, name in BOOKS}

# The starting island's routes, matching game/map.svg.
ROUTES = {1: [2, 3, 8], 2: [1, 10], 3: [1, 4], 4: [3, 5, 8], 5: [4, 6],
          6: [5, 7, 8], 7: [6, 9], 8: [1, 4, 6, 9], 9: [7, 8, 10], 10: [2, 9]}

# World Book entries reached from the Calm track on the world sheet, not by a link.
CALM_EVENTS = {"182", "184", "187", "190", "193"}

ENTRY_RE = re.compile(r"^## (C?\d+)(?: · (.+?))?\s*$")
RULE_RE = re.compile(r"^## Rule card (\d+): (.+?)\s*$")
FENCE_OPEN_RE = re.compile(r"^::: silent(?: (.+?))?\s*$")
FENCE_CLOSE = ":::"

# Kalin's inline comments: ((like this)), anywhere in game/ or notes/.
COMMENT_RE = re.compile(r"\(\((.+?)\)\)", re.S)

# One pass, most specific first, so "go to World Book 120" links the World Book.
LINK_RE = re.compile(
    r"World Book entry (?P<wbe>\d+)"
    r"|World Book (?P<wb>\d+)"
    r"|entry (?P<own>\d+) in (?:your|their) own book"
    r"|look up (?P<cross>C\d+)"
    r"|Rule card (?P<rule>\d+)"
    r"|[Gg]o to (?P<go>\d+)\b"
    r"|\bentry (?P<entry>\d+)\b"
)


@dataclass
class Entry:
    book: str
    id: str
    title: str
    body: str
    line: int


@dataclass
class Link:
    kind: str     # same | wb | own | cross | rule
    target: str
    start: int
    end: int
    text: str = field(default="")


def read_book(key):
    """Return the entries of one book, in file order."""
    file = dict((k, f) for k, f, _ in BOOKS)[key]
    lines = (BOOK_DIR / file).read_text(encoding="utf-8").splitlines()
    entries, cur, buf = [], None, []
    for n, line in enumerate(lines, 1):
        m = ENTRY_RE.match(line)
        if m:
            if cur:
                cur.body = "\n".join(buf).strip()
                entries.append(cur)
            cur, buf = Entry(key, m.group(1), m.group(2) or "", "", n), []
        elif cur:
            buf.append(line)
    if cur:
        cur.body = "\n".join(buf).strip()
        entries.append(cur)
    return entries


def read_rules():
    """Return [(number, title, body)] from game/rule-cards.md."""
    lines = (GAME / "rule-cards.md").read_text(encoding="utf-8").splitlines()
    cards, cur, buf = [], None, []
    for line in lines:
        m = RULE_RE.match(line)
        if m:
            if cur:
                cards.append((cur[0], cur[1], "\n".join(buf).strip()))
            cur, buf = (int(m.group(1)), m.group(2)), []
        elif cur:
            buf.append(line)
    if cur:
        cards.append((cur[0], cur[1], "\n".join(buf).strip()))
    return cards


def segments(body):
    """Split a body into [(kind, label, text)], kind 'text' or 'silent'.
    Raises ValueError on a nested or unclosed silent fence."""
    out, buf, label, inside = [], [], None, False
    for line in body.splitlines():
        m = FENCE_OPEN_RE.match(line)
        if m:
            if inside:
                raise ValueError("silent box opened inside another")
            out.append(("text", None, "\n".join(buf)))
            buf, inside, label = [], True, m.group(1)
        elif line.strip() == FENCE_CLOSE:
            if not inside:
                raise ValueError("':::' with no open silent box")
            out.append(("silent", silent_label(label), "\n".join(buf)))
            buf, inside = [], False
        else:
            buf.append(line)
    if inside:
        raise ValueError("silent box never closed")
    out.append(("text", None, "\n".join(buf)))
    return [s for s in out if s[2].strip()]


def silent_label(label):
    if not label:
        return "Silent box: read to yourself"
    if label == "entry":
        return "Silent entry: read all of it to yourself"
    return "Silent box: " + label[0].lower() + label[1:]


def find_links(text, context):
    """Yield Links in text. context is a book key, 'start' (Start Here) or
    'rules' (rule cards, where only rule-card references are links)."""
    for m in LINK_RE.finditer(text):
        g = m.groupdict()
        if g["rule"]:
            kind, target = "rule", g["rule"]
        elif context == "rules":
            continue
        elif g["wbe"] or g["wb"]:
            kind, target = "wb", g["wbe"] or g["wb"]
        elif g["own"]:
            kind, target = "own", g["own"]
        elif g["cross"]:
            kind, target = "cross", g["cross"]
        elif context == "start":
            continue
        else:
            kind, target = "same", g["go"] or g["entry"]
        yield Link(kind, target, m.start(), m.end(), m.group(0))


def all_entries():
    return {key: read_book(key) for key, _, _ in BOOKS}


def strip_comments(text):
    """Text with every ((comment)) removed, so comments never count as links."""
    return COMMENT_RE.sub("", text)


def open_comments():
    """Yield (path relative to the repo, line number, comment text) for every
    ((comment)) in game/ and notes/."""
    for path in sorted([*GAME.rglob("*.md"), *(ROOT / "notes").rglob("*.md")]):
        text = path.read_text(encoding="utf-8")
        for m in COMMENT_RE.finditer(text):
            line = text.count("\n", 0, m.start()) + 1
            yield path.relative_to(ROOT), line, " ".join(m.group(1).split())
