#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Aplica o patch "Dragão e a Onça — dez/2026" em entradas JÁ existentes
(1760, 1757, 1758, 1712, 1745, 1674) do lawfare.json e do dragao-onca.json.

Sem --apply só mostra o diff campo a campo (antes → depois) e não grava nada.

Mapeamento schema §9 do patch → schema legado do corpus:
  fields.result              -> impacto_diplomatico (regra de gerar_artigos_dragao_onca.py)
  fields.descricao_correcao  -> acrescentado ao fim de descricao ("Correção (dez/2026): …")
  fields.<outro>             -> mesma chave (substitui; cria se não existir)
  sources_add                -> URLs acrescentadas a fontes (sem duplicar)
  connections_add            -> acrescentadas a connections (sem duplicar)

Uso:
  python -I -S scripts/apply_patch_dragao_dez2026.py           # prévia
  python -I -S scripts/apply_patch_dragao_dez2026.py --apply   # grava e move o patch para processados
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATCH = ROOT / "_data" / "todo" / "_patches" / "patch-dragao-onca-dez2026-existentes.json"
DONE = ROOT / "_data" / "processados" / PATCH.name
TARGETS = [ROOT / "_data" / "lawfare.json", ROOT / "_data" / "dragao-onca.json"]
FIELD_MAP = {"result": "impacto_diplomatico"}
MISSING = "∅ (campo inexistente)"


def short(v) -> str:
    s = json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else v
    return s


def patched_copy(entry: dict, p: dict) -> dict:
    new = json.loads(json.dumps(entry))
    for k, v in (p.get("fields") or {}).items():
        if k == "descricao_correcao":
            base = new.get("descricao", "").rstrip()
            new["descricao"] = f"{base} Correção (dez/2026): {v}".strip()
            continue
        new[FIELD_MAP.get(k, k)] = v
    if p.get("sources_add"):
        fontes = [f for f in new.get("fontes") or [] if f != "N/A"]
        for s in p["sources_add"]:
            url = s.get("url") if isinstance(s, dict) else s
            if url and url not in fontes:
                fontes.append(url)
        new["fontes"] = fontes
    if p.get("connections_add"):
        conns = list(new.get("connections") or [])
        for c in p["connections_add"]:
            if c not in conns:
                conns.append(c)
        new["connections"] = conns
    return new


def diff(old: dict, new: dict) -> list[str]:
    out = []
    for k in sorted(set(old) | set(new)):
        a, b = old.get(k, MISSING), new.get(k, MISSING)
        if a == b:
            continue
        if isinstance(a, list) and isinstance(b, list) and b[: len(a)] == a:
            out.append(f"  {k}: + {short(b[len(a):])}")
            out.append(f"      (mantém {len(a)} item(ns) anteriores)")
        else:
            out.append(f"  {k}:")
            out.append(f"      antes : {short(a)}")
            out.append(f"      depois: {short(b)}")
    return out


def file_style(p: Path) -> tuple[bool, bool]:
    raw = p.read_bytes()
    return (b"\r\n" in raw[:4000], raw.endswith(b"\n"))


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    patch = json.loads(PATCH.read_text(encoding="utf-8"))
    datasets = {p: json.loads(p.read_text(encoding="utf-8")) for p in TARGETS}

    for p in patch["patches"]:
        tid = p["target_id"]
        print(f"\n=== {tid} ===" + (f"  · nota: {p['nota']}" if p.get("nota") else ""))
        shown = False
        for path, data in datasets.items():
            items = [a for a in data["assuntos"] if a.get("id") == tid and a.get("track", "main") == "main"]
            if len(items) != 1:
                sys.exit(f"ABORTADO: {tid} aparece {len(items)}x em {path.name}")
            old = items[0]
            new = patched_copy(old, p)
            if not shown:
                print("\n".join(diff(old, new)) or "  (sem mudança)")
                shown = True
            if args.apply:
                old.clear()
                old.update(new)
        print(f"  (igual em {', '.join(x.name for x in TARGETS)})")

    if not args.apply:
        print("\nPRÉVIA — nada gravado. Rode com --apply depois do OK.")
        return 0

    for path, data in datasets.items():
        crlf, nl = file_style(path)
        text = json.dumps(data, ensure_ascii=False, indent=2) + ("\n" if nl else "")
        if crlf:
            text = text.replace("\n", "\r\n")
        path.write_bytes(text.encode("utf-8"))
        print(f"gravado {path.relative_to(ROOT)}")
    shutil.move(str(PATCH), str(DONE))
    print(f"patch movido para {DONE.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
