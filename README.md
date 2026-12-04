# The Morrow Sea

A co-op, story-first exploration game in the spirit of Sleeping Gods. Each player is one character with their own storybook; a shared World Book covers everything else. Print-and-play, 1 to 4 players. Act I, the starting island, is drafted and playable.

## Play it

Open **play.html** in any browser (double-click it in your folder; it works offline). It starts at the Start Here card. From there:

- **Read the Prologue**, then each character's entry 0.
- Tap **Go to 101**, **World Book 3** and the like to follow the story. **Look up C1** and **your own book** ask whose book you mean.
- Silent boxes stay closed until you tap them.
- **Take Rule card 4** opens the card and marks it in play. **Rules** lists every card.
- **Map** lets you explore a place as any character: it opens their own entry if they have one, otherwise the World Book's.
- The **Calm** strip at the top is the island's clock. Tap it to move the marker at the end of each round; it shows the tide and any Calm event. Your place on the track and your rule cards are kept in that browser. **New game** on the Start page clears them.

## What's where

```
play.html        the game as one page (built; don't edit by hand)
game/            only what a player sees
  start-here.md    the Start Here card, character card fronts, starting stats
  rule-cards.md    Rule cards 1 to 13
  books/           the World Book and the four character books, in entry order
  components.md    decks, unique cards, conditions, sheets
  map.svg          the island's route sketch
notes/           design: vision, world bible, Act I outline, crossovers,
                 rules reasoning, writers' notes, playtest reports
  outlines/        candidate outlines for the rest of the story
tools/           check.py (link checker), build.py (makes play.html)
```

## Comments

Put a comment anywhere in `game/` or `notes/` in double parentheses, right after the text it's about: `((this feels too long))`. Commit and push, then ask Claude to check comments. Each comment shows as a highlighted note in play.html until it's dealt with; Claude deletes it once handled, or answers beside it as `((Claude: ...))`.

## Working on it

```
pip install markdown
python3 tools/check.py     # every link must land; exits 1 if not
python3 tools/build.py     # rebuilds play.html
```

See CLAUDE.md for the entry format and house rules.
