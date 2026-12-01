#!/usr/bin/env python3
"""Scan the USAID Files (www.usaid.gov/files/*.pdf) for Brazil-related terms.

Item 2.4 of _data/todo/todo-usaid-files-brasil.md. Runs locally; only the short
result file needs to be read afterwards.

usaid.gov answers 403 to automated clients, so PDFs come from Wayback Machine
snapshots (id_ URLs return the original bytes). Each USAID filename ends with
the first 12 hex chars of the file's SHA-256; the script checks that to prove
the bytes are the published ones.

Usage:
  python tools/usaid_files_scan.py --out-dir <folder outside the repo>
  python tools/usaid_files_scan.py --out-dir <folder> --pdf-dir <folder with PDFs already downloaded>

Outputs in --out-dir:
  pdfs/                   downloaded files (untrusted; never executed)
  manifest.json           url, snapshot, sha256, prefix check per file
  ocorrencias-brasil.txt  one line per hit: file:page: term: context
  resumo.txt              counts per term and files without hits
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

TERMS = [
    "Brazil", "Brasil", "TSE", "Superior Electoral", "Barroso", "Moraes",
    "Fachin", "STF", "NetLab", "Sleeping Giants", "Lupa", "Aos Fatos",
    "Comprova", "Bolsonaro", "Lula",
]
# Short acronyms need word boundaries and case; names are case-insensitive.
CASE_SENSITIVE = {"TSE", "STF", "Lupa"}
CDX = ("https://web.archive.org/cdx/search/cdx?url=www.usaid.gov/files/&matchType=prefix"
       "&from=20261120&output=json&collapse=urlkey&filter=statuscode:200"
       "&fl=timestamp,original,mimetype")
UA = "lawfare-timeline-scan/1.0"


def fetch(url: str, timeout: int = 120) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def list_snapshots() -> list[tuple[str, str]]:
    rows = json.loads(fetch(CDX))
    out = []
    for ts, original, mime in rows[1:]:
        if original.lower().split("?")[0].endswith(".pdf") or "pdf" in mime:
            out.append((ts, original))
    return out


def sha_prefix_ok(name: str, digest: str) -> bool | None:
    m = re.search(r"-([0-9a-f]{12})\.pdf$", name)
    return None if not m else digest.startswith(m.group(1))


def download(snaps, pdf_dir: Path, manifest: dict) -> None:
    pdf_dir.mkdir(parents=True, exist_ok=True)
    for i, (ts, original) in enumerate(snaps, 1):
        name = original.rstrip("/").split("/")[-1].split("?")[0]
        dst = pdf_dir / name
        if not dst.exists():
            try:
                data = fetch(f"https://web.archive.org/web/{ts}id_/{original}")
            except Exception as exc:  # keep going; record the failure
                manifest[name] = {"url": original, "snapshot": ts, "erro": str(exc)}
                print(f"[{i}/{len(snaps)}] ERRO {name}: {exc}")
                continue
            dst.write_bytes(data)
            time.sleep(2)  # be gentle with the Archive
        digest = hashlib.sha256(dst.read_bytes()).hexdigest()
        manifest[name] = {"url": original, "snapshot": ts, "sha256": digest,
                          "prefixo_confere": sha_prefix_ok(name, digest)}
        print(f"[{i}/{len(snaps)}] {name}")


def pages_text(pdf: Path) -> list[str]:
    res = subprocess.run(["pdftotext", "-layout", str(pdf), "-"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace")
    return res.stdout.split("\f")


def scan(pdf_dir: Path, out_dir: Path) -> None:
    patterns = {t: re.compile(rf"\b{re.escape(t)}\b", 0 if t in CASE_SENSITIVE else re.I) for t in TERMS}
    hits, counts, files_with_hits = [], {t: 0 for t in TERMS}, set()
    pdfs = sorted(pdf_dir.glob("*.pdf"))
    for pdf in pdfs:
        for pno, page in enumerate(pages_text(pdf), 1):
            for line in page.splitlines():
                for term, rx in patterns.items():
                    if rx.search(line):
                        counts[term] += 1
                        files_with_hits.add(pdf.name)
                        hits.append(f"{pdf.name}:p{pno}: {term}: {' '.join(line.split())[:220]}")
    (out_dir / "ocorrencias-brasil.txt").write_text("\n".join(hits) + "\n", encoding="utf-8")
    lines = [f"arquivos varridos: {len(pdfs)}", f"arquivos com ocorrencia: {len(files_with_hits)}", ""]
    lines += [f"{t}: {n}" for t, n in counts.items()]
    lines += ["", "arquivos com ocorrencia:"] + sorted(files_with_hits)
    (out_dir / "resumo.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[:len(TERMS) + 3]))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", required=True, type=Path)
    ap.add_argument("--pdf-dir", type=Path, help="use PDFs already on disk; skip download")
    a = ap.parse_args()
    a.out_dir.mkdir(parents=True, exist_ok=True)
    pdf_dir = a.pdf_dir or a.out_dir / "pdfs"
    if not a.pdf_dir:
        manifest: dict = {}
        snaps = list_snapshots()
        print(f"snapshots de PDF encontrados: {len(snaps)} (esperado: 248)")
        download(snaps, pdf_dir, manifest)
        (a.out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        bad = [n for n, m in manifest.items() if m.get("prefixo_confere") is False]
        if bad:
            print(f"ATENCAO: SHA-256 nao confere com o nome em {len(bad)} arquivo(s): {bad[:5]}")
    scan(pdf_dir, a.out_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
