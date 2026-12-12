"""Count systemic-pattern tags (P01–P14) across _data/lawfare.json.

Rules:
- A tag counts if it matches P<n>, P0<n> or P<n>-<suffix> (case-insensitive).
- Sub-patterns fold into the parent row (P3-A/P3-B -> P3, P5-B -> P5, P6-B -> P6,
  P1-B -> P1, P12-B -> P12, P11-B -> P11, P6-C -> P6, P13-B/P13-C -> P13). P4b stays a row of its own.
- Each entry counts once per row, even with several tags folding into it.
- Year comes from data_iso, falling back to data_evento.
- The tag "sem-padrao" marks an entry that was classified and activates no pattern.
  Coverage counts it as classified; it adds to no pattern row.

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
    "P13": "porta giratória", "P14": "espionagem de Estado",
}


def row_of(tag):
    m = TAG.match(str(tag).strip())
    if not m:
        return None
    n, suffix = int(m.group(1)), (m.group(2) or "").lower()
    if not 1 <= n <= 14:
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
    # entries marked as duplicates (meta.duplicata_de) are kept in the file but not counted
    n_all = len(entries)
    entries = [e for e in entries if not (e.get("meta") or {}).get("duplicata_de")]
    total, in_year = collections.Counter(), collections.Counter()
    tagged = tagged_year = year_entries = no_pattern = 0
    by_cat = collections.defaultdict(lambda: [0, 0])
    for e in entries:
        year = str(e.get("data_iso") or e.get("data_evento") or "")[:4]
        tags = [str(t).strip().lower() for t in e.get("tags", [])]
        rows = {r for r in (row_of(t) for t in tags) if r}
        classified = bool(rows) or "sem-padrao" in tags
        no_pattern += classified and not rows
        is_year = year == args.year
        year_entries += is_year
        cat = by_cat[e.get("categoria") or "(sem)"]
        cat[0] += 1
        if classified:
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
    print(f"\nduplicates skipped: {n_all - len(entries)} of {n_all}")
    print(f"\nentries: {len(entries)}  classified: {tagged} ({tagged / len(entries):.0%})"
          f"  of which sem-padrao: {no_pattern}")
    print(f"{args.year}: {year_entries}  classified: {tagged_year} ({tagged_year / max(year_entries, 1):.0%})")
    print("\nunclassified by category (top 10):")
    for cat, (n, t) in sorted(by_cat.items(), key=lambda x: -(x[1][0] - x[1][1]))[:10]:
        print(f"  {cat:22} {n - t:5} of {n:5} unclassified")


if __name__ == "__main__":
    main()
