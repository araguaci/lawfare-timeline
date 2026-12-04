#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Integra o lote "O Dragão e a Onça — atualização dez/2026" ao corpus.

O lote veio do claude.ai com IDs provisórios que já estavam ocupados
(main 2025-2058, temáticos T-277..T-279). Este script:

  renumerar  lê os originais em _data/processados/originais-claude-ai-dragao-onca-dez2026/ e grava as versões
             renumeradas (main 2116-2149, T-282..T-284), reescrevendo id,
             thematic_id, connections, id_NNNN e T-NNN no texto e o _meta.
  merge      gera os posts em _posts/dragao-onca/ (com o renderizador de
             scripts/gerar_artigos_dragao_onca.py) e acrescenta as entradas
             ao lawfare.json (só main) e ao dragao-onca.json (main + temáticos).
             Nunca sobrescreve: aborta se algum ID ou post já existir.
             --root-out aponta para uma cópia (ensaio) em vez do repo.
  sync       atualiza _data/claude.ai-corpus-ids-sync.json.

Uso:
  python -I -S scripts/sync_dragao_dez2026.py renumerar
  python -I -S scripts/sync_dragao_dez2026.py merge --root-out <pasta-de-ensaio>
  python -I -S scripts/sync_dragao_dez2026.py merge
  python -I -S scripts/sync_dragao_dez2026.py sync
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TODO = ROOT / "_data" / "todo"
ORIG = ROOT / "_data" / "processados" / "originais-claude-ai-dragao-onca-dez2026"
PATCH_DIR = TODO / "_patches"

ORIG_BATCH = ORIG / "lawfare-batch-dragao-onca-atualizacao-dez2026-2025-2058.json"
ORIG_THEMATIC = ORIG / "lawfare-thematic-T277-T279-dragao-onca.json"
ORIG_PATCH = ORIG / "patch-dragao-onca-dez2026-existentes.json"
ORIG_YML = ORIG / "dragao_onca_thematic_order.yml"

NEW_BATCH = TODO / "lawfare-batch-dragao-onca-atualizacao-dez2026-2116-2149.json"
NEW_THEMATIC = TODO / "lawfare-thematic-T282-T284-dragao-onca.json"
NEW_PATCH = PATCH_DIR / "patch-dragao-onca-dez2026-existentes.json"
NEW_YML = TODO / "dragao_onca_thematic_order.yml"

OLD_MAIN = range(2025, 2059)
MAIN_MAP = {old: 2116 + (old - 2025) for old in OLD_MAIN}
T_MAP = {277: 282, 278: 283, 279: 284}
TODAY = "2026-12-03"

# Slug do post temático (o renderizador da série usa o nome do arquivo)
T_SLUG = {
    282: "dragao-onca-nordeste-atlantico",
    283: "dragao-onca-amazonia-legal",
    284: "dragao-onca-fechamento-de-arcos",
}

UF_TAG = {
    "BR": "brasil-federal", "GO": "goias", "AM": "amazonas", "AP": "amapa",
    "BA": "bahia", "RJ": "rio-de-janeiro", "SP": "sao-paulo", "CE": "ceara",
    "RN": "rio-grande-do-norte", "PB": "paraiba", "MA": "maranhao",
    "SC": "santa-catarina", "PA": "para", "AC": "acre", "MT": "mato-grosso",
    "MG": "minas-gerais", "PR": "parana", "RS": "rio-grande-do-sul",
    "ES": "espirito-santo", "AL": "alagoas", "PI": "piaui", "PE": "pernambuco",
    "MS": "mato-grosso-do-sul", "RR": "roraima", "SE": "sergipe", "DF": "distrito-federal",
}


# ---------------------------------------------------------------- utilidades

def load(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def dump_json(p: Path, obj, crlf: bool = False, trailing_nl: bool = True) -> None:
    text = json.dumps(obj, ensure_ascii=False, indent=2)
    if trailing_nl:
        text += "\n"
    if crlf:
        text = text.replace("\r\n", "\n").replace("\n", "\r\n")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.encode("utf-8"))


