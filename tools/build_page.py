#!/usr/bin/env python3
"""Validate a family tree JSON, scrub living people's privacy, and build a
self-contained offline HTML interactive tree, migration map, timeline, and
printable family book (zero external CDNs or online services).

Ported to English and adapted from montar.py in genealogia-skill-do-felipe
(Felipe / pelifether, MIT).
"""
import argparse
import copy
import datetime
import html
import json
import sys
from pathlib import Path

VALID_GRADES = {"proven", "certain", "probable", "family", "lead"}
LIVING_CUTOFF_YEARS = 110
TEMPLATE = Path(__file__).resolve().parent / "template.html"


def validate_tree(data: dict) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    people = data.get("people", [])
    docs = {d["id"]: d for d in data.get("documents", []) if "id" in d}
    places = {pl["id"]: pl for pl in data.get("places", []) if "id" in pl}

    by_id: dict[str, dict] = {}
    for p in people:
        pid = p.get("id")
        if not pid:
            errors.append("Person missing 'id'")
            continue
        if pid in by_id:
            errors.append(f"Duplicate person id: {pid}")
        by_id[pid] = p

    for pid, p in by_id.items():
        for rel in ("father", "mother"):
            parent_id = p.get(rel)
            if parent_id and parent_id not in by_id:
                errors.append(f"{pid}: {rel} '{parent_id}' does not exist")
            link = p.get(f"{rel}_link")
            if link:
                grade = link.get("grade")
                if grade not in VALID_GRADES:
                    errors.append(f"{pid}: invalid {rel}_link grade '{grade}'")
                for doc_id in link.get("docs", []):
                    if doc_id not in docs:
                        errors.append(f"{pid}: {rel}_link cites unknown doc '{doc_id}'")
                if grade == "proven" and not link.get("docs"):
                    warnings.append(f"{pid}: {rel}_link marked 'proven' without cited docs")
                elif grade == "proven" and not any(docs.get(d, {}).get("image_read") for d in link.get("docs", [])):
                    warnings.append(f"{pid}: {rel}_link marked 'proven' using only index-only (unread image) docs")
                if grade == "lead" and parent_id in by_id:
                    par_node = by_id[parent_id]
                    for prel in ("father_link", "mother_link"):
                        if (par_node.get(prel) or {}).get("grade") in ("proven", "certain", "probable"):
                            warnings.append(f"{pid}: ancestor '{parent_id}' above a 'lead' link has graded parents; do not treat ancestors above a lead as proven kin")
        b_year = (p.get("birth") or {}).get("year")
        d_year = (p.get("death") or {}).get("year")
        if b_year and d_year and d_year < b_year:
            warnings.append(f"{pid}: death year ({d_year}) is before birth year ({b_year})")
        for ev_key in ("birth", "death"):
            ev = p.get(ev_key) or {}
            if ev.get("place") and ev["place"] not in places:
                warnings.append(f"{pid}: {ev_key} place '{ev['place']}' not in places[]")
        for rel in ("father", "mother"):
            par = by_id.get(p.get(rel) or "")
            if par and b_year:
                pb = (par.get("birth") or {}).get("year")
                pd = (par.get("death") or {}).get("year")
                if pb and b_year - pb < 12:
                    warnings.append(f"{pid}: {rel} '{par['id']}' was under 12 at birth ({b_year - pb})")
                if pd and (b_year > pd + (1 if rel == "father" else 0)):
                    warnings.append(f"{pid}: born ({b_year}) after {rel} '{par['id']}' died ({pd})")

    for pid in by_id:
        visited = set()
        stack = [pid]
        while stack:
            cur = stack.pop()
            if cur in visited:
                errors.append(f"Cycle detected involving '{pid}'")
                break
            visited.add(cur)
            node = by_id.get(cur, {})
            for rel in ("father", "mother"):
                if node.get(rel) in by_id:
                    stack.append(node[rel])
    return errors, warnings


def protect_living(data: dict, share: bool = False) -> dict:
    out = copy.deepcopy(data)
    cutoff = datetime.date.today().year - LIVING_CUTOFF_YEARS
    living_ids: set[str] = set()
    for p in out.get("people", []):
        b_year = (p.get("birth") or {}).get("year")
        has_death = bool(p.get("death"))
        is_living = bool(p.get("living")) or (not has_death and (b_year is None or b_year >= cutoff))
        if is_living:
            living_ids.add(p["id"])
            keep = {k: p[k] for k in ("id", "name", "sex", "father", "mother", "spouses", "father_link", "mother_link") if k in p}
            keep["living"] = True
            if share:
                keep["name"] = "Living Relative"
            p.clear()
            p.update(keep)
    if share and living_ids:
        removed_docs = {d["id"] for d in out.get("documents", []) if any(pid in living_ids for pid in d.get("people", []))}
        out["documents"] = [d for d in out.get("documents", []) if d["id"] not in removed_docs]
        for ch in out.get("book", []):
            ch["sources"] = [s for s in ch.get("sources", []) if s not in removed_docs]
        for p in out.get("people", []):
            for lk in ("father_link", "mother_link"):
                if p.get(lk) and p[lk].get("docs"):
                    p[lk]["docs"] = [d for d in p[lk]["docs"] if d not in removed_docs]
    return out


def safe_json_for_script(obj: dict) -> str:
    raw = json.dumps(obj, ensure_ascii=False)
    return raw.replace("</", "<\\/").replace("<!--", "<\\!--")


def render_html(data: dict) -> str:
    tpl = TEMPLATE.read_text(encoding="utf-8")
    return (
        tpl.replace("__TITLE__", html.escape(data.get("title", "Family History")))
        .replace("__SUBTITLE__", html.escape(data.get("subtitle", "Sourced Family Tree & Book")))
        .replace("__DATA__", safe_json_for_script(data))
    )


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_json")
    parser.add_argument("-o", "--output", required=True)
    parser.add_argument("--share", action="store_true")
    args = parser.parse_args(argv)
    data = json.loads(Path(args.input_json).read_text(encoding="utf-8"))
    errors, warnings = validate_tree(data)
    for w in warnings:
        print(f"WARNING: {w}", file=sys.stderr)
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    safe_data = protect_living(data, share=args.share)
    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(render_html(safe_data), encoding="utf-8")
    print(f"Built {out_path} ({len(safe_data.get('people', []))} people, share={args.share})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
