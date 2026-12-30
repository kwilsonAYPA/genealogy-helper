# Genealogy US Research

Part of [Genealogy Helper](../SKILL.md). If you opened this file from a link, the other files are under `https://raw.githubusercontent.com/kwilsonAYPA/genealogy-helper/main`. Paths that start with `tools/` or `example/` belong to the helper; `./my-family/` belongs in the user's own folder.

Work systematically from **1950 backward to colonial arrival**, pairing free public archives with targeted lookups in paid collections when needed. Always check county boundary changes (e.g., Atlas of Historical County Boundaries) before concluding a record is missing.

## 1. Core US Record Ladder (Youngest to Oldest)

### A. Censuses (1790–1950)
- **1950 Federal Census** (free at NARA `1950census.archives.gov` and FamilySearch): names, ages, relationships, birthplaces, occupations, 1949 residence (sample lines).
- **1900–1940:** 1940 (1935 residence, informant marked with ⊗); 1930 (age at first marriage, immigration year); 1920 (naturalization year); 1910 (children born/living, marriage count); 1900 (exact birth month/year).
- **1880 & 1850–1870:** 1880 adds relationship to head and parents' birthplaces; 1850 is the first listing every free household member (check **1850/1860 Slave Schedules** for enslaved ancestors and enslavers). **1890** was mostly destroyed by fire—use the 1890 Veterans Schedule, 1885/1895 state censuses, city directories, and tax lists instead.
- **1790–1840:** Heads of household only, with age/sex tick marks. Track neighbors across censuses to confirm identity.
- **State & Territorial Censuses:** Crucial bridges (e.g., NY 1855/1865/1875/1905/1915/1925, IA 1885/1895/1925—1925 IA lists parents' full names and marriage place!—MA, MN, WI, KS, NJ, FL, SD, UT territorial).

### B. Vital Records & Substitutes
- **Civil Birth, Marriage, Death:** Statewide registration began late in many states (NE states mid-1800s; Midwest/South/West often 1880s–1920s). Earlier records live at the **county or town** level (marriage bonds, licenses, minister returns).
- **Church Records:** Baptisms, marriages, burials, membership/removal lists (Congregational, Quaker monthly meetings, Lutheran, Reformed, Catholic, Episcopal, Methodist, Presbyterian, Baptist).
- **Cemeteries & Obituaries:** Find a Grave / BillionGraves (leads—verify stone photo and check sexton/burial registers), local newspapers.

### C. Probate, Land, Court & Tax (Essential Pre-1850)
- **Probate Packets & Wills:** Never stop at the will—read the **entire probate packet** (estate settlements, receipts from heirs/sons-in-law, guardianship bonds, dower assignments). Search both testator and administrator/heir names.
- **Land & Deeds:** Check grantor **and** grantee indexes. Read the chain-of-title clause (*"being the same land inherited from his father..."*), wife's dower release, and witnesses. For federal public-land states, search **BLM GLO** (`glorecords.blm.gov`, free) for patents, bounty-land warrants, and homestead case files (held at NARA).
- **Court Minutes & Tax Lists:** Order books (bastardy bonds, road crews, estate divisions, naturalizations) and annual county tax lists pinpoint arrival, coming of age (usually 21), and death/departure year by year.

### D. Military, Immigration & Newspapers
- **Military:** Revolutionary War pension files (goldmine: family Bible pages, marriage dates, residences), War of 1812, Mexican-American War, Civil War (Union & Confederate compiled service records, Union pension files, Southern Claims Commission), WWI & WWII draft registration cards (exact birth date, next of kin).
- **Immigration & Naturalization:** Passenger lists (Castle Garden, Ellis Island, Baltimore, Philadelphia, Boston, New Orleans), Hamburg departure lists, Declarations of Intention & Petitions for Naturalization (post-1906 records give exact birth town, ship, and family).
- **Newspapers & Directories:** **Chronicling America** (Library of Congress, free) and state digital newspaper hubs for obituaries, probate notices, and local items; city directories for year-by-year addresses and widow transitions.

## 2. Regional Strategies (Colonial & Early Republic)
- **New England (MA, CT, RI, NH, VT, ME):** Town-centered records! Town vital records (e.g., Barbour Collection for CT, Mass. Vital Records to 1850—verify against original town books), Congregational church records, town proprietors' land records, and *The Great Migration* study series (1620–1635) for rigorous vetted sketches.
- **Mid-Atlantic (NY, NJ, PA, DE, MD):** Diverse churches (Dutch Reformed, German Lutheran/Reformed, Quaker, Presbyterian), NY unrecorded deeds & surrogate probate, PA warrant/survey/patent land maps and German church registers, MD Rent Rolls & Prerogative Court probate.
- **The South (VA, NC, SC, GA, KY, TN, AL, MS):** County-centered; watch for **burned counties** (reconstruct using state land grants, colonial/state tax lists, legislative petitions, federal records, newspapers, and neighboring county courts). In Virginia, check colonial Anglican parish vestry books and processioning returns; in VA/NC/SC, trace land grants and deeds of gift.
- **Frontier & West (OH, IN, IL, MO, UT, CA, etc.):** Federal land-office tract books, territorial papers, overland trail rosters, pioneer biographical sketches (treat as leads—verify), and church migration records.

## 3. Free vs. Paid Sources Quick Guide
- **Free:** FamilySearch (Records, Full-Text, Catalog, Images, Wiki), NARA (`archives.gov`, `1950census.archives.gov`), BLM GLO (`glorecords.blm.gov`), Chronicling America (`chroniclingamerica.loc.gov`), Ellis Island / Statue of Liberty Foundation, CastleGarden, Internet Archive, HathiTrust, Cyndi's List, USGenWeb (leads), state archives portals (e.g., Library of Virginia, Illinois IRAD, Missouri Digital Heritage, Utah Digital Newspapers).
- **Paid (ask user if they subscribe before relying on them):** Ancestry, Fold3 (military), Newspapers.com, GenealogyBank, AmericanAncestors / NEHGS (essential for New England), MyHeritage.

## 4. Logging & Proof
Log every search in `tools/research_log.py` (with `--control` before logging zero). Never mark a pre-1850 parent link `proven` from a census tick mark or online tree alone—corroborate with probate, deeds, church, or Bible records via [`references/proof-and-evidence.md`](proof-and-evidence.md).

---
*Adapted from the MIT-licensed [genealogia-skill-do-felipe](https://github.com/pelifether/genealogia-skill-do-felipe) (Felipe / pelifether, Genealogia Brasil contributors, and Nacho Iacovino's paper-trail).*
