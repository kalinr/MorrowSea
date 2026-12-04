#!/usr/bin/env python3
"""Build play.html, a single self-contained page for reading and playing the
game in a browser, from the markdown in game/.

Usage: python3 tools/build.py     (needs: pip install markdown)
"""
import html
import json
import re

import markdown

from morrow import (BOOKS, COMMENT_RE, GAME, ROOT, ROUTES, all_entries,
                    find_links, read_rules, segments)

TEMPLATE = ROOT / "tools" / "play-template.html"
OUT = ROOT / "play.html"
EYE = ('<svg class="eye" viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z" '
       'fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="3.2" fill="currentColor"/></svg>')

md = markdown.Markdown(extensions=["tables"])


def linkify(text, context):
    """Wrap every link in an <a> the page knows how to follow."""
    out, pos = [], 0
    for ln in find_links(text, context):
        attrs = f'class="ln {ln.kind}" data-k="{ln.kind}" data-t="{ln.target}"'
        if ln.kind == "same":
            attrs += f' data-b="{context}"'
        out.append(text[pos:ln.start])
        out.append(f"<a {attrs}>{html.escape(ln.text)}</a>")
        pos = ln.end
    out.append(text[pos:])
    return "".join(out)


def to_html(text, context):
    # Kalin's ((comments)) become highlighted notes, and nothing inside them is linked.
    notes = []

    def hold(m):
        notes.append(" ".join(m.group(1).split()))
        return f"KCOMMENT{len(notes) - 1}KCOMMENT"

    md.reset()
    out = md.convert(linkify(COMMENT_RE.sub(hold, text), context))
    out = re.sub(r"KCOMMENT(\d+)KCOMMENT",
                 lambda m: f'<mark class="kc">{html.escape(notes[int(m.group(1))])}</mark>', out)
    return out.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")


def body_html(body, context):
    parts = []
    for kind, label, text in segments(body):
        inner = to_html(text, context)
        if kind == "silent":
            parts.append(f'<details class="silent"><summary>{EYE}<span>{html.escape(label)}</span></summary>'
                         f'<div class="sb">{inner}</div></details>')
        else:
            parts.append(inner)
    return "".join(parts)


def section(path, context, skip_title=True):
    text = path.read_text(encoding="utf-8")
    if skip_title:
        text = re.sub(r"\A# .*\n", "", text)
    return to_html(text, context)


def main():
    books = all_entries()
    wb = {e.id: e for e in books["wb"]}
    data = {
        "books": [{"k": k, "name": name,
                   "entries": [{"id": e.id, "t": e.title, "h": body_html(e.body, k)} for e in books[k]]}
                  for k, _, name in BOOKS],
        "rules": [{"n": n, "t": t, "h": to_html(b, "rules")} for n, t, b in read_rules()],
        "start": section(GAME / "start-here.md", "start"),
        "comp": section(GAME / "components.md", "rules"),
        "places": [{"n": n, "name": wb[str(n)].title, "routes": r} for n, r in ROUTES.items()],
        "map": (GAME / "map.svg").read_text(encoding="utf-8"),
    }
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    page = TEMPLATE.read_text(encoding="utf-8").replace("__DATA__", blob)
    OUT.write_text(page, encoding="utf-8")
    n = sum(len(b["entries"]) for b in data["books"])
    print(f"Wrote {OUT.relative_to(ROOT)}: {n} entries, {len(data['rules'])} rule cards, {len(page) // 1024} KB")


if __name__ == "__main__":
    main()
