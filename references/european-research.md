# Genealogy European Research

Part of [Genealogy Helper](../SKILL.md). If you opened this file from a link, the other files are under `https://raw.githubusercontent.com/kwilsonAYPA/genealogy-helper/main`. Paths that start with `tools/` or `example/` belong to the helper; `./my-family/` belongs in the user's own folder.

Never jump across the ocean on a surname and country alone. First **pin down the exact European village, parish, or *comune*** and the **original-language name** from destination records (naturalization, passenger lists, church marriages/baptisms, obituaries, tombstones, siblings' records, and hometown clusters).

## 1. Country-by-Country Research Guides (Free vs. Paid)

| Region | Key Record Types | Primary Free Sources | Key Paid / Credit Sources |
|---|---|---|---|
| **England & Wales** | Civil registration (from July 1837), Census (1841–1921), Church of England parish registers (from 1538), Bishop's Transcripts, Nonconformist registers, PCC & diocesan probate | **FreeBMD**, **FreeREG**, **FreeCEN**, FamilySearch, GRO index (`gro.gov.uk`—shows mothers' maiden names from 1837!), The National Archives (Discovery) | Ancestry, Findmypast (strongest parish & British newspapers), TheGenealogist, GRO PDF certificates |
| **Scotland** | Statutory registers (from 1855—rich in parents' names & mothers' maiden names), Old Parish Registers (OPRs, pre-1855), Census (1841–1921), Kirk Session & Sasines | FamilySearch indexes, National Records of Scotland catalog | **ScotlandsPeople** (official pay-per-view credits for images), Findmypast, Ancestry |
| **Ireland** | Civil registration (from 1864; non-Catholic marriages from 1845), 1901 & 1911 censuses (1821–1851 mostly lost in 1922 fire), Catholic parish registers, Griffith's Valuation, Tithe Applotment Books | **IrishGenealogy.ie** (free civil & some church), **NLI Catholic Parish Registers** (`registers.nli.ie`), National Archives of Ireland (1901/1911 census), PRONI (Northern Ireland) | RootsIreland (paid transcripts), Findmypast, Ancestry |
| **Germany & Austria** | Civil registry (*Standesamt*, Prussia 1874, Empire 1876), Church books (*Kirchenbücher*—Catholic & Protestant), *Ortsfamilienbücher* (village lineage books), emigration lists | **Matricula Online** (free Catholic church images, unindexed), **Meyers Gazetteer** (`meyersgaz.org`—locates historic parish & civil jurisdiction), FamilySearch, CompGen / OFBs, Hamburg departure indexes (partial) | **Archion** (paid Protestant church images), Ancestry (Hamburg lists, Berlin/Prussian civil) |
| **Scandinavia (DK, NO, SE)** | Parish registers (*Kirkebøger / Kirkebøker / Kyrkböcker*), Clerical Surveys (*Husförhörslängder* in Sweden—tracks whole households year-by-year!), censuses, probate (*Skifteprotokoller*) | **Digitalarkivet** (Norway—100% free!), **Riksarkivet** (Sweden—free digitized parish & clerical books!), **Rigsarkivet / Arkivalieronline** (Denmark—free!), FamilySearch | **ArkivDigital** (Sweden—paid high-res color images & name indexes), Ancestry, MyHeritage |
| **Netherlands** | Civil registration (*Burgerlijke Stand*, from 1811), Population Registers (*Bevolkingsregisters*), DTB church books (pre-1811), notarial archives | **OpenArch** (`openarch.nl`), **WieWasWie** (free search, many free images), Regional Archives (e.g., Amsterdam Stadsarchief), FamilySearch | WieWasWie (paid premium filters/extras) |
| **France** | Civil registration (*État civil*, from 1792), Parish registers (*Registres paroissiaux*, pre-1792), Censuses (*Recensements*), Notarial records | **Archives Départementales** (almost all departments free online!), **Filae / Geneanet** (partial free indexes), FamilySearch | Filae, Geneanet Premium |
| **Switzerland** | Civil registry (from 1876), *Bürgerregister* (citizenship registers by **place of origin / *Heimatort***, not just residence!), parish books | Cantonal state archives (increasingly free online), FamilySearch, *Historisches Lexikon der Schweiz* | Paid cantonal/private indexes where applicable |
| **Italy** | Civil registration (*Stato Civile*, Napoleonic 1806–1815, Southern 1809+, unified 1866+), Parish registers (diocesan archives, Latin) | **Portale Antenati** (`antenati.cultura.gov.it`—free civil images by *comune*!), FamilySearch | Local/diocesan requests |

## 2. European Naming Traps
- **Patronymics (Scandinavia, Wales, Friesland):** A child's surname came from the father's given name (*Lars Pedersen*'s son is *Anders Larsen*; daughter is *Maren Larsdatter*). In Norway and Sweden, people also used a **farm name** (*gårdsnavn*) that changed whenever they moved farms! Track the farm, not just the surname.
- **German & Dutch particles / spellings:** Check *umlauts* (`ä/ae`, `ö/oe`, `ü/ue`), `ß/ss`, `von/van/de/der`, and regional dialects. Use `tools/name_variants.py`.
- **Jurisdiction shifts:** Borders moved constantly (Prussia, Poland, Alsace-Lorraine, Schleswig-Holstein, Austro-Hungarian Empire). Always use a historical gazetteer (**Meyers Gazetteer**, **GENUKI**, **FamilySearch Wiki**) to find which parish and archive held the records in that exact year.

## 3. Medieval & Royal-Gateway Lines (High-Risk Zone)
When research reaches the 1500s or earlier—especially claimed **gateway ancestors** (colonial immigrants linked to European nobility or royalty)—apply **strict skepticism**:
- **Never trust unsourced online trees** (FamilySearch Tree, Geni, WikiTree, Ancestry) for pre-1600 links. Centuries of recycled errors live there.
- **Watch for known 19th/early-20th-century fabricators:** Pedigrees traced to **Gustave Anjou**, **Horatio Gates Somerby**, or uncritical Victorian county histories are notorious for forged charters and invented parent-child links.
- **Require peer-reviewed modern scholarship and primary sources:** Cross-check against Douglas Richardson's *Magna Carta Ancestry* / *Royal Ancestry* / *Plantagenet Ancestry*, *The Complete Peerage*, *The American Genealogist* (TAG), *NEHGR*, *Foundations* (FMG), and original charters, *Inquisitions Post Mortem* (IPMs), feet of fines, visitations (verify—visitations contain errors!), and wills.
- If a pre-1600 link cannot be tied to primary medieval records or vetted modern scholarship, downgrade it to `lead` and state the exact evidentiary gap.

---
*Adapted from the MIT-licensed [genealogia-skill-do-felipe](https://github.com/pelifether/genealogia-skill-do-felipe) (Felipe / pelifether, Genealogia Brasil contributors, and Nacho Iacovino's paper-trail).*