def file_style(p: Path) -> tuple[bool, bool]:
    raw = p.read_bytes()
    return (b"\r\n" in raw[:4000], raw.endswith(b"\n"))


def remap_text(s: str) -> str:
    def rep_id(m: re.Match) -> str:
        n = int(m.group(2))
        return f"{m.group(1)}{MAIN_MAP.get(n, n)}"

    s = re.sub(r"\b(id_|id)(\d{4})\b", rep_id, s)
    s = re.sub(r"\bT-(27[7-9])\b", lambda m: f"T-{T_MAP[int(m.group(1))]}", s)
    s = re.sub(r"\b2025([–-])2058\b", r"2116\g<1>2149", s)
    return s


def remap_bare_ids_in_parens(s: str) -> str:
    def inner(m: re.Match) -> str:
        body = re.sub(
            r"(?<![\d/])(20[2-5]\d)(?![\d/])",
            lambda n: str(MAIN_MAP.get(int(n.group(1)), int(n.group(1)))),
            m.group(1),
        )
        if body != m.group(1):
            print(f"    ({m.group(1)}) -> ({body})")
        return f"({body})"

    return re.sub(r"\(([^()]*)\)", inner, s)


def remap_obj(o, key: str | None = None):
    if isinstance(o, dict):
        return {k: remap_obj(v, k) for k, v in o.items()}
    if isinstance(o, list):
        return [remap_obj(x, key) for x in o]
    if isinstance(o, int) and not isinstance(o, bool):
        if key in ("id", "target_id") and o in MAIN_MAP:
            return MAIN_MAP[o]
        if key == "id" and o in T_MAP:
            return T_MAP[o]
        return o
    if isinstance(o, str):
        return remap_text(o)
    return o


def fix_meta(meta: dict) -> dict:
    meta = dict(meta)
    meta["main_range"] = [2116, 2149]
    meta["thematic_range"] = ["T-282", "T-284"]
    meta["next_main"] = 2150
    meta["next_thematic"] = 285
    meta["sync_note"] = (
        "Renumerado em 2026-12-03 no repo: main 2025-2058 -> 2116-2149 e "
        "T-277..T-279 -> T-282..T-284 (os IDs provisórios já estavam ocupados; "
        "T-276 = Sun Tzu). Sync: main last_id=2149, next=2150; thematic last_id=284, next=285."
    )
    meta["renumeracao"] = {
        "main": {str(k): v for k, v in MAIN_MAP.items()},
        "thematic": {f"T-{k}": f"T-{v}" for k, v in T_MAP.items()},
        "data": TODAY,
    }
    return meta


# ---------------------------------------------------------------- renumerar

def cmd_renumerar(_args) -> int:
    for p in (ORIG_BATCH, ORIG_THEMATIC, ORIG_PATCH, ORIG_YML):
        if not p.is_file():
            sys.exit(f"falta o original: {p.relative_to(ROOT)}")
    for p in (NEW_BATCH, NEW_THEMATIC, NEW_PATCH):
        if p.exists():
            sys.exit(f"já existe, sem overwrite: {p.relative_to(ROOT)}")

    batch = load(ORIG_BATCH)
    them = load(ORIG_THEMATIC)
    patch = load(ORIG_PATCH)

    ids = [e["id"] for e in batch["entries"]]
    if ids != list(OLD_MAIN):
        sys.exit(f"IDs inesperados no batch: {ids[:3]}…")
    tids = [e["id"] for e in them["entries"]]
    if tids != [277, 278, 279]:
        sys.exit(f"IDs inesperados nos temáticos: {tids}")

    for data in (batch, them, patch):
        meta = data.pop("_meta")
        rest = remap_obj(data)
        data.clear()
        data["_meta"] = fix_meta(meta)
        data.update(rest)

    for e in them["entries"]:
        e["thematic_id"] = f"T-{e['id']}"
        # nos resumos temáticos os IDs aparecem nus entre parênteses: "(2042–2045)", "(2035, 2046)".
        # Só o summary: no analise do T-278, "(2019)" e "(2025)" são anos.
        e["summary"] = remap_bare_ids_in_parens(e.get("summary") or "")

    dump_json(NEW_BATCH, batch)
    dump_json(NEW_THEMATIC, them)
    dump_json(NEW_PATCH, patch)

    yml = ORIG_YML.read_text(encoding="utf-8")
    yml = re.sub(r"^(\s*-\s*)(27[7-9])\b", lambda m: f"{m.group(1)}{T_MAP[int(m.group(2))]}", yml, flags=re.M)
    NEW_YML.write_bytes(yml.replace("\r\n", "\n").replace("\n", "\r\n").encode("utf-8"))

    print("renumerado:")
    for p in (NEW_BATCH, NEW_THEMATIC, NEW_PATCH, NEW_YML):
        print("  ", p.relative_to(ROOT))
    return 0


