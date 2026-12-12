"""Count harm dimensions (D00-D12) and gravity (G0-G4) across _data/lawfare.json.

Dimensions and gravity are defined in METHODOLOGY.md §7c. They are orthogonal to the
systemic patterns (P01-P14): a pattern says how a mechanism repeats; a dimension says what
the event damages; gravity says how large the institutional effect is.

The script also measures the documentation state of each graded entry, so that the
most serious facts with the weakest evidence can be rescued first:
- propria:   at least one http source that is not a compilation, and a description of
             80+ characters that is not a file slug. A compilation is a URL cited by 4 or
             more entries dated in different years (a list of scandals, a timeline); a URL
             shared by several entries of the same year is the source of one series and
             counts as own;
- fraca:     has an http source but fails one of those two tests (only list or
             compilation sources, or a slug/short description);
- ausente:   no http source.

Usage: python tools/count_dimensions.py [--markdown] [--fila N]
"""
import argparse
import collections
import json
import re

DIMS = {
    "D00": "outras dimensões e contexto", "D01": "censura e controle da informação",
    "D02": "soberania e interferência externa", "D03": "mercado de decisões judiciais",
    "D04": "separação de poderes e governo por liminar", "D05": "desvio e corrupção",
    "D06": "privilégio e gasto perdulário", "D07": "crime organizado e leniência penal",
    "D08": "seletividade penal e persecução política", "D09": "vigilância e dados pessoais",
    "D10": "captura do ecossistema de opinião", "D11": "mandato e representação",
    "D12": "imparcialidade e decoro de autoridades",
}
GRADES = ["G1", "G2", "G3", "G4", "G0"]
SLUG = re.compile(r"^\d{4}-\d\d-\d\d-")
SHARED = 4  # a URL cited by this many entries, across different years, is a compilation


def doc_state(e, compilations):
    urls = [str(u).strip() for u in e.get("fontes") or [] if str(u).strip().startswith("http")]
    if not urls:
        return "ausente"
    desc = str(e.get("descricao") or "").strip()
    own = any(u not in compilations for u in urls)
    if own and len(desc) >= 80 and not SLUG.match(desc):
        return "propria"
    return "fraca"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--markdown", action="store_true")
    ap.add_argument("--fila", type=int, default=0, help="list the first N entries of the rescue queue")
    args = ap.parse_args()

    entries = json.load(open("_data/lawfare.json", encoding="utf-8"))["assuntos"]
    # entries marked as duplicates (meta.duplicata_de) are kept in the file but not counted
    n_all = len(entries)
    entries = [e for e in entries if not (e.get("meta") or {}).get("duplicata_de")]
    url_years = collections.defaultdict(list)
    for e in entries:
        year = str(e.get("data_evento") or e.get("data_iso") or "")[:4]
        for u in {str(u).strip() for u in e.get("fontes") or []}:
            if u.startswith("http"):
                url_years[u].append(year)
    compilations = {u for u, ys in url_years.items() if len(ys) >= SHARED and len(set(ys)) > 1}

    matrix = collections.defaultdict(collections.Counter)
    grades, docs = collections.Counter(), collections.Counter()
    graded = 0
    queue = []
    for e in entries:
        tags = [str(t).strip() for t in e.get("tags", [])]
        dims = [t for t in tags if t in DIMS]
        grade = next((t for t in tags if t in GRADES), None)
        if not dims or not grade:
            continue
        graded += 1
        grades[grade] += 1
        for d in dims:  # an entry with two dimensions counts in both rows
            matrix[d][grade] += 1
        state = doc_state(e, compilations)
        docs[(grade, state)] += 1
        if grade in ("G1", "G2") and state != "propria":
            queue.append((grade, state != "ausente", e["id"], dims[0], e.get("titulo", "")))

    if args.markdown:
        print("| Dimensão | G1 | G2 | G3 | G4 | G0 | Total |\n|---|---|---|---|---|---|---|")
        for d in DIMS:
            row = matrix[d]
            print(f"| {d} · {DIMS[d]} | " + " | ".join(str(row[g]) for g in GRADES) + f" | {sum(row.values())} |")
        print("\n| Gravidade | Fonte própria | Fonte fraca | Sem fonte | Total |\n|---|---|---|---|---|")
        for g in GRADES:
            print(f"| {g} | {docs[(g, 'propria')]} | {docs[(g, 'fraca')]} | {docs[(g, 'ausente')]} | {grades[g]} |")
    else:
        print(f"{'':48}" + "".join(f"{g:>6}" for g in GRADES))
        for d in DIMS:
            print(f"{d} {DIMS[d]:44}" + "".join(f"{matrix[d][g]:6}" for g in GRADES))
        print("\ndocumentation by grade (propria / fraca / ausente):")
        for g in GRADES:
            print(f"  {g}: {docs[(g, 'propria')]} / {docs[(g, 'fraca')]} / {docs[(g, 'ausente')]}")
    print(f"\nduplicates skipped: {n_all - len(entries)} of {n_all}")
    print(f"\ngraded entries: {graded}  rescue queue (G1-G2 without own source): {len(queue)}")

    if args.fila:
        queue.sort()
        for g, has_url, i, d, t in queue[: args.fila]:
            print(f"{g} {'fraca  ' if has_url else 'ausente'} {i:5} {d} {t[:90]}")


if __name__ == "__main__":
    main()
