# Act I outline

The starting island, from Windday morning to the boat crossing the edge of the Calm. This is the playable test version and the tutorial, about 2 to 3 hours of play.

Updated in revision 1 to match the drafted books: every entry is now Drafted, the beats and numbers follow what was written, and new names and lore are listed near the end as proposed, for Kalin's OK. Revision 2 (after the cycle 2 playtests) added a farewell, entry 198, to every character book, two return crossovers (C7 and C8), and a single ending: World Book 199 is read once for the whole table, and an early boat's crossing is World Book 155.

## Numbering and entry format

Exploring place N reads entry N, in your own book first and otherwise in the World Book.

| Number | Place |
| --- | --- |
| 1 | Harbor town and counting-house |
| 2 | Tide shrine |
| 3 | Shipwright's yard |
| 4 | Keepers' hall |
| 5 | Calm-era ruins |
| 6 | Net-menders' row |
| 7 | Sea caves |
| 8 | Windmill hill |
| 9 | Refusers' camp |
| 10 | Lighthouse |

- Entry 0 in each character book is that character's opening, so it never clashes with place 1. The World Book's entry 0 is the Prologue.
- Follow-up entries start at 100: Act I uses 100 to 199, Act II 200 to 299, and so on. Act II places start at 11.
- Every entry is stored as markdown in this repo, one book per file in game/books/, in number order. Each entry starts with a heading, `## 101 · The counting-house` (the title is optional), and silent boxes sit between a `::: silent` line and a `:::` line (see CLAUDE.md). tools/check.py checks that every "go to", World Book reference, crossover code, "your own book" lookup and rule card lands somewhere real, and flags entries nothing links to. Checking that every tested mark is set somewhere is still to come.

## Opening entries

Every character starts in the middle of a moment, with a choice in the first minute and no backstory.

| Character | Entry 0, read aloud | Silent box: the secret | First choice | What it plants |
| --- | --- | --- | --- | --- |
| The mother and Minnow | Before dawn, Minnow wakes her: "The sea stopped breathing." Outside, there's no wind. He asks for the song she always sings. She sings it, and he frowns: "That's not how it goes" | Eight years ago she made sure her son would never owe the sea anything. No one can ever learn how | Keep him home, or take him to the festival at the harbor | The first wrong detail, heard by everyone at the table. Tick Ebb |
| The shrine-burner | The Windday crowd at the harbor, kites dragging in the dust. A woman calls the still morning bad luck, and mentions the shrine fire. A broker nails up a reward notice | He set the fire, and he knows a fire can't do this | Push closer to read the notice, or slip away | The hunt for the arsonist |
| Casimir | Mid-lesson in the packed Keepers' hall, the banners haven't moved all morning. A widow asks him to ask his ancestor for a wind for the sunset fleet blessing | He is not the Windcaller's descendant, and never was | Promise a sign, counsel patience, or admit he doesn't know | Sets the mark Promise, Patience or Honest |
| Tamsin | Dawn on the flats, measuring the burned pier. As the tide comes in, a frightened fisherman wades past her to the stone to bargain for wind | Before she sailed, the factor told her someone was burning shrines across the outer isles: price them, find who's doing it, and the promotion is hers. She landed on the evening boat; this island's burned that night. And she has never once stood in the sea at high tide | Help him word it carefully, or just record it | The fisherman's price arrives later in the act |

## Each character's path

The places in each character's own book for Act I. Order is up to the players; marks make the beats react to what's already happened. Every book also carries silent boxes along the way: secrets with consequences, and feelings the character hides that change nothing but how the player plays them.

### The mother and Minnow

