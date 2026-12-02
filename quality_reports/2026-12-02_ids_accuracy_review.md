# IDs category: independent accuracy review (2026-12-02)

**Scope.** 79 new items, one per term on `TA Folder/Final Exam/PS 113 Final Exam ID List 2026_Suggested.docx`. The list has 79 terms, not 80.

**Records.** Drafts, the term-to-deck map, and the merge script are in `2026-12-02_ids/`.

## How the items were built

1. **Term map.** One subagent mapped every term to the deck build scripts and outlines (`2026-12-02_ids/term_map.md`):
   - STRONG: 27 terms;
   - PARTIAL: 35 terms;
   - NONE: 17 terms (not in any deck).
2. **Sourcing.** Where a deck teaches the term, the clue follows the deck and names its week. Otherwise the item uses the standard definition and is labeled "Final exam ID list, standard definition", with `week: null`.
3. **Board slots.**
   - Values: 16 terms at each of 100 to 400, and 15 at 500.
   - Boards: 4 terms per board per value, except 3 for Board 4 at 500.
   - Ids look like `IDS-<value>-<board><a-d>`.
   - The game draws one of a board's IDs per row each time.

## Review

The reviewer was one read-only subagent that never saw the drafting reasoning. It checked every item against the decks and used web search for outside facts.

| Round | Score | Result |
|---|---|---|
| 1 | 50/100 | No wrong keys. 6 ambiguity or factual problems, 5 label problems, 5 weak distractors or giveaways, 6 advisories. |
| 2 | 98/100 | 17 of 18 revised items fixed. Remaining: the IDS-500-3c distractors hinted at the answer; fixed after round 2 by swapping in "Organized hypocrisy" and "Democratic deficit". |

### Main round 1 fixes

**Factual and consistency fixes**
- **IDS-500-1a and IDS-500-2a:** the two items now define "positive law" consistently. Diplomatic immunity is described as "codified globally only in 1961" (the 1928 Havana Convention came earlier).
- **IDS-100-4d:** the security dilemma is worst when offense has the advantage *and* weapons are indistinguishable.
- **IDS-500-3b:** Carr's harmony-of-interests critique is now cited to *The Twenty Years' Crisis* ch. 4, not the Week 8 excerpt.
- **IDS-300-2c:** the definition is credited to Krasner and the transaction-cost logic to Keohane.

**Ambiguity and wording fixes**
- **IDS-200-2a:** the "Coordination problem" distractor was removed, since Walt's Stag Hunt is an assurance game.
- **IDS-400-1d:** now cites the Week 10 note and warns that its wording on vulnerability differs from Keohane and Nye's.
- **Giveaway clues reworded:** IDS-200-1c and IDS-300-2c.
- **Distractors strengthened:** IDS-200-1a, IDS-400-3b, IDS-400-3a.

**Labels:** IDS-100-1a, IDS-300-2a, IDS-400-2b.

## Still open: needs Paul's check

Two terms have no meaning that the course decks pin down:

- **IDS-500-2c "Paradox of Power".** Written in the generic power-conversion sense: strength fails to deliver outcomes, as in Nye's *The Paradox of American Power* (2002) and the Week 11 Cuba 17-to-1 case. Competing meanings include Hirshleifer (1991) and Baldwin's "paradox of unrealized power".
- **IDS-500-3c "Society-Law Conundrum".** No named concept was found in the literature. The item gives a best reading: law needs a community to rest on, international society is thin, and law is meant to help build it.

Both items are labeled "not confirmed in the course decks" and tell students to check their lecture notes. If Paul knows the lecture's meaning, edit those two items in `bank/question_bank.json` by id.

## Tests

- **Unit tests:** `node --test tests/*.test.js` passes 22 of 22. A new test checks that each fixed board draws only its own IDs and that replays reach every term.
- **Browser run:** `node tests/ui-drive.mjs` passes 114 of 114. New checks cover:
  - the IDs column on the board;
  - the longest IDs clue and answer at 1920×1080 and 1366×768;
  - the "Final exam ID:" line under the answer.
- **Layout fix:** category headers now line up across seven columns. CSS subgrid keeps the rows aligned when "Paradigms of International Relations" wraps to three lines.
