# Genealogy Proof and Evidence

Part of [Genealogy Helper](../SKILL.md). If you opened this file from a link, the other files are under `https://raw.githubusercontent.com/kwilsonAYPA/genealogy-helper/main`. Paths that start with `tools/` or `example/` belong to the helper; `./my-family/` belongs in the user's own folder.

Every parent-child link must earn its grade. Never treat a matching name, an index entry, or someone else's online tree as proof.

## 1. The Genealogical Proof Standard (BCG — Five Elements)
To conclude a genealogical identity or relationship is **proven**, all five elements must be met:
1. **Reasonably exhaustive research** across all relevant record types and jurisdictions.
2. **Complete and accurate source citations** so another researcher can locate the exact image/page.
3. **Thorough analysis and correlation** of all sources, information, and evidence.
4. **Resolution of conflicting evidence**—explain why any discrepancy exists (clerk error, age rounding, homonym, calendar shift) rather than ignoring it.
5. **Soundly reasoned, coherently written conclusion** (short proof statement for simple links; full proof argument for complex or indirect ones).

## 2. Source, Information & Evidence Classification
Always separate the three layers (per Elizabeth Shown Mills / BCG):
- **Source:** *Original* (record made at/near the event, or a faithful image of it), *Derivative* (index, transcript, abstract, compiled genealogy), or *Authored Work* (narrative/tree).
- **Information:** *Primary* (informant had firsthand knowledge, e.g., mother at birth), *Secondary* (secondhand knowledge, e.g., child reporting parent's birth on a death certificate), or *Undetermined*.
- **Evidence:** *Direct* (explicitly answers the question), *Indirect* (must be combined with other facts to answer), or *Negative* (expected record is absent after a verified search).

## 3. Link-Grade Scale (Per Child-to-Parent Step)
Grades belong to the **link from child to father** and **child to mother** separately—never to a whole person:

| Grade | Meaning & Requirement |
|---|---|
| `proven` | Original record image(s) directly state the link, OR correlated indirect evidence meets all 5 GPS elements with conflicts resolved and a skeptic check passed. |
| `certain` | Personal/family firsthand knowledge of a deceased close relative the family lived with. |
| `probable` | Fits time, place, and family structure with no contradiction, but no direct record or full GPS proof yet. |
| `family` | Family tradition or oral memory only—not yet verified in records. |
| `lead` | Similar name, time, and place (or an index / another user's tree). Mark with `?` and **never extend ancestors above a `lead` as proven kin**. |

## 4. Non-Negotiable Anti-Error Rules
- **Same name ≠ same person.** Require at least a second independent identifier (spouse, parents, occupation, neighbors, or tight age + place).
- **Homonym Timeline:** When two people share a name in the same area, build a chronological table (date, marital status, spouse, occupation, residence, land/tax). If one is "single" when the other is already "widower," they are two people.
- **Control Search Before "Not Found":** Never log "not found" unless you test the **same search method** on a person you *know* is in that collection/book. If the control fails too, the search is broken—log "search unreliable," not "not found." (`tools/research_log.py` enforces `--control` on zero.)
- **Try to Knock It Down (Skeptic Check):** Before marking any link `proven`, list everything that argues against it (`against`), check for alternative candidates, and require a blind reading if only one handwritten image supports it.
- **Do not fill blanks:** If a father is omitted across records, leave the father blank—omission is information.
- **Copied trees are one witness, not two:** Five trees copying the same unsourced book equal zero independent proof.

## 5. Evidence Explained-Style Citations
Every source entry must record enough detail to find the exact image again:
- **Who created it** (jurisdiction/agency/parish), **what record** (volume, series, title), **specific entry** (person, event, date, page/folio/entry no.), **where it is held** (archive, collection, film/DGS, image no., URL, date accessed), and **what it actually says** (exact quote or abstract) plus **citation layer** (original image vs. index-only).
- *Example:* `1850 U.S. census, Worcester County, Massachusetts, population schedule, Sutton, p. 142 (stamped), dwelling 89, family 94, John Alderbrook household; digital image, FamilySearch (https://familysearch.org/ark:/61903/... : accessed 30 Dec 2026), citing NARA microfilm M432, roll 345.`

---
*Adapted from the MIT-licensed [genealogia-skill-do-felipe](https://github.com/pelifether/genealogia-skill-do-felipe) (Felipe / pelifether, Genealogia Brasil contributors, and Nacho Iacovino's paper-trail).*