| Place | Beat |
| --- | --- |
| 6 Net-menders' row | Home. Minnow loves honey now; she remembers otherwise (Tick Ebb). Pell, Ansa's husband, looks at Minnow too long: the boy looks like his childhood friend Tobin Marr, Minnow's father. She tells Pell or keeps it. Pell's good rope |
| 7 Sea caves | Minnow hears the Old Grey, a great ray trapped in the Calm: "It says it's tired of paying." Letting him go to it (Spirit 8) befriends it and opens the tow, which needs Minnow aboard |
| 1 Harbor town | From Calm 2, the senior clerk reads the guild's order on the quay: every child's account will be read at high tide. Give the names (a Mind test about where he was born) or walk away |
| 2 Tide shrine | Her first time back since the night she carried him into the tide. She can't remember his face that night. Minnow calls her Ansa (Tick Ebb), then asks if she has ever asked the sea for something: "Once" or "Never" |
| 4 Keepers' hall | Minnow tells the hall the sea isn't angry, it's tired (C6 for Casimir). She makes a joke of it or lets him talk |
| 10 Lighthouse | Saul made up the boat song for the boys who climbed his tower, and knows Minnow is Tobin Marr's son. He gives Minnow the little boat Tobin carved. The edge of the Calm |

### The carpenter

| Place | Beat |
| --- | --- |
| 3 Shipwright's yard | His old trade. He fixes Hob's sprung plank and wins him over without a test. Hob's family joint is on every shrine pier he has burned. Later, Hob's son Davin, and "What took your father?" |
| 9 Refusers' camp | Orla, her son Ned and old Teague are furious he acted alone; Teague wants to hand him over. He can try to speak about his father (Spirit 8). Either way they let him stay |
| 2 Tide shrine | He looks too long at the fourth stump (C4 for Tamsin). From Calm 3, Ilsa: she bargained at the burned shrine for her daughter Tilly's breath, and it worked. Burning shrines doesn't stop anything |
| 5 Calm-era ruins | Thirty-one names on the council stone, not five, and one of them is Carrick, his family name (C5 for Casimir). Smash it or put the stone down |
| 8 Windmill hill | Keepers sing the Windday song; Ned wants him to lead the Refusers down. He leads (break an old man's kite, or wait out the song) or sends Ned home |
| 1 Harbor town | Cobb the dockhand and his three girls. From Calm 7, or once Arsonist named is set, the dockhands come for him (Body battle). Losing names him |
| C2 (Calm 7) | The mob on Windmill hill has caught Ned. Confess, rescue him without a word, or stay away |

### Casimir

| Place | Beat |
| --- | --- |
| 4 Keepers' hall | His followers' demands grow each visit, shaped by Promise, Patience or Honest. Wenna asks about the Windcaller; Edda asks him to bless her son Joss in the Windcaller's name; the hall asks for her words, and he chooses whether to read the line about the twenty-six |
| 2 Tide shrine | The crowd wants the tide blessed (or, with Promise, the sign: show them the tide, bargain for a sign, or admit there's none). A silent entry: the white weed, and what the torn pages said. Any bargain ends with the second knot (107) |
| 5 Calm-era ruins | He has seen the stone before. The journal names all thirty-one, and he has never told anyone |
| 1 Harbor town | Before the meeting: fill the fish market or raise gold for the sloop. After it: the clerk's purse (The children will pay) or Edda's slate of volunteers (We pay our own) |
| 8 Windmill hill | Keepers and Refusers clash. Calm it (Spirit battle), use it, or walk on |
| 10 Lighthouse | Saul's edge, then alone at the top: rehearse tomorrow's lesson, or say "I'm not your blood" |

### Tamsin

| Place | Beat |
| --- | --- |
| 2 Tide shrine | The inspection: lit from the seaward end, a notched fourth stump, six earlier burnings in her file. 206 gold. She can clear the Refusers on the sand. Later visits: the children's reading at high tide |
| 1 Harbor town | Fen and Master Garrow at the counting-house. Her orders: read every child's account, to price the island's wind under the Clause. His arithmetic; the island's ledgers (the same wind has doubled in ten years while the catch falls). A hub after that: market, ledgers, signing out the sloop (a Mind battle with Fen), naming the arsonist |
| 6 Net-menders' row | Listing children door to door (C3 for the mother; gold to pass a door?). A boy says he saw the fire man (118) |
| 2 Tide shrine, high tide | Reading the children, standing in the sea. Under them all, one account opened at this shrine eight years ago with nothing in it. Write it down, or leave it out |
| 3 Shipwright's yard | The guild's claim on the yard: a 40-gold fee for wording "Bring my son Davin home to me." Leave it, recommend it void, or give it to Hob |
| 9 Refusers' camp | "Which are you?" "A broker." Clearing them on the sand pays off here |
| 10 Lighthouse | The fisherman from her opening. Helped: he can't whistle his boys home. Recorded: his private gale never stops, and takes his breath |

## World Book events on the Calm track

The island realizes slowly, over about three days, that the wind isn't coming back. Each box is about a quarter of a day; a wave on every even box means high tide. At 13 the act ends one way or another.

| Calm track | When | Event | What changes |
| --- | --- | --- | --- |
| 2 | Windday evening | The fleet can't sail for the sunset blessing (182) | Take Rule card 11. The widow from Casimir's opening waits for him. A notice calls a town meeting for noon tomorrow; only characters at Harbor town can speak |
| 4 | Day two, noon | Still no wind, and the supply ship is overdue. The town meeting (184) | Characters at Harbor town choose: back Master Garrow's plan, argue the living should pay (a Mind battle, strength 8, resolve 3), or keep their heads down. Result: The children will pay (and The children's accounts will be read) or We pay our own. If no character is there: Meeting unfinished, which a later character can settle in the fish market (112, resolve 2) |
| 7 | Day two, night | Hunger (187) | Market prices rise by 1 gold. A mob with torches gathers on Windmill hill; every character looks up C2. Anyone on the hill tests Spirit 8 |
| 10 | Day three, morning | The rowboats (190) | One of two rowboats doesn't come back. Saul says the edge is closer. From now on, anyone can ask the sea to give the island its wind back (126) |
| 13 | Day three, night | The island decides (193) | Meeting unfinished becomes The children will pay. Under The children will pay, Master Garrow words it and the price falls on the island's children (Island's debt). Under We pay our own, volunteers wade out and carry the price, and any character may join them (Paid our own). Act I ends |

