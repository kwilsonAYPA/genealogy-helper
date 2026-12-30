#!/usr/bin/env python3
"""Genealogy research log: tracks completed searches and transcribed pages.

Prevents duplicate searches and rejects empty "not found" claims that lack a
control search. Ported to English and adapted from diario.py in
genealogia-skill-do-felipe (Felipe / pelifether, MIT) and log.py in
paper-trail (Nacho Iacovino, MIT).
"""
import argparse
import datetime
import json
import re
import sys
from pathlib import Path

ZERO_VALUES = {"none", "nothing", "not found", "no", "zero", "0", "nil", "empty", "nada"}


def append_jsonl(log_dir: Path, name: str, entry: dict) -> None:
    log_dir.mkdir(parents=True, exist_ok=True)
    record = {"date": datetime.date.today().isoformat(), **entry}
    with open(log_dir / f"{name}.jsonl", "a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, ensure_ascii=False) + "\n")
    print("logged")


def read_jsonl(log_dir: Path, name: str) -> list[dict]:
    path = log_dir / f"{name}.jsonl"
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def covers_year(years_str: str, year: int) -> bool:
    nums = [int(x) for x in re.findall(r"\d{4}", years_str)]
    return bool(nums) and min(nums) <= year <= max(nums)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dir", default="./my-family/log", help="Directory for searches.jsonl and pages.jsonl (default: ./my-family/log)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_search = sub.add_parser("search", help="Log a completed search")
    p_search.add_argument("place")
    p_search.add_argument("record_type")
    p_search.add_argument("years")
    p_search.add_argument("--read", required=True)
    p_search.add_argument("--who", required=True)
    p_search.add_argument("--found", required=True)
    p_search.add_argument("--control")

    p_page = sub.add_parser("page", help="Log a transcribed record page")
    p_page.add_argument("book")
    p_page.add_argument("page_num")
    p_page.add_argument("text")

    p_check = sub.add_parser("check", help="Check what was already searched for a place/year")
    p_check.add_argument("place")
    p_check.add_argument("year", nargs="?", type=int)

    args = parser.parse_args(argv)
    log_dir = Path(args.dir)

    if args.cmd == "search":
        if args.found.strip().lower() in ZERO_VALUES and not (args.control or "").strip():
            sys.exit(
                'Error: "not found" / "none" requires --control: a known person in that source '
                'found by the same search method.\n'
                'If the control also failed, log --found "search unreliable here" instead.'
            )
        append_jsonl(log_dir, "searches", {
            "place": args.place, "record_type": args.record_type, "years": args.years,
            "read": args.read, "who": args.who, "found": args.found, "control": args.control,
        })
    elif args.cmd == "page":
        if not args.text.strip():
            sys.exit("Error: provide what the page says, even if it turned out not to match.")
        append_jsonl(log_dir, "pages", {"book": args.book, "page_num": args.page_num, "text": args.text})
    elif args.cmd == "check":
        q = args.place.lower()
        searches = [x for x in read_jsonl(log_dir, "searches") if q in x["place"].lower() and (not args.year or covers_year(x["years"], args.year))]
        pages = [x for x in read_jsonl(log_dir, "pages") if q in (x["book"] + " " + x["text"]).lower()]
        print(f"{len(searches)} searches, {len(pages)} pages")
        for x in searches:
            print(f"- {x['date']} {x['place']}, {x['record_type']} {x['years']}, {x['who']}: {x['found']} (read: {x['read']}; control: {x.get('control') or 'none'})")
        for x in pages:
            print(f"- {x['date']} {x['book']}, p. {x['page_num']}: {x['text']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
