# Rules: design notes (core rules v0.3)

The player-facing text lives in game/start-here.md and game/rule-cards.md. This file holds the reasoning around it. Nobody reads the rules before playing: players read the Start Here card and the character card fronts, and every other rule is a card the story hands out the first time it's needed. Numbers are still being tuned by playtesting.

Changes from v0.1, after the first two playtests: the Calm basics and "Go to N" moved onto Start Here and Rule card 1, help is a flat +1, XP costs start at 2, every card has its own text, Rule card 11 arrives at the first Calm event, bargains take a whole tide, and the quiet-marker rule was dropped because no entry used it. v0.3 (cycle 2): Rule cards 10 and 11 now say that Act I ends once, for everyone, and that the bargain which ends it doesn't move the Calm marker. (v0.1 is kept in the claude.ai Project as design/03-core-rules-v0.1.md.)

## Character card fronts

Everyone reads every front, so a front shows only what anyone on the island could know. Each character's secret waits in a silent box in their opening, entry 0. Every character has one, so nobody can guess whose matters most. The back of the card is the character sheet.

## When each card arrives

The story hands out each rule card the first time it's needed. If an entry names a card the table already has, they skip it. Character books add their own "Take Rule card N" lines wherever their entry is the first place a rule is needed (2 checks, 3 damage or conditions, 4 items, 5 marks, 6 meeting another character, 8 markets, 9 XP, 10 a bargain). A battle hands out Rule cards 2, 3 and 7 together, since every round is a check and a failed round costs health.

| Card | Teaches | Handed out in Act I |
| --- | --- | --- |
| Start Here | Setup, the Calm marker at 0, reading aloud, silent boxes, "Go to N", skipping duplicate cards | Before play |
| 1 | Turns, actions, visits, free actions, the end of the round, Calm events | After every opening has been read |
| 2 | Checks, help, retries | The first check: World Book 3, 6, 7, 8, 9, 150, 153, 187, and character books |
| 3 | Health, 0 health, conditions, rest | The first damage or condition: World Book 6, 7, 8, 112, 153, 184, 187, and character books |
| 4 | Items and companions | The first item gained: the mother's 101; World Book 5, 6, 8, and character books |
| 5 | Marks and keywords | The first mark: the openings, and character books |
| 6 | Meeting other characters | The first time two characters share a place (Rule card 1 says so), and character books |
| 7 | Battles | The first battle (with 2 and 3): World Book 112, 184, and character books |
| 8 | Gold and markets | The first market or pooled gold: World Book 1, 6, 111, 151 |
| 9 | Experience | The first XP: World Book 3, 7, 9, 112, 154, 184, and character books |
| 10 | Bargains | The first time anyone wades out to the stone: World Book 120, or Casimir's 104 |
| 11 | The Calm | The first Calm event: World Book 182 |
| 12 | Sailing | The end of Act I: World Book 199, read once for the whole table |
| 13 | Saving | The back of the Start Here card |

## Odds

The chance that a check succeeds, by attribute plus bonuses (help, item, companion) against the target, with the current Fate deck (two 1s, three 2s, four 3s, five each of 4, 5 and 6, four 7s, two 8s; average 4.6).

| Attribute + bonuses | vs 6 | vs 7 | vs 8 | vs 9 | vs 10 |
| --- | --- | --- | --- | --- | --- |
| 1 | 53% | 37% | 20% | 7% | 0% |
| 2 | 70% | 53% | 37% | 20% | 7% |
| 3 | 83% | 70% | 53% | 37% | 20% |
| 4 | 93% | 83% | 70% | 53% | 37% |
| 5 | 100% | 93% | 83% | 70% | 53% |
| 6 | 100% | 100% | 93% | 83% | 70% |

## Targets in the World Book for Act I

- Hob (3), Mind or Spirit 8: the gate on the main boat route. A Mind 3 character alone has 53%, and 70% with help.
- The Refusers (9): the truth is Spirit 7, a lie is Mind 9. The honest road is no longer the long shot for the low-Spirit characters who have something to confess.
- The sea caves (7), Spirit 8, and now a choice rather than forced. The sail (8), the rope (6), Build (150) and rowing (153): Body 8.
- Crowds: the town meeting is a Mind battle, strength 8, resolve 3; the leftover argument in the fish market (112) is resolve 2.

## Help

Help was +1 for each other character present, which swung every target by up to 3 with player count: a four-player table passed Hob and rowing almost automatically, and a solo table stalled. A flat +1 keeps the pull to travel together without scaling. Rowing ignores help because everyone aboard is already rowing.

## Experience

Writers award about 6 XP per character across Act I, 1 or 2 at a time as story beats close, and the World Book adds about 1 or 2 more (Hob, the caves, the Refusers, the meeting, finishing the boat). At 2/4/6/8, that buys one or two raises in Act I: typically a weak attribute from 1 to 2 by mid-act, then a second raise or a 3 to 4 near the end. Raising a 3/2/1 character to 5/5/5 costs 52 XP, which is roughly the whole campaign at Act I's rate. The first cost (to 2) also fixes a gap in v0.1, which priced only raises to 3, 4 and 5.

A bargain raises an attribute at once, with a price later; XP raises it slowly, with no price. That contrast is deliberate: future you against present you.

## Bargains and the clock

Moving the Calm marker forward one box after every bargain is the tide turning while you stand in the water, so the gift arrives "when the tide goes out" exactly as the fiction says. It also limits the table to one bargain per high tide (islanders in the story may still wade out together), with no extra rule, and it makes every bargain cost the whole table a little time, which is the first, small echo of how the sea pays the difference. The price itself stays unstated.

## Components

Numbers in game/components.md are provisional, made so the game could be playtested, and tuned each cycle. The mending hook's effect is provisional too (the rules never gave it one). Shipwright's plans, a unique card, waits for a later act. The playtest loop's deck tool (decks.json) mirrored the Fate and market tables; it stayed in the earlier session and isn't in this repo.

## Ideas for later

- A wave symbol on some Fate cards that certain entries react to.
- Difficulty settings: targets up or down by 1, how fast the Calm track moves, and starting gold.