# ---------------------------------------------------------------- merge

def load_renderer(root_out: Path):
    spec = importlib.util.spec_from_file_location(
        "gerar_artigos_dragao_onca", ROOT / "scripts" / "gerar_artigos_dragao_onca.py"
    )
    g = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(g)
    g.ROOT = root_out
    g.POSTS_DIR = root_out / "_posts" / "dragao-onca"
    # build_post_index captura POSTS_DIR como default na definição: forçar o diretório de saída
    orig_index = g.build_post_index
    g.build_post_index = lambda posts_dir=None: orig_index(g.POSTS_DIR)
    return g


def series_tags(entry: dict) -> list[str]:
    tags = ["dragao-onca"]
    uf = UF_TAG.get(str(entry.get("uf") or "").upper())
    if uf:
        tags.append(uf)
    for p in entry.get("patterns") or []:
        if p not in tags:
            tags.append(p)
    return tags


def cmd_merge(args) -> int:
    root_out = Path(args.root_out).resolve() if args.root_out else ROOT
    rehearsal = root_out != ROOT
    lawfare_p = root_out / "_data" / "lawfare.json"
    dragao_p = root_out / "_data" / "dragao-onca.json"
    posts_out = root_out / "_posts" / "dragao-onca"

    if rehearsal:
        # cópia dos dados e dos posts da série para o ensaio
        (root_out / "_data").mkdir(parents=True, exist_ok=True)
        for name in ("lawfare.json", "dragao-onca.json"):
            shutil.copy2(ROOT / "_data" / name, root_out / "_data" / name)
        if posts_out.exists():
            shutil.rmtree(posts_out)
        shutil.copytree(ROOT / "_posts" / "dragao-onca", posts_out)

    batch = load(NEW_BATCH)
    them = load(NEW_THEMATIC)
    lf_style = file_style(lawfare_p)
    dg_style = file_style(dragao_p)
    lawfare = load(lawfare_p)
    dragao = load(dragao_p)

    # ----- guardas
    taken = {a["id"] for a in lawfare["assuntos"]}
    new_ids = [e["id"] for e in batch["entries"]]
    clash = sorted(set(new_ids) & taken)
    if clash:
        sys.exit(f"ABORTADO: IDs main já ocupados em lawfare.json: {clash}")
    if any(1449 <= i <= 1511 for i in new_ids):
        sys.exit("ABORTADO: ID na faixa reservada 1449-1511")
    t_taken = {a.get("id") for a in dragao["assuntos"] if a.get("track") == "thematic"}
    sync = load(ROOT / "_data" / "claude.ai-corpus-ids-sync.json")
    t_taken |= {e["id"] for e in sync["tracks"]["thematic"].get("entries") or []}
    t_clash = sorted({e["id"] for e in them["entries"]} & t_taken)
    if t_clash:
        sys.exit(f"ABORTADO: temáticos já ocupados: {t_clash}")

    g = load_renderer(root_out)
    batch_file = Path(NEW_BATCH.name)  # o renderizador só olha o nome

    # ----- posts main (1ª passada só cria os arquivos, para o índice de links enxergar todos os IDs novos)
    for raw in batch["entries"]:
        e = g.normalize_lawfare_entry(dict(raw), batch_file)
        fname = f"{e['date']}-id{e['id']}-{g.slugify(e['title'])}.md"
        target = g.POSTS_DIR / fname
        if target.exists():
            sys.exit(f"ABORTADO: post já existe: {fname}")
        e["tags"] = series_tags(raw)
        rel, msg = g.generate_post_from_entry(e, batch_file.stem, batch_file)
        if not rel:
            sys.exit(f"ABORTADO: {msg}")

    new_assuntos: list[dict] = []
    for raw in batch["entries"]:
        e = g.normalize_lawfare_entry(dict(raw), batch_file)
        e["tags"] = series_tags(raw)
        rel, msg = g.generate_post_from_entry(e, batch_file.stem, batch_file)
        if not rel:
            sys.exit(f"ABORTADO: {msg}")
        a = g.entry_to_assunto(e, rel)
        a["categoria"] = "dragao-onca"
        a["tipo_escandalo"] = raw.get("category") or "N/A"
        a["tags"] = series_tags(raw)
        if raw.get("ponto_de_inflexao"):
            a["ponto_de_inflexao"] = raw["ponto_de_inflexao"]
        if raw.get("evidence_status"):
            a["evidence_status"] = raw["evidence_status"]
        a["uf"] = raw.get("uf")
        new_assuntos.append(a)
        print(f"  post main {e['id']}: {Path(rel).name}")

    # ----- posts temáticos
    new_thematic: list[dict] = []
    for raw in them["entries"]:
        tid = raw["id"]
        fake = Path(f"lawfare-thematic-T{tid}-{T_SLUG[tid]}.json")
        e = g.normalize_lawfare_entry(dict(raw), fake)
        e["tags"] = ["dragao-onca"] + list(raw.get("patterns") or [])
        rel, msg = g.generate_post_from_entry(e, fake.stem, fake)
        if not rel:
            sys.exit(f"ABORTADO: {msg}")
        # o renderizador fixa 2026-07-24 no nome e 2026-01-01 na data; usar a data real (precedente T-276)
        src = root_out / rel
        dst = src.with_name(f"{raw['date']}-t{tid}-{T_SLUG[tid]}.md")
        if dst.exists():
            sys.exit(f"ABORTADO: post já existe: {dst.name}")
        text = src.read_text(encoding="utf-8")
        text = re.sub(r"^date: .*$", f"date: {raw['date']}T12:00:00.000Z", text, count=1, flags=re.M)
        text = text.replace(f"**Data:** 2026-01-01 |", f"**Data:** {raw['date']} |", 1)
        src.unlink()
        dst.write_text(text, encoding="utf-8")
        rel_dst = str(dst.relative_to(root_out)).replace("/", "\\")
        new_thematic.append({
            "titulo": raw["title"],
            "data_evento": raw["date"],
            "data_iso": f"{raw['date']}T12:00:00.000Z",
            "categoria": "dragao-onca",
            "tags": ["dragao-onca"] + [p.lower() for p in raw.get("patterns") or []],
            "descricao": raw.get("summary", ""),
            "relevancia": "alta",
            "impacto_diplomatico": "N/A",
            "tipo_escandalo": "N/A",
            "fontes": ["N/A"],
            "pessoas_envolvidas": [],
            "instituicoes_envolvidas": [],
            "pais": "Brasil",
            "valor_envolvido": "N/A",
            "prioridade": 1,
            "fonte_arquivo": rel_dst,
            "track": "thematic",
            "id": tid,
            "thematic_id": f"T-{tid}",
            "status": raw.get("status") or "analise_editorial",
            "connections": raw.get("connections") or [],
            "lacuna_investigativa": raw.get("lacuna_investigativa") or "",
            "analise": raw.get("analise") or "",
        })
        print(f"  post temático T-{tid}: {dst.name}")

    # ----- lawfare.json (só main)
    before = len(lawfare["assuntos"])
    lf_new = []
    for a in new_assuntos:
        x = dict(a)
        x.pop("uf", None)
        x.pop("evidence_status", None)
        lf_new.append(x)
    lawfare["assuntos"].extend(lf_new)
    lawfare["assuntos"].sort(key=lambda x: x.get("id") or 0)
    lawfare["total"] = len(lawfare["assuntos"])
    lawfare["data_extração"] = TODAY
    datas = [a["data_evento"] for a in lawfare["assuntos"]
             if a.get("data_evento") and a["data_evento"] != "0001-01-01"]
    lawfare["periodo"] = f"{min(datas)} a {max(datas)}"
    dump_json(lawfare_p, lawfare, crlf=lf_style[0], trailing_nl=lf_style[1])
    print(f"lawfare.json: {before} -> {len(lawfare['assuntos'])}")

    # ----- dragao-onca.json (main + temáticos)
    d_before = len(dragao["assuntos"])
    for a in new_assuntos:
        x = dict(a)
        x["track"] = "main"
        dragao["assuntos"].append(x)
    dragao["assuntos"].extend(new_thematic)
    A = dragao["assuntos"]
    dragao["total"] = len(A)
    dragao["total_main"] = sum(1 for e in A if e.get("track") == "main")
    dragao["total_thematic"] = sum(1 for e in A if e.get("track") == "thematic")
    dragao["data_extracao"] = TODAY
    md = [e["data_evento"] for e in A if e.get("data_evento")]
    dragao["periodo"] = f"{min(md)} a {max(md)}"
    main_ids = [e["id"] for e in A if e.get("track") == "main"]
    th_ids = [e["id"] for e in A if e.get("track") == "thematic"]
    rng = dragao.setdefault("id_ranges", {})
    rng["main"].update({"min": min(main_ids), "max": max(main_ids), "next": max(main_ids) + 1})
    rng["thematic"].update({"min": min(th_ids), "max": max(th_ids), "next": max(th_ids) + 1})
    order_text = NEW_YML.read_text(encoding="utf-8")
    dragao["thematic_order"] = [int(x) for x in re.findall(r"^\s*-\s*(\d+)", order_text, re.M)]
    dragao["nota"] = (dragao.get("nota", "") +
                      f" · {TODAY}: atualização dez/2026 — main 2116-2149 (34) + T-282 Nordeste Atlântico, "
                      "T-283 Amazônia Legal, T-284 Fechamento de arcos.").strip()
    dump_json(dragao_p, dragao, crlf=dg_style[0], trailing_nl=dg_style[1])
    print(f"dragao-onca.json: {d_before} -> {len(A)} (main {dragao['total_main']}, temáticos {dragao['total_thematic']})")
    return 0