## The boat

Three paths, each led best by a different character, and each costing something different. A bargain takes the whole tide, so the table gets one per high tide.

| Path | What it takes | Cost | Best led by |
| --- | --- | --- | --- |
| Build | Win Hob over: Mind or Spirit 8 at the yard (World Book 3), or the carpenter fixes his plank (his 3), or Tamsin gives him his claim (her 115). Bring Mill sail (8), Old timber (5) and Good rope (6). Three successful Build actions, Body or Mind 8 (150). Hob's farewell (154) | Time on the Calm track | The carpenter |
| Buy | 20 gold for the guild's sloop at the counting-house (101, 151), or Tamsin signs it out against the rules after a Mind battle with Fen (her 119) | Gold, or Tamsin's mark Broke guild rules | Tamsin or Casimir |
| Conjure | Bargain at the shrine (2) at high tide: "Give us a ship" (124) | An unknown price: Bargain: A ship | Anyone |

- **Setting out:** never before Calm 4 (153), and it costs an action at the boat's place. Everyone there can board; if there are two boats, each sets out on its own.
- **Getting through the Calm:** row (everyone aboard rows in turn, Body 8, two successes, no help, 1 health per failure; if everyone goes down, the boat drifts back), a tow by the Old Grey (Befriended the Old Grey, and Minnow aboard), or a bargained wind for the boat (125: Bargain: Wind for the boat).
- **Wording matters:** wind for the boat fills only her sail. "Give the island its wind back" (126, from Calm 10 only) ends the island's Calm and Act I for everyone, and its price grows to match (Bargain: The island's wind, world keyword Asked alone).
- **Who goes:** anyone aboard when it leaves. Anyone left behind can leave when the island's wind returns at Calm 13.

## Entry map

Act I comes to 120 entries (counted by tools/check.py): 34 in the World Book (with the Prologue), 17 for the mother and Minnow, 20 for the carpenter, 26 for Casimir and 23 for Tamsin, counting the openings. A character's own entry for a place usually ends with "Then read World Book N," so the shared content (markets, boat materials, havens) is never skipped.

