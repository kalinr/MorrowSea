# Playtest loop: report and questions (Dec 2–3, 2026)

Claude agents played Act I, reported on mechanics and story, and revised the game in two full cycles. The loop stopped here on purpose, after it ran into the 5-hour usage limit three times. The full change-by-change log of those two cycles stays in the claude.ai Project as playtests/changelog.md; changes since then are in this repo's git history.

## What ran

- **4 simulated tables.** Players read entries one at a time and knew only the rule cards the story had handed them. They used a really shuffled Fate deck and market deck. Each table reported on teaching, rules, numbers, pacing and story.
  - Cycle 1, A: four first-timers, all four characters.
  - Cycle 1, B: a solo exploit-hunter playing Tamsin and Casimir.
  - Cycle 2, C: three players (the mother, the carpenter and Tamsin).
  - Cycle 2, D: a couple (Casimir and the carpenter).
- **2 revision rounds.** A systems designer worked on the rules, World Book, components and crossovers, and writers worked on the character books. An integration pass then made them agree.

## Where Act I stands

| File | State |
| --- | --- |
| game/books/ openings (entry 0 and its follow-ups) | Draft 2 plus fixes. Tamsin now came to price shrines burning across the outer isles, and C1 can fire anywhere |
| game/books/world-book.md | Draft 2. Each gift in the bargain menu has its own entry with an echo of its price. Also new: the fish-market catch-up for the meeting, Hob's payoff (154), an early crossing (155), and one shared ending (199) |
| game/books/mother-and-minnow.md | Your other session's draft, lightly edited. Adds the farewell 198 |
| game/books/carpenter.md, casimir.md, tamsin.md | Drafted by the loop, about 4,500 to 5,800 words each. Every book has a farewell 198 |
| game/start-here.md, game/rule-cards.md | Core rules v0.3: every rule card has its own text (v0.1 is kept in the Project for comparison) |
| notes/act-1-outline.md | Entry map all drafted. Proposed names and lore are listed for your OK |
| game/components.md | Provisional market deck, unique cards and sheets |
| notes/act-1-crossovers.md | C1 to C8, two-way where it matters |
| Project: archive/pre-playtest/ | The outline, openings, World Book and the mother's book as they were before the loop |

## What the tables found, and what changed

**Cycle 1 (before the character books existed)**
- **A single bargain could end Act I on turn one.**
  - A bargain now takes the whole tide: the Calm marker moves one box, so the table gets one bargain per high tide.
  - "Give the island its wind back" opens only from Calm 10.
  - No boat sails before Calm 4.
  - Entry 152 now has a way out.
- **The town meeting resolved itself when nobody was at the harbor.** It's now announced at Calm 2. If nobody attends, the vote stays unfinished and can be settled later in the fish market.
- **Rule cards arrived late or had no text, and nobody earned XP.**
  - All 13 rule cards are written.
  - The Calm basics are on Start Here and Rule card 1.
  - XP costs are 2/4/6/8, and each book gives about 6 XP.
- **After the openings, the story went flat.** All four books are now written.

**Cycle 2 (the full Act I)**
- **The character books are now the best part of the game.** One table said they beat Sleeping Gods. The most praised entries were the mother 6, 110, 113 and 115; the carpenter C2 and 113; Casimir 113, 114 and 117; and Tamsin 116. These were left alone.
- **Crossovers rarely fired, because of turn order and branch choices.**
  - New return codes C7 and C8 make the key meetings two-way.
  - Tamsin can go looking for Minnow.
  - The keep-home branch now reaches the "boy saw the fire" thread.
- **One table got two endings in one round, and the ending ignored the characters.** Act I now ends once: an early boat reads 155, then the table reads 199 together, and then every character reads their own farewell, 198.
- **Rule card 10 contradicted entry 126.** Fixed.

## Questions only you can answer

**Answered Dec 4, 2026:** Kalin took the recommended or drafted option on all 13. Only item 2 needs work (the shore path, now on the to-do list below); the names and lore in 9, 10 and 13 are now in the world bible.

