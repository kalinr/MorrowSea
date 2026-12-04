#!/usr/bin/env python3
"""Check the game's links: every "go to", World Book reference, crossover code,
"your own book" lookup and rule card must land somewhere real.

Usage: python3 tools/check.py        (exit code 1 if anything is broken)
"""
import sys
from collections import defaultdict

from morrow import (BOOK_NAMES, CALM_EVENTS, CHARACTERS, GAME, all_entries,
                    find_links, open_comments, read_rules, segments,
                    strip_comments)


def main():
    errors, warnings = [], []
    books = all_entries()
    ids = {k: {} for k in books}
    for key, entries in books.items():
        for e in entries:
            if e.id in ids[key]:
                errors.append(f"{BOOK_NAMES[key]} {e.id}: duplicate entry (line {e.line})")
            ids[key][e.id] = e

    rules = {n for n, _, _ in read_rules()}
    if rules != set(range(1, 14)):
        errors.append(f"rule cards found: {sorted(rules)}, expected 1 to 13")

    incoming = defaultdict(set)
    looked_up = set()
    own_targets = set()
    n_links = 0

    def check(text, context, where):
        nonlocal n_links
        for ln in find_links(strip_comments(text), context):
            n_links += 1
            t = ln.target
            if ln.kind == "same":
                if t not in ids[context]:
                    errors.append(f"{where}: '{ln.text}' but {BOOK_NAMES[context]} has no {t}")
                incoming[(context, t)].add(where)
            elif ln.kind == "wb":
                if t not in ids["wb"]:
                    errors.append(f"{where}: '{ln.text}' but the World Book has no {t}")
                incoming[("wb", t)].add(where)
            elif ln.kind == "own":
                own_targets.add(t)
                missing = [BOOK_NAMES[c] for c in CHARACTERS if t not in ids[c]]
                if len(missing) == len(CHARACTERS):
                    errors.append(f"{where}: '{ln.text}' but no character book has {t}")
                elif missing:
                    warnings.append(f"{where}: '{ln.text}' is missing from {', '.join(missing)}")
            elif ln.kind == "cross":
                looked_up.add(t)
                if not any(t in ids[c] for c in CHARACTERS):
                    errors.append(f"{where}: '{ln.text}' but no character book has {t}")
            elif ln.kind == "rule":
                if int(t) not in rules:
                    errors.append(f"{where}: '{ln.text}' but there is no Rule card {t}")

    for key, entries in books.items():
        for e in entries:
            where = f"{BOOK_NAMES[key]} {e.id}"
            try:
                segments(e.body)
            except ValueError as err:
                errors.append(f"{where}: {err}")
            check(e.body, key, where)
    check((GAME / "start-here.md").read_text(encoding="utf-8"), "start", "Start Here")
    for n, _, body in read_rules():
        check(body, "rules", f"Rule card {n}")

    for c in CHARACTERS:
        for code in ids[c]:
            if code.startswith("C") and code not in looked_up:
                warnings.append(f"{BOOK_NAMES[c]} {code}: nothing looks it up")

    for key, entries in books.items():
        for e in entries:
            if (e.id.startswith("C") or (e.id.isdigit() and int(e.id) <= 10)
                    or (key == "wb" and e.id in CALM_EVENTS)
                    or (key != "wb" and e.id in own_targets)):
                continue
            if not incoming[(key, e.id)]:
                warnings.append(f"{BOOK_NAMES[key]} {e.id}: nothing links here")

    total = sum(len(v) for v in books.values())
    print(f"{total} entries in {len(books)} books, {n_links} links checked.")
    for key, entries in books.items():
        print(f"  {BOOK_NAMES[key]}: {len(entries)} entries")
    comments = list(open_comments())
    if comments:
        print(f"{len(comments)} open comment(s) from Kalin:")
        for path, line, text in comments:
            print(f"  {path}:{line}  (({text}))")
    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"ERROR: {e}")
    print("OK" if not errors else f"{len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