**Numbers:** 0 is an opening (or the World Book's Prologue). 1 to 10 are the island's places. 100 to 199 are follow-ups. In the World Book, 150 to 154 are the boat, 120 to 126 the bargain menu and its gifts, 180 plus the Calm number is that Calm event, 155 is an early boat's crossing, and 199 ends the act, read once for everyone. In a character book, 198 is that character's farewell, which World Book 199 sends everyone to. C1 to C8 are crossovers (see notes/act-1-crossovers.md).

### World Book

| Entry | Where or when | What happens | Status |
| --- | --- | --- | --- |
| 0 | Before play | Prologue | Drafted |
| 1, 101, 102, 111, 112 | Harbor town | Festival and evening, the counting-house and sloop, quay gossip, the harbor from day two, the leftover meeting argument in the fish market | Drafted |
| 2, 120 to 126 | Tide shrine | The burned pier; at high tide, the bargain menu: healing, gold, strength/wits/courage, a ship, wind for the boat, the island's wind (from Calm 10) | Drafted |
| 3 to 10 | The other eight places | First visits, Hob, boat materials, havens, the council stone, the Old Grey glimpsed, the Refusers, the edge of the Calm | Drafted |
| 150 to 155, 199 | The boat | Build, buy, ask for a ship or wind, setting out, the boat finished, an early crossing, the end of Act I (read once, then everyone reads their own 198) | Drafted |
| 182, 184, 187, 190, 193 | Calm 2, 4, 7, 10, 13 | Sunset blessing, town meeting, hunger, rowboats, the island decides | Drafted |

### The mother and Minnow

| Entry | Where or when | What happens | Status |
| --- | --- | --- | --- |
| 0, 101, 102 | Opening | The song, the secret, the festival or the empty hearth | Drafted |
| 6, 110 | Net-menders' row | Honey cake (Tick Ebb); Pell and Tobin Marr; Pell's rope | Drafted |
| 7, 111 | Sea caves | Finding Minnow; the Old Grey: "It says it's tired of paying." Befriending it | Drafted |
| 1, 112 | Harbor town | The guild's order read on the quay; giving the names | Drafted |
| 2, 113 | Tide shrine | Her first time back; "Ansa!" (Tick Ebb); "Once" or "Never" | Drafted |
| 4, 114 | Keepers' hall | Minnow speaks for the sea (C6 trigger) | Drafted |
| 10, 115 | Lighthouse | Saul, the boat song, Tobin Marr, the little boat, the edge | Drafted |
| C3 | Crossover | Tamsin at the door with the guild's order | Drafted |
| 198 | Farewell | Reacts to the Old Grey, Once or Never, Minnow knowing his father, and the Ebb count | Drafted (revision 2) |

### The carpenter

| Entry | Where or when | What happens | Status |
| --- | --- | --- | --- |
| 0, 102, C1 | Opening | The reward notice; the boy who knows | Drafted |
| 3, 110 | Shipwright's yard | The sprung plank; Hob's family joint; Davin | Drafted |
| 9, 111 | Refusers' camp | Orla, Ned and Teague; his father (Spirit 8) | Drafted |
| 2, 112 | Tide shrine | The fourth stump (C4 trigger); Ilsa and Tilly, from Calm 3 | Drafted |
| 5, 113 | Calm-era ruins | Carrick on the stone (C5 trigger); Old timber | Drafted |
| 8, 114, 116 | Windmill hill | Ned asks him to lead; the kite or the song; or send Ned home | Drafted |
| 1, 115 | Harbor town | Cobb's girls; from Calm 7 or once named, the dockhands | Drafted |
| C2, 117 | Calm 7 | The mob on Windmill hill has Ned | Drafted |
| C7 | Crossover | Return code: he sees the broker reading his pier, which sends Tamsin to C4 | Drafted (revision 2) |
| 198 | Farewell | Revealed or not, his name on the stone, Ned, the Refusers, who he left with | Drafted (revision 2) |

### Casimir

| Entry | Where or when | What happens | Status |
| --- | --- | --- | --- |
| 0, 101 to 103 | Opening | Promise, Patience or Honest | Drafted |
| 4, 110 to 112 | Keepers' hall | Wenna; Edda and Joss; the Windcaller's words and the line about the twenty-six | Drafted |
| 2, 104, 113, 107 | Tide shrine | Blessing the tide or a Mind battle; the Promise comes due (sign bargain); the torn pages (silent); the second knot | Drafted |
| 5, 114 | Calm-era ruins | He has seen the stone before; the journal's thirty-one (silent) | Drafted |
| 1, 115, 109 | Harbor town | Before the meeting: the fish market or the sloop; after it, the clerk's purse or Edda's slate | Drafted |
| 8, 116 | Windmill hill | Calm the clash (Spirit battle) or use it | Drafted |
| 10, 117 | Lighthouse | The edge; rehearse, or "I'm not your blood" (silent) | Drafted |
| C5, 118, C6, 119 | Crossovers | The carpenter at the stone; Minnow in the hall | Drafted |
| 198 | Farewell | The promise kept or not, a second knot, the thirty, the boy, the lighthouse | Drafted (revision 2) |

### Tamsin

| Entry | Where or when | What happens | Status |
| --- | --- | --- | --- |
| 0, 101, 102 | Opening | The fisherman's bargain | Drafted |
| 2, 110, 113 | Tide shrine | The inspection; the shrine again; reading the children at high tide and the empty account | Drafted |
| 1, 111, 112, 114, 119, 121 | Harbor town | Her orders from Master Garrow; his arithmetic; the counting-house hub; the island's ledgers; signing out the sloop; naming the arsonist (silent) | Drafted |
| 6, 118 | Net-menders' row | Listing the children (C3 trigger); the boy who saw the fire man | Drafted |
| 3, 115 | Shipwright's yard | The guild's claim on the yard; giving it to Hob | Drafted |
| 9 | Refusers' camp | "Which are you?" | Drafted |
| 10, 116, 117 | Lighthouse | The fisherman's price, by opening branch | Drafted |
| C4 | Crossover | The carpenter at the shrine (silent) | Drafted |
| C8 | Crossover | Return code: the broker reaches the row while the mother is home, which sends the mother to C3 | Drafted (revision 2) |
| 198 | Farewell | "The last page": her report, and what she leaves out | Drafted (revision 2) |

## Mystery seeds and crossovers

Each character finds a different first piece of the mystery, and the best moments of Act I happen when two characters share a place.

| Seed | Found by | Where | Points toward |
| --- | --- | --- | --- |
| "It's tired of paying" | Minnow | Sea caves (7), and aloud in the Keepers' hall (4) | The sea is paying the difference |
| A bargain at the burned shrine still worked | The carpenter (Ilsa) | Tide shrine (2) | Shrines are doors, not the power |
| Thirty-one names, not five, and his own family among them | The carpenter (Casimir already knows) | Calm-era ruins (5) | The council, and the myth of the Five |
| What the torn pages said: the sea pays what people can't, and the makers agreed to leave it out of the Covenant | Casimir, privately | Tide shrine (2) | The makers knew the sea would bear part of the cost |
| An account with nothing in it | Tamsin | Tide shrine (2), reading the children listed at Net-menders' row (6) | Minnow |
| The same wind's price doubled in ten years, while the catch fell | Tamsin | Harbor town (1) | The debt is growing |
| Saul sees the edge jump when the tide turns, if anyone has bargained | Anyone | Lighthouse (10) | Every bargain feeds the Calm |

| Characters together | The moment |
| --- | --- |
| The carpenter and Minnow | Minnow saw him at the shrine the night of the fire, and the carpenter knows it (C1: secret mark The boy knows). The boy's silence pays off in C2 and 115 |
| The carpenter and Tamsin | She sees him look too long at the notched stump (C4), and can name him at the counting-house |
| Casimir and Minnow | Minnow speaks for the sea in the Keepers' hall, and Casimir can make him a sign (C6) |
| Tamsin and the mother | Tamsin arrives at their door with the guild's order (C3); the mother may offer gold, and Tamsin decides |
| Tamsin and Minnow | A boy tells Tamsin what he saw the night of the fire, if the mother's player lets him (Tamsin's 118) |
| Casimir and the carpenter | At the ruins, Casimir can tell him the truth about the stone, or let him smash it (C5) |
| Casimir and Tamsin | At the town meeting, the guild's price against his voice |

