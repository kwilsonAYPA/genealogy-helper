#!/usr/bin/env python3
"""Generate historical American and European spelling variants for genealogy searches.

Ported to English and expanded for American, British/Irish, German, Scandinavian,
Dutch, French, and Italian naming from grafias.py in genealogia-skill-do-felipe
(Felipe / pelifether, MIT).
"""
import argparse
import itertools
import json
import re
import unicodedata

SPECIAL_MAP = {"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss", "æ": "ae", "ø": "oe", "å": "aa", "þ": "th", "ð": "d", "ł": "l"}

SWAPS = [
    (r"^mac|^mc", ["mac", "mc", "m'"]),
    (r"^o'", ["o'", "o", ""]),
    (r"sson$|ssen$|son$|sen$", ["son", "sen", "sson", "ssen", "s"]),
    (r"datter$|dotter$|sdatter$|sdotter$", ["datter", "dotter", "sdatter", "sdotter"]),
    (r"mann$|man$", ["man", "mann"]),
    (r"berg$|burg$|burgh$", ["berg", "burg", "burgh"]),
    (r"feld$|field$", ["feld", "field"]),
    (r"stein$|stine$", ["stein", "stine"]),
    (r"ley$|ly$|leigh$", ["ley", "ly", "leigh"]),
    (r"ton$|town$", ["ton", "town"]),
    (r"eau$|o$", ["eau", "o", "eaux"]),
    (r"sch|sh", ["sch", "sh", "s"]),
    (r"ph|ff|f", ["f", "ph", "ff", "v"]),
    (r"gh", ["gh", "f", "g", ""]),
    (r"ck|kk|k", ["k", "ck", "c", "q"]),
    (r"ch", ["ch", "c", "k", "sh"]),
    (r"th|dt|tt|t", ["t", "th", "tt", "dt", "d"]),
    (r"tz|zz|z", ["z", "tz", "ts", "s"]),
    (r"ss|sz|s", ["s", "ss", "z", "c"]),
    (r"qu", ["qu", "kw", "cw", "k"]),
    (r"ij|ey|ie|ei|y", ["y", "ie", "ey", "ei", "i", "ij"]),
    (r"ae|oe|ue|aa", ["ae", "a", "e", "oe", "o", "ue", "u", "aa"]),
    (r"ou|ow", ["ou", "ow", "o", "u"]),
    (r"ea|ee", ["ea", "ee", "e", "i"]),
    (r"ll|l", ["l", "ll"]),
    (r"rr|r", ["r", "rr"]),
    (r"nn|n", ["n", "nn", "m"]),
    (r"mm|m", ["m", "mm", "n"]),
    (r"pp|p", ["p", "pp", "b"]),
    (r"dd|d", ["d", "dd", "t"]),
    (r"bb|b", ["b", "bb", "p", "v"]),
    (r"gg|g", ["g", "gg", "j", "k"]),
    (r"cc|c", ["c", "cc", "k", "s"]),
    (r"v|w", ["v", "w", "f"]),
    (r"i", ["i", "y", "e"]),
    (r"e", ["e", "i", "a"]),
    (r"a", ["a", "e", "o"]),
    (r"o", ["o", "u", "a"]),
    (r"u", ["u", "o", "e"]),
    (r"h", ["h", ""]),
]


def normalize_name(text: str, expand_special: bool = False) -> str:
    out = []
    for ch in text.strip().lower():
        if expand_special and ch in SPECIAL_MAP:
            out.append(SPECIAL_MAP[ch])
            continue
        if ch == "ß":
            out.append("ss")
            continue
        if ch == "ø":
            out.append("o")
            continue
        if ch == "æ":
            out.append("ae")
            continue
        if ch == "ł":
            out.append("l")
            continue
        out.extend(c for c in unicodedata.normalize("NFD", ch) if not unicodedata.combining(c))
    return "".join(out)


def tokenize(name: str) -> list[tuple[str, list[str]]]:
    i, chunks = 0, []
    while i < len(name):
        for pat, repls in SWAPS:
            m = re.compile(pat).match(name, i)
            if m and m.group():
                cur = m.group()
                alts = [r for r in repls if r != cur and (i > 0 or len(r) < 2 or r[0] != r[1])]
                chunks.append((cur, alts))
                i = m.end()
                break
        else:
            chunks.append((name[i], []))
            i += 1
    return chunks


def swap_weight(chunk: str) -> int:
    if chunk in ("s", "ss", "z", "ph", "f", "k", "ck", "c", "i", "y", "ie", "ey", "ae", "oe", "ue", "aa", "son", "sen", "sson", "mac", "mc"):
        return 0
    return 2 if chunk in ("a", "e", "o", "u") else 1


def generate_variants(raw_name: str, two_edits: bool = False, limit: int = 35) -> list[str]:
    seeds = []
    for expand in (False, True):
        norm = normalize_name(raw_name, expand_special=expand)
        if norm and norm not in seeds:
            seeds.append(norm)
    seen = set(seeds)
    results = list(seeds[1:])
    for seed in seeds:
        chunks = tokenize(seed)
        base = [c for c, _ in chunks]
        singles = sorted(
            ((rank, idx, repl) for idx, (_, repls) in enumerate(chunks) for rank, repl in enumerate(repls)),
            key=lambda x: (x[0] + swap_weight(base[x[1]]), x[1]),
        )
        groups = [[(idx, repl)] for _, idx, repl in singles]
        if two_edits:
            top = [(idx, repl) for rank, idx, repl in singles if rank == 0][:10]
            groups.extend([list(pair) for pair in itertools.combinations(top, 2) if pair[0][0] != pair[1][0]])
        for grp in groups:
            buf = list(base)
            for idx, repl in grp:
                buf[idx] = repl
            cand = "".join(buf)
            if cand and cand not in seen:
                seen.add(cand)
                results.append(cand)
                if len(results) >= limit:
                    return results
    return results


def wildcard_queries(raw_name: str) -> list[str]:
    norm = normalize_name(raw_name, expand_special=False)
    chunks = tokenize(norm)
    out = []
    for idx, (cur, alts) in enumerate(chunks):
        if not alts or idx == 0:
            continue
        q = "".join("?" if j == idx else c for j, (c, _) in enumerate(chunks))
        if sum(ch.isalpha() for ch in q) >= 3 and q not in out:
            out.append(q)
    if len(norm) >= 5:
        star = norm[: max(3, len(norm) - 3)] + "*"
        if star not in out:
            out.append(star)
    return out[:10]


def variant_regex(raw_name: str) -> str:
    norm = normalize_name(raw_name, expand_special=False)
    chunks = tokenize(norm)
    parts = []
    for cur, alts in chunks:
        opts = [re.escape(cur)] + [re.escape(a) for a in alts[:3]]
        parts.append(f"(?:{'|'.join(opts)})" if len(opts) > 1 else opts[0])
    return "".join(parts)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("name")
    parser.add_argument("--two", action="store_true")
    parser.add_argument("--limit", type=int, default=30)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    data = {
        "input": args.name,
        "normalized": normalize_name(args.name),
        "variants": generate_variants(args.name, two_edits=args.two, limit=args.limit),
        "wildcards": wildcard_queries(args.name),
        "regex": variant_regex(args.name),
    }
    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print(f"Input:      {data['input']} (normalized: {data['normalized']})")
        print(f"Variants:   {', '.join(data['variants'])}")
        print(f"Wildcards:  {', '.join(data['wildcards'])}")
        print(f"Regex:      {data['regex']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
