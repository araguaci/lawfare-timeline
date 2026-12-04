#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Merge a small O Dragão e a Onça batch (main track only, §9 schema) into the corpus.

Reuses the renderer wrapper of scripts/sync_dragao_dez2026.py:
  - generates the posts in _posts/dragao-onca/ (two passes, so links between new ids resolve);
  - appends to _data/lawfare.json and _data/dragao-onca.json (aborts on any id collision);
  - optional --dg: D/G tags from a classificacao-padroes file, applied to lawfare.json and posts;
  - adds the new id to the 'connections' of the entries it connects to (both JSON files);
  - updates _data/claude.ai-corpus-ids-sync.json (main last_id / next_available).

Usage:
  python -I -S scripts/merge_dragao_main_batch.py <batch.json> [--dg <classificacao.json>]
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("sync_dragao", ROOT / "scripts" / "sync_dragao_dez2026.py")
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("batch")
    ap.add_argument("--dg", help="classificacao-padroes JSON with {'entradas': [{'id', 'tags'}]}")
    args = ap.parse_args()

    batch_p = Path(args.batch).resolve()
    batch = S.load(batch_p)
    lawfare_p = ROOT / "_data" / "lawfare.json"
    dragao_p = ROOT / "_data" / "dragao-onca.json"
    sync_p = ROOT / "_data" / "claude.ai-corpus-ids-sync.json"
    lf_style, dg_style, sy_style = S.file_style(lawfare_p), S.file_style(dragao_p), S.file_style(sync_p)
    lawfare, dragao, sync = S.load(lawfare_p), S.load(dragao_p), S.load(sync_p)

    entries = batch["entries"]
    if any(e.get("track", "main") != "main" for e in entries):
        sys.exit("ABORTADO: this script handles main-track entries only")
    new_ids = [e["id"] for e in entries]
    clash = sorted(set(new_ids) & {a["id"] for a in lawfare["assuntos"]})
    if clash:
        sys.exit(f"ABORTADO: ids already taken in lawfare.json: {clash}")
    expected = sync["tracks"]["main"].get("next_available")
    if min(new_ids) != expected:
        sys.exit(f"ABORTADO: first id {min(new_ids)} != next_available {expected} in the sync manifest")

    dg = {}
    if args.dg:
        dg = {e["id"]: e["tags"] for e in S.load(Path(args.dg))["entradas"]}

    g = S.load_renderer(ROOT)
    batch_file = Path(batch_p.name)
    for raw in entries:  # 1st pass: create files so the link index sees every new id
        e = g.normalize_lawfare_entry(dict(raw), batch_file)
        target = g.POSTS_DIR / f"{e['date']}-id{e['id']}-{g.slugify(e['title'])}.md"
        if target.exists():
            sys.exit(f"ABORTADO: post already exists: {target.name}")
        e["tags"] = S.series_tags(raw)
        rel, msg = g.generate_post_from_entry(e, batch_file.stem, batch_file)
        if not rel:
            sys.exit(f"ABORTADO: {msg}")

    new_assuntos = []
    for raw in entries:
        e = g.normalize_lawfare_entry(dict(raw), batch_file)
        e["tags"] = S.series_tags(raw)
        rel, msg = g.generate_post_from_entry(e, batch_file.stem, batch_file)
        if not rel:
            sys.exit(f"ABORTADO: {msg}")
        a = g.entry_to_assunto(e, rel)
        a["categoria"] = "dragao-onca"
        a["tipo_escandalo"] = raw.get("category") or "N/A"
        a["tags"] = S.series_tags(raw)
        if raw.get("evidence_status"):
            a["evidence_status"] = raw["evidence_status"]
        a["uf"] = raw.get("uf")
        new_assuntos.append((a, ROOT / rel))
        print(f"  post {e['id']}: {Path(rel).name}")

    # lawfare.json (with D/G), dragao-onca.json (without D/G, like the rest of the series)
    for a, post in new_assuntos:
        x = dict(a)
        x.pop("uf", None)
        x.pop("evidence_status", None)
        x["tags"] = x["tags"] + [t for t in dg.get(x["id"], []) if t not in x["tags"]]
        lawfare["assuntos"].append(x)
        y = dict(a)
        y["track"] = "main"
        dragao["assuntos"].append(y)
        # Post front matter: series posts use lowercase tags (p05, d02, g3). The renderer copies
        # `patterns` as given (P05), so every tag is lowercased here, then D/G are appended.
        text = post.read_text(encoding="utf-8")
        m = re.search(r"^tags: \[(.*)\]\r?$", text, re.M)
        cur = list(dict.fromkeys(str(t).lower() for t in json.loads("[" + m.group(1) + "]")))
        new = cur + [t.lower() for t in dg.get(a["id"], []) if t.lower() not in cur]
        text = text[: m.start()] + "tags: [" + ", ".join(json.dumps(t, ensure_ascii=False) for t in new) + "]" + text[m.end(1) + 1:]
        post.write_text(text, encoding="utf-8")

    # back-links: the entries a new id connects to also get it in their connections
    for raw in entries:
        targets = {int(c[3:]) for c in raw.get("connections") or [] if str(c).startswith("id_")}
        for data in (lawfare, dragao):
            for a in data["assuntos"]:
                if a.get("track", "main") == "main" and a.get("id") in targets:
                    conns = a.setdefault("connections", [])
                    if f"id_{raw['id']}" not in conns:
                        conns.append(f"id_{raw['id']}")

    lawfare["assuntos"].sort(key=lambda x: x.get("id") or 0)
    lawfare["total"] = len(lawfare["assuntos"])
    lawfare["data_extração"] = S.TODAY
    A = dragao["assuntos"]
    dragao["total"] = len(A)
    dragao["total_main"] = sum(1 for e in A if e.get("track") == "main")
    main_ids = [e["id"] for e in A if e.get("track") == "main"]
    dragao["id_ranges"]["main"].update({"min": min(main_ids), "max": max(main_ids), "next": max(main_ids) + 1})
    dragao["data_extracao"] = S.TODAY

    last = max(new_ids)
    tm = sync["tracks"]["main"]
    tm.setdefault("confirmed_batches", []).append(
        {"range": [min(new_ids), last], "status": "confirmed", "notes": f"{S.TODAY}: {batch['_meta'].get('nota', batch_p.name)}"})
    for k in ("last_id", "last_confirmed", "last_jekyll_published", "last_produced", "last_session_produced"):
        if k in tm or k == "last_id":
            tm[k] = last
    tm["next_available"] = last + 1
    sync["last_main_id"] = last
    sync["next_available"] = last + 1
    sync["updated"] = S.TODAY
    mt = sync.get("_meta", {}).get("tracks", {}).get("main")
    if mt:
        mt.update({"id_range": f"1–{last} (confirmed)", "last_confirmed": last, "last_jekyll_published": last,
                   "notes": f"lawfare.json confirmado até {last}. Próximo ID livre: {last + 1}."})

    S.dump_json(lawfare_p, lawfare, crlf=lf_style[0], trailing_nl=lf_style[1])
    S.dump_json(dragao_p, dragao, crlf=dg_style[0], trailing_nl=dg_style[1])
    S.dump_json(sync_p, sync, crlf=sy_style[0], trailing_nl=sy_style[1])
    print(f"lawfare.json {len(lawfare['assuntos'])} · dragao-onca.json {len(A)} · next main {last + 1}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