## Proposed names and lore (for Kalin's OK)

All names are placeholders. Everything here was added by the revision 1 writers and is used consistently across the books. None of it is in the world bible yet.

**Names**

- Tobin Marr: Minnow's father, who grew up on Net-menders' row (the house with the blue shutter) and went to sea at sixteen. Pell, Ansa's husband, was his best friend. Old Teo lives at the end of the row.
- Saul, the lighthouse keeper, made up the boat song fifty years ago; Tobin carved him the little boat.
- Master Garrow, the guild's senior clerk on the island (past sixty, ledger chained to his wrist), and Fen, the counter clerk.
- Hob's son Davin, lost from a sound boat on a calm day twelve years ago.
- The carpenter's family name Carrick, on the council stone; the Refusers call him Chips. Orla (who leads the camp), her son Ned (seventeen), old Teague. Cobb the dockhand and his three girls. Ilsa and her daughter Tilly, from the row.
- Edda, the widow from Casimir's opening, and her son Joss. Wenna, who keeps the Keepers' hall. Old Marra on the quay.
- The six burned shrines in Tamsin's file: Little Tern, Sorrel, Hallow Quay, Kestle, Mardy Point, Brightwater.

**Lore**

- Tobin died aboard a trading ship anchored under the lighthouse on the night of the bargain, a few days after Minnow was born; that's why the mother bargained at this island's shrine. Tobin's own price came from his father's bargain for a boat. The account Tamsin feels was opened at this shrine that night.
- Shrines have been burning across the outer isles. The factor sent Tamsin out to price them and find the arsonist; she landed the evening before this island's fire. The guild's file holds six earlier burnings; the carpenter has burned eleven in all, so the guild doesn't know them all.
- The guild measures what a person owes in fathoms: how deep the cold goes into the stone under the broker's palm. A reading needs the broker standing in the sea at high tide, one hand on the stone and one on the person read. A reading usually costs ten gold. The guild charges a fee for wording a bargain (Hob's was forty gold, for a gift the sea never gave), and rereads each bargain a year later to price the next.
- The guild's ledgers show the same small wind costing half a fathom twenty years ago, one fathom ten years ago and two this spring, while the catch falls; the two lines crossed in Year 206. The Clause that spreads a price across children has stood for a hundred and twenty-six years.
- Hob's family joint is at the foot of every shrine pier: a seed for his descent from the Shipwright.
- The carpenter's father's price was ten years of coughing, echoing the breath he bargained for.
- The Windcaller's torn pages: what people can't pay, the sea pays out of her reefs, weed and fish, and the makers agreed to leave that out of the Covenant. White weed at the foot of a shrine is the sign. A council stone was cut for every village the Calm emptied.
- Casimir's one knot was tied for his mother's bargains; before Act I he had never bargained himself.
- The Old Grey is a great ray trapped in the Calm. It tows only for Minnow.

## Entry budget and next steps

Act I is drafted: 120 entries, about 38,000 words across the books counting instructions, with many entries as mark or outcome variants. One player's path through their own book reads about 3,500 to 4,500 words.

### Cards Act I uses

- **Market items:** 16 kinds, 30 cards (game/components.md).
- **Unique cards:** Minnow, mending hook, carpenter's tools, the journal, broker's ledger, guild seal, Old timber, Mill sail, Good rope, The Old Grey, The little boat.
- **Opponents:** no cards. Printed in their entries: the town meeting crowd and the fish market argument (Mind), the frightened crowd at the shrine (Casimir's 2, Mind), Fen at the counter (Tamsin's 119, Mind), the hill's anger (Casimir's 8, Spirit), the dockhands (the carpenter's 115, Body) and the mob on Windmill hill (the carpenter's 117, Body). Rowing is a series of Body checks, not a battle.

### Next steps

1. Kalin's review of the questions in notes/playtests/report.md and the proposed names and lore above.
2. The "Not done yet" items from revision 2 (listed in notes/playtests/report.md).
3. A third playtest cycle on the revised Act I, ideally at a slower pace so it fits within usage limits.
