# Genealogy Sideways and Brick Walls

Part of [Genealogy Helper](../SKILL.md). If you opened this file from a link, the other files are under `https://raw.githubusercontent.com/kwilsonAYPA/genealogy-helper/main`. Paths that start with `tools/` or `example/` belong to the helper; `./my-family/` belongs in the user's own folder.

When the direct line stops, **go sideways before saying "not found."** People in the 1600s–1800s rarely moved, married, witnessed deeds, or baptized children alone—they moved in clusters.

## 1. The Sideways / FAN-Club Checklist
Before concluding an ancestor's parents or origin cannot be found, work systematically through their **FAN Club** (Friends, Associates, and Neighbors):

1. **All siblings of the ancestor:** A sibling's death certificate, obituary, marriage record, or probate often names the parents when your direct ancestor's records do not.
2. **All children of the ancestor:** Naming patterns (traditional English/Scottish/German/Scandinavian naming of eldest sons/daughters after grandparents), middle names (often the mother's or grandmother's maiden name), and baptisms naming godparents/sponsors.
3. **Spouses and in-laws:** Marriage bondsmen, sureties, and witnesses are frequently brothers, uncles, or brothers-in-law.
4. **Deed & will witnesses, estate appraisers, and administrators:** Trace who witnessed your ancestor's deeds and whose deeds your ancestor witnessed.
5. **Neighbors on census, tax, and land maps:** Plat adjacent land grants or list the 10 households before and after on the census. Trace where those neighbors came *from*—your ancestor likely migrated from the same county or European parish.
6. **Next parish / next county / parent county:** Check whether a boundary shift moved the courthouse, or whether the family attended a church just across the county/parish line.

## 2. Deep Brick-Wall Tactics (9+ Generations & Burned Counties)
- **Verify the book exists first:** Check the FamilySearch Catalog and state/national archives to see if the records for those years actually survive. Never waste hours searching for a burned book.
- **Map every jurisdictional change:** A family that never moved may appear in three different counties or two different states/principalities across 60 years.
- **Substitute records for burned counties:** State land grants, colonial/state tax rolls, federal census & military pensions, legislative petitions, church minutes, newspapers in nearby towns, private manuscript collections, and adjoining-county deeds/probate.
- **Spelling & transcription breakouts:** Run `tools/name_variants.py` for phonetic/historical variants, search by **given name + place + year** with surname blank (catches badly mangled surnames), and use FamilySearch **Full-Text Search** on deeds/probate.
- **Re-read discarded leads:** Whenever a new spouse, middle name, or town surfaces, revisit earlier rejected records—one new clue often unlocks an old puzzle.

## 3. Negative-Search Audit
If the full sideways list still yields nothing:
1. Verify every zero result passed a **control search** in `tools/research_log.py`.
2. Write a concise **Brick-Wall Brief** in `./my-family/evidence/`: what was searched, what books are missing/unindexed, what hypotheses remain, and what single next record (e.g., an unindexed local archive, a probate packet, or a targeted Y-DNA test) could break it open.
3. Leave the parent blank on the tree—never bridge a brick wall with a guess.

---
*Adapted from the MIT-licensed [genealogia-skill-do-felipe](https://github.com/pelifether/genealogia-skill-do-felipe) (Felipe / pelifether, Genealogia Brasil contributors, and Nacho Iacovino's paper-trail).*