1. A bargain moves the Calm marker forward one box, the tide turning while you stand in the water. Is that acceptable as "story-only" (time, not a stated price)? Recommended: yes.
2. Moves were about half of all actions in every table. Add a shore path from the shrine (2) to the yard (3), or a free Explore after a Move? Recommended: the path first.
3. In Tamsin's 118, the mother's player decides, out loud, whether the boy answers Tamsin. This happens outside the C-code system. Keep it? Recommended: yes.
4. Tamsin's mark "Looking for the boy" lets her spend an action to find Minnow wherever his card is. OK?
5. The carpenter's family name is Carrick, read aloud at the ruins, and the Refusers call him Chips. OK?
6. The carpenter's father's price was ten years of coughing. Confirm or change.
7. The carpenter can be publicly revealed in Act I, by confessing (C2) or by losing to the dockhands (115). Keep both? Recommended: yes.
8. Casimir's one knot was tied for his mother's bargains, so before Act I he had never bargained himself. Keep it? Recommended: yes.
9. New makers' lore: the makers agreed to leave the sea's share out of the Covenant, and a council stone was cut for every village the Calm emptied. Keep it?
10. Minnow's father is Tobin Marr, who grew up on Net-menders' row and died in this harbor the night of the bargain. Keep it and fold it into the world bible?
11. Tamsin's new reason for being here: shrines are burning across the outer isles, and she landed the evening before this fire. Her card front changed to match. OK?
12. In the mother's farewell, Ebb shows only as the boat song drifting. At three boxes, Minnow sings it her wrong way and she hears nothing wrong. Too sad for Act I? Recommended: keep it.
13. The rest of the new names and lore are in the outline under "Proposed names and lore": fathoms, readings in the sea, wording fees, Garrow and Fen, Davin, Ilsa, Orla and Ned, the six burned shrines, and the ledger trend. Fold them into the world bible?

## Not done yet: the next cycle's to-do list

**Pacing and stakes**
- **A reason to stay once the boat exists.** Proposal: Hob's last request, plus a mark "Left before the tide" that 199, the farewells and Act II read.
- **Players with nothing to do after they leave.** Proposal: they become the island's voice, reading events aloud and drawing Fate cards for those still there.
- **Gold, health and XP stop mattering mid-game.** Proposals: Garrow pays those who back him, a failed Build costs health, and an attribute costs its new value in XP.
- **Downtime.** Proposal: a battle against a single character resolves in one test.

**Rules and cards**
- Add a shore path between the Tide shrine (2) and the Shipwright's yard (3): map.svg, the route table in the world bible and Act I outline, and any entry that lists routes (approved Dec 4).
- Concrete effects for Hunted and Arsonist named.
- Fix card text gaps: Old timber's "Heavy", the Wind-whistle, and Rule card 4's line about unique cards.
- World Book 5 and 6 need "only if nobody has it" lines.
- World Book 187's tests shouldn't stack.
- World Book 102's rumors should react to the world.

**Character books**
- The carpenter at the Refusers' camp should react to Answered Ned and to Arsonist named.
- Casimir's Honest mark needs a payoff.
- The carpenter's "slip away" branch needs a way into the triangle.
- Casimir 1 needs clearer header order.
- Add a crossover for the carpenter's side at Casimir's ruins.
- The farewells should read Left before the tide and Backed the clerk.
- Tamsin needs three fixes: the gold-then-name branch, We pay our own in her 1, and a path from a hunch to naming the arsonist.

**Start Here**
- A coin flip for the first player, the move in your opening is free, and 193's wording.

## Suggested next step

Answer the questions you have views on, then run one more cycle at a slower pace so it fits within usage limits. One option is a single playtest table plus one revision agent per day; another is lighter models for the playtesters. The playtest loop's own tools (a one-entry-at-a-time reader, a shuffled-deck tool and its link checker) stayed in that session; this repo has a fresh link checker (tools/check.py) and the Play page (play.html), which a playtest table can read from.
