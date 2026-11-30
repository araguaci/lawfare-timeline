"""Count systemic-pattern tags (P01–P13) across _data/lawfare.json.

Rules:
- A tag counts if it matches P<n>, P0<n> or P<n>-<suffix> (case-insensitive).
- Sub-patterns fold into the parent row (P3-A/P3-B -> P3, P5-B -> P5, P6-B -> P6,
  P1-B -> P1, P12-B -> P12, P11-B -> P11). P4b stays a row of its own.
- Each entry counts once per row, even with several tags folding into it.
- Year comes from data_iso, falling back to data_evento.

Usage: python tools/count_patterns.py [--year 2026] [--markdown]
"""
import argparse
import collections
import json
import re

TAG = re.compile(r"^[Pp]0?(\d{1,2})(?:-?([A-Za-z]))?$")
NAMES = {
    "P1": "anulação processual", "P2": "inversão / retaliação", "P3": "captura judicial",
    "P4": "narrativa", "P4b": "both-sidesism", "P5": "recurso público", "P6": "silêncio e prescrição",
    "P7": "captura transgeracional", "P8": "fintechs", "P9": "captura cultural",
    "P10": "infraestrutura compartilhada", "P11": "loop de extração", "P12": "capacidade analítica",
    "P13": "porta giratória",
}


def row_of(tag):
    m = TAG.match(str(tag).strip())
    if not m:
        return None
    n, suffix = int(m.group(1)), (m.group(2) or "").lower()
    if not 1 <= n <= 13:
        return None
    if n == 4 and suffix == "b":
        return "P4b"
    return f"P{n}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", default="2026")
    ap.add_argument("--markdown", action="store_true")
    args = ap.parse_args()

    entries = json.load(open("_data/lawfare.json", encoding="utf-8"))["assuntos"]
    total, in_year = collections.Counter(), collections.Counter()
    tagged = tagged_year = year_entries = 0
    by_cat = collections.defaultdict(lambda: [0, 0])
    for e in entries:
        year = str(e.get("data_iso") or e.get("data_evento") or "")[:4]
        rows = {r for r in (row_of(t) for t in e.get("tags", [])) if r}
        is_year = year == args.year
        year_entries += is_year
        cat = by_cat[e.get("categoria") or "(sem)"]
        cat[0] += 1
        if rows:
            tagged += 1
            tagged_year += is_year
            cat[1] += 1
        for r in rows:
            total[r] += 1
            in_year[r] += is_year

    order = sorted(total, key=lambda r: (-in_year[r], -total[r]))
    if args.markdown:
        print(f"| Padrão | Entradas | Em {args.year} |\n|---|---|---|")
        for r in order:
            print(f"| {r} · {NAMES[r]} | {total[r]} | {in_year[r]} |")
    else:
        for r in order:
            print(f"{r:4} {NAMES[r]:30} {total[r]:5} {in_year[r]:5}")
    print(f"\nentries: {len(entries)}  with pattern tag: {tagged} ({tagged / len(entries):.0%})")
    print(f"{args.year}: {year_entries}  with pattern tag: {tagged_year} ({tagged_year / max(year_entries, 1):.0%})")
    print("\nuncovered categories (entries without pattern tag, top 10):")
    for cat, (n, t) in sorted(by_cat.items(), key=lambda x: -(x[1][0] - x[1][1]))[:10]:
        print(f"  {cat:22} {n - t:5} of {n:5} untagged")


if __name__ == "__main__":
    main()
