# Working on the Morrow Sea

Kalin directs and edits; Claude drafts. This repo is the source of truth for the game. The claude.ai Project "Board Game" keeps only a pointer here and frozen history (the pre-playtest archive, rules v0.1, the cycle 1–2 changelog).

## Layout

- `game/` is only what a player sees. Design talk, change notes and reasoning go in `notes/`, never in `game/`.
- `notes/` holds the design doc, world bible, Act I outline, crossover contract, rules reasoning, writers' notes per book, and playtest reports.
- `notes/outlines/` holds Kalin's candidate outlines for the rest of the story, one per chat. Writing one? Read `notes/outlines/README.md` first.
- `play.html` is built by `tools/build.py` from `game/`. Never edit it by hand.

## Kalin's comments

Kalin leaves comments inline, in double parentheses, anywhere in game/ or notes/: `((this feels too long))`. `python3 tools/check.py` lists every open one with its file and line, and the Play page shows them as highlighted notes. When asked to check comments:

1. `git pull`, then run the checker to list them.
2. Read only the lines around each one, and do what it asks.
3. Delete the comment once it's handled. To ask something back, leave `((Claude: your question))` beside it and leave his comment in place.
4. Commit, push and republish, then tell him in a line or two what each comment led to.

Never write a comment of your own except to answer one of his.

## Every change

0. `git pull` first: Kalin may have pushed edits or comments from his computer or phone.
1. Edit the markdown with small, targeted edits.
2. `python3 tools/check.py` must say OK. Read its warnings too.
3. `python3 tools/build.py`, and commit play.html with the change so it opens from a local clone.
4. If the change touches shared names, codes or keywords, update `notes/act-1-crossovers.md`. If it settles an open question, update the note that asked it.
5. Republish the Play artifact if Kalin is playing from it.

## Entry format

One book per file in `game/books/`, entries in number order (0, places 1–10, follow-ups 100+, farewell 198, then crossover codes C1…).

```
## 101 · The counting-house      <- number, then an optional " · title"

Story text in markdown. **Bold** for instructions. Choices are a list:

- **I go in.** Reason for. But reason against. **Go to 102.**

::: silent
*Silent box text, read to yourself.*
:::

::: silent entry
*A whole entry read silently.*
:::

::: silent Read to yourself, then choose
- **"Once."** ...
:::
```

The checker and the Play page recognise these phrases as links, so keep them exact:

- `Go to 102` / `go to 102`: the same book.
- `World Book 120`, `World Book entry 0`: the World Book.
- `look up C3`: a crossover, in whichever character book has it.
- `entry 198 in your own book`: the reader's own book.
- `entry 6` (inside a character book): the same book.
- `Rule card 4`: a rule card.

## House rules for writing

The full list is in `notes/world-bible.md` under Writing rules. The ones that break most often:

- First person, present tense; clear on one hearing; dialogue and lyrics in full.
- Every choice gives a reason for and a reason against.
- Public names only in text read aloud: "the carpenter", never his secret.
- Crossovers never say who or why. Secret marks live inside silent boxes.
- Ask questions; don't preach. Children are people, not plot devices.
- Kalin approves new names and lore before they go into the world bible; until then, list them under "Proposed names and lore" in the outline that introduces them.
