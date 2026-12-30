# Genealogy Tree and Book Builder

Part of [Genealogy Helper](../SKILL.md). If you opened this file from a link, the other files are under `https://raw.githubusercontent.com/kwilsonAYPA/genealogy-helper/main`. Paths that start with `tools/` or `example/` belong to the helper; `./my-family/` belongs in the user's own folder.

Maintain a clean, local record of every sourced fact and turn it into an offline interactive HTML family tree and printable family book that opens directly in any modern web browser.

## 1. Local Folder & Tools
Store the family in `./my-family/` inside the user's own working folder:
- `./my-family/research_plan.md` — access mode, starting people, and research questions.
- `./my-family/tree.json` — structured family data (people, parent-child link grades, places with coordinates, source documents, and book chapters). See `example/sample_family.json` for a complete fictional example.
- `./my-family/log/searches.jsonl` & `./my-family/log/pages.jsonl` — append-only research diary.
- `./my-family/evidence/` — saved record images, transcriptions, and proof arguments.
- `./my-family/pending_fs_edits/` — proposed shared-tree changes awaiting the user's approval.
- `./my-family/output/family_tree.html` — private interactive HTML (all views + printable book).
- `./my-family/output/family_tree_share.html` — shareable HTML with living people anonymized.

Python 3 tools (standard library only, no extra packages) are in `tools/`. Keep `tools/template.html` beside `tools/build_page.py`. Run the commands below from the user's own working folder. If the helper is installed in a different folder, put the location of that helper in front of `tools/`, and still save the family's files in the user's `./my-family/`. If the Python command on your computer is `python` or `py` instead of `python3`, use that command. Each tool explains its options with `--help`.

### A. Research Log (`tools/research_log.py`)
```bash
# Check what was already searched before searching again
python3 tools/research_log.py --dir ./my-family/log check "Worcester County" 1850

# Log a finished search (--control is REQUIRED when --found is "none" / "not found")
python3 tools/research_log.py --dir ./my-family/log search \
  "Worcester County, MA" "1850 US Census" "1850" \
  --read "Sutton town pages 135-150" --who "John Alderbrook" \
  --found "none" --control "Samuel Putnam, known Sutton resident, appeared on p. 141"

# Log a transcribed record page
python3 tools/research_log.py --dir ./my-family/log page \
  "Sutton Town Records, Vol. 3" "42" "Marriage of John Alderbrook and Mary Hale, 14 Oct 1848"
```

### B. Name Spelling Variants (`tools/name_variants.py`)
Generates American & European historical spelling variants (English/Scottish/Irish, German umlauts/consonants, Scandinavian patronymics/letters, Dutch, French, Italian), wildcard queries, and a regex:
```bash
python3 tools/name_variants.py "Lindholm"
python3 tools/name_variants.py "Schäfer" --two
python3 tools/name_variants.py "MacPherson" --json
```

### C. Interactive Page & Book Builder (`tools/build_page.py`)
Validates `tree.json` (duplicate IDs, missing links, impossible dates, invalid proof grades, cycles), protects living people's privacy, and outputs a self-contained HTML file:
```bash
# Build private copy (living people stripped to name + relationships only)
python3 tools/build_page.py ./my-family/tree.json \
  -o ./my-family/output/family_tree.html

# Build shareable copy (living people anonymized; docs citing living people removed)
python3 tools/build_page.py ./my-family/tree.json --share \
  -o ./my-family/output/family_tree_share.html
```

## 2. `tree.json` Schema Highlights
- **`people`:** `id`, `name`, `sex` (`M`/`F`/`U`), `living` (bool), `fs_pid` (optional FamilySearch ID), `birth` / `death` (`{year, date_text, place, text}`), `father`, `mother`, `spouses`, `summary`, `facts`, and separate link-grade objects `father_link` / `mother_link`:
  `{"grade": "proven|certain|probable|family|lead", "why": "...", "docs": ["doc-id"], "against": "...", "missing": "..."}`
- **`places`:** `id`, `name`, `lat`, `lon` (powers the offline SVG migration map).
- **`documents`:** `id`, `title`, `citation`, `url`, `image_read` (bool), `people` (list of person IDs).
- **`book`:** Ordered chapters (`title`, `paragraphs`, `sources`) rendered in the **Family Book** tab with clean print CSS (use your web browser's Print → Save to PDF).

## 3. Privacy & Quality Checks
- Anyone without a death date born within the last 110 years (or explicitly marked `"living": true`) is automatically treated as living by `tools/build_page.py`.
- Write only what the records and the family support. Cite sources under each chapter. Leave unknown details unknown, and never invent dialogue or scenes.
- Never embed external fonts, online maps, or third-party trackers in the generated HTML—keep it 100% self-contained and offline-ready.
- Before sharing, read every tab of the shared copy. The builder removes details stored in living people's records, but titles, book chapters, evidence notes, and places can still reveal living people if those fields mention them. Remove any such details, anonymize living people in the shared book's text, and leave out FamilySearch images. Ask the user before including sensitive discoveries such as adoption, imprisonment, or unexpected parentage.
- If you cannot run Python, offer the user the data and a plainly written summary to save, and explain how to build the page later with Python.

---
*Adapted from the MIT-licensed [genealogia-skill-do-felipe](https://github.com/pelifether/genealogia-skill-do-felipe) (Felipe / pelifether, Genealogia Brasil contributors, and Nacho Iacovino's paper-trail).*