# ---------------------------------------------------------------- sync

def cmd_sync(args) -> int:
    base = Path(args.root_out).resolve() if args.root_out else ROOT
    p = base / "_data" / "claude.ai-corpus-ids-sync.json"
    crlf, nl = file_style(p)
    s = load(p)
    tm, tt = s["tracks"]["main"], s["tracks"]["thematic"]
    if tm.get("last_id") != 2115 or tt.get("last_id") != 281:
        sys.exit(f"ABORTADO: sync inesperado (main {tm.get('last_id')}, thematic {tt.get('last_id')})")
    note = f"{TODAY}: Dragão e a Onça — atualização dez/2026 (ex-provisórios 2025-2058 do claude.ai)."
    tm.setdefault("confirmed_batches", []).append({"range": [2116, 2149], "status": "confirmed", "notes": note})
    for k in ("last_id", "last_confirmed", "last_jekyll_published", "last_produced", "last_session_produced"):
        if k in tm or k == "last_id":
            tm[k] = 2149
    tm["next_available"] = 2150
    topics = {
        282: ("T-282 Dragão e a Onça — Capítulo Nordeste Atlântico (CE, RN, PB, MA)", "dragao-onca-nordeste-atlantico"),
        283: ("T-283 Dragão e a Onça — Capítulo Amazônia Legal (State Grid, bioceânica, COFCO, Taboca)", "dragao-onca-amazonia-legal"),
        284: ("T-284 Dragão e a Onça — Fechamento de arcos dez/2026 (PL 2.780 → Lei 15.506 × Serra Verde)", "dragao-onca-fechamento-de-arcos"),
    }
    existing = {e["id"] for e in tt.setdefault("entries", [])}
    for tid, (topic, slug) in topics.items():
        if tid in existing:
            sys.exit(f"ABORTADO: T-{tid} já está no sync")
        tt["entries"].append({
            "id": tid, "status": "confirmed", "topic": topic,
            "artifact": f"{TODAY}-t{tid}-{slug}.md",
            "notes": f"_posts/dragao-onca · main 2116-2149 · ex-T-{tid - 5} provisório (T-276 = Sun Tzu)",
        })
    tt["entries"].sort(key=lambda x: int(x["id"]))
    for k in ("last_id", "last_confirmed"):
        if k in tt or k == "last_id":
            tt[k] = 284
    tt["next_available"] = 285
    ss = s.setdefault("sync_status", {})
    ss["main_track_last_sync"] = ss["thematic_track_last_sync"] = TODAY
    ss["dragao_onca_series_sync"] = TODAY
    s["last_main_id"] = 2149
    s["next_available"] = 2150
    s["updated"] = TODAY
    mt = s.get("_meta", {}).get("tracks", {})
    if "main" in mt:
        mt["main"].update({"id_range": "1–2149 (confirmed)", "last_confirmed": 2149,
                           "last_jekyll_published": 2149,
                           "notes": "lawfare.json confirmado até 2149. Próximo ID livre: 2150."})
    if "thematic" in mt:
        mt["thematic"].update({"id_range": "100–284", "last_confirmed": 284, "last_session_produced": 284,
                               "notes": "T-284 confirmado (T-276 = Sun Tzu). Próximo thematic livre: T-285."})
    s.setdefault("session_log", []).append({
        "date": TODAY,
        "session": "Dragão e a Onça — atualização dez/2026 (claude.ai → repo, renumerado)",
        "produced": ["Main track 2116-2149", "Thematic T-282, T-283, T-284"],
        "summary": {"lawfare_max_id": 2149, "next_main_id": 2150,
                    "thematic_last": 284, "next_thematic": 285},
        "renumeracao": "main 2025-2058 -> 2116-2149; T-277..T-279 -> T-282..T-284 (provisórios já ocupados)",
        "status": "completed",
        "files": [
            "_data/processados/lawfare-batch-dragao-onca-atualizacao-dez2026-2116-2149.json",
            "_data/processados/lawfare-thematic-T282-T284-dragao-onca.json",
            "_data/processados/patch-dragao-onca-dez2026-existentes.json",
            "_data/dragao_onca_thematic_order.yml",
            "odragaoeaonca/index.html",
            "odragaoeaonca/design-system.html",
        ],
    })
    dump_json(p, s, crlf=crlf, trailing_nl=nl)
    print("sync: main 2149/next 2150 · thematic 284/next 285")
    return 0


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("renumerar")
    m = sub.add_parser("merge")
    m.add_argument("--root-out", default=None, help="pasta de ensaio (cópia); omitido = repo")
    sy = sub.add_parser("sync")
    sy.add_argument("--root-out", default=None, help="pasta de ensaio (cópia); omitido = repo")
    args = ap.parse_args()
    return {"renumerar": cmd_renumerar, "merge": cmd_merge, "sync": cmd_sync}[args.cmd](args)


if __name__ == "__main__":
    raise SystemExit(main())
