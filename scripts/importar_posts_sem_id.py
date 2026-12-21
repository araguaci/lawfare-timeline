#!/usr/bin/env python3
"""Import into _data/lawfare.json the published posts that never got a corpus entry.

Found by the lawfare.site reconciliation (Phase 2 of the consolidation plan,
2026-12-20): posts under _posts/ whose path no entry in lawfare.json cites as
fonte_arquivo. Most came from batches in _data/processados/ that were turned
into posts but never merged (gilmar-mendes-hc.json, lawfare-1481-1483.json...).

Each candidate gets one decision, written to
_data/classificacao-padroes/importacao-posts-sem-id-<data>.json:

  importada        new id (max + 1, in date order), entry built by
                   extrair_posts_para_json.process_post
  estudo           thematic study (id_corpus T-NNN) or analysis post at the
                   root of _posts/: becomes a page, not an entry
  ja-no-corpus     id_corpus or duplicata_de points to an existing entry
  duplicata        same event as an existing entry (DUPLICATAS below)
  pendente-fonte   no linked source in the post, or only Wikipedia, video or
                   social posts: stays out until a report, official act or court
                   record is found (same bar as the indecoro audit of 2026-12-16)

Imported posts that carry a timeline_id from an old batch numbering (it
collides with unrelated corpus ids) get the new id, since post-card.html shows
it as "ID n".

Usage:
    python scripts/importar_posts_sem_id.py --dry-run
    python scripts/importar_posts_sem_id.py
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from extrair_posts_para_json import process_post  # noqa: E402
from lawfare_post_parser import parse_front_matter  # noqa: E402

LAWFARE = ROOT / "_data" / "lawfare.json"
POSTS = ROOT / "_posts"
REGISTRO_DIR = ROOT / "_data" / "classificacao-padroes"
HOJE = date.today().isoformat()
DATA_MINIMA = "1979-01-01"
PASTAS_DE_PAGINA = {"estudos", "dragao-onca", "dossie"}

# Same event as an existing entry, checked by hand on 2026-12-21.
DUPLICATAS = {
    "_posts/crise-diplomatica/2026-03-07-trump-lanca-escudo-das-americas-com-retorica-antidrogas-e-contencao-da-presenca-chinesa.md": (
        2063,
        "mesma cúpula de 07/03/2026 em Doral; a 2063 é a entrada completa",
    ),
    "_posts/escandalos/2026-01-03-brasil-atinge-pior-posicao-historica-no-indice-de-percepcao-da-corrupcao.md": (
        1098,
        "o 107º lugar é o IPC 2024, divulgado em 11/02/2025 (entrada 1098); o post de 03/01/2026 o atribui a 2025, "
        "antes da divulgação do IPC 2025",
    ),
}


def norm(texto) -> str:
    t = unicodedata.normalize("NFKD", str(texto or "")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def rel(p: Path) -> str:
    return str(p.relative_to(ROOT)).replace("\\", "/")


def fontes_com_link(fontes) -> list[str]:
    return [u for u in fontes or [] if re.match(r"https?://", str(u))]


# Encyclopedia, video and social posts: context, but not enough alone to carry
# a specific claim about a case.
FONTE_FRACA = re.compile(
    r"https?://([a-z0-9-]+\.)*(wikipedia\.org|youtube\.com|youtu\.be|instagram\.com|x\.com|twitter\.com|"
    r"facebook\.com|tiktok\.com|t\.me)/",
    re.I,
)

# Pattern, dimension and gravity codes in posts came from an old glossary with
# other meanings (registro glossario-antigo-2026-11-30): imported entries start
# unclassified instead of carrying them.
CODIGO_ANTIGO = re.compile(r"^[pdg]\d{1,2}([a-z]|-[a-z])?$", re.I)


def classificar(entradas: list[dict]) -> list[dict]:
    usados = {e["fonte_arquivo"].replace("\\", "/") for e in entradas if e.get("fonte_arquivo")}
    ids = {e["id"] for e in entradas}
    titulos = {norm(e["titulo"]): e["id"] for e in entradas}

    decisoes = []
    for f in sorted(POSTS.rglob("*.md")):
        caminho = rel(f)
        if caminho in usados or f.name[:10] < DATA_MINIMA:
            continue
        partes = caminho.split("/")
        pasta = partes[1] if len(partes) > 2 else ""
        if pasta in PASTAS_DE_PAGINA:
            continue  # pages by construction; the reconciliation maps them

        front, _ = parse_front_matter(f.read_text(encoding="utf-8"))
        titulo = str(front.get("title") or "").strip()
        id_corpus = str(front.get("id_corpus") or "").strip()
        base = {"post": caminho, "titulo": titulo}

        if id_corpus.startswith("T-") or front.get("thematic_track"):
            decisoes.append({**base, "decisao": "estudo", "motivo": f"estudo temático {id_corpus or ''}".strip()})
        elif not pasta:
            decisoes.append({**base, "decisao": "estudo", "motivo": "texto de análise na raiz de _posts/, não é evento"})
        elif "dossie-itens-mais-graves" in f.name:
            decisoes.append({**base, "decisao": "estudo", "motivo": "dossiê por ministro (compilação de entradas), não é evento"})
        elif id_corpus.isdigit() and int(id_corpus) in ids:
            decisoes.append({**base, "decisao": "ja-no-corpus", "id": int(id_corpus), "motivo": "id_corpus do post"})
        elif front.get("duplicata_de"):
            decisoes.append({**base, "decisao": "ja-no-corpus", "id": int(front["duplicata_de"]), "motivo": "duplicata_de do post"})
        elif norm(titulo) in titulos:
            decisoes.append({**base, "decisao": "ja-no-corpus", "id": titulos[norm(titulo)], "motivo": "mesmo título"})
        elif caminho in DUPLICATAS:
            alvo, motivo = DUPLICATAS[caminho]
            decisoes.append({**base, "decisao": "duplicata", "id": alvo, "motivo": motivo})
        else:
            entrada = process_post(f, ROOT, POSTS)
            entrada["fonte_arquivo"] = caminho
            links = fontes_com_link(entrada.get("fontes"))
            entrada["tags"] = [t for t in entrada.get("tags", []) if not CODIGO_ANTIGO.match(str(t))]
            if links and all(FONTE_FRACA.match(u) for u in links):
                decisoes.append({
                    **base,
                    "decisao": "pendente-fonte",
                    "motivo": "só Wikipedia, vídeo ou rede social como fonte; falta reportagem, ato oficial ou autos",
                    "fontes": links,
                })
            elif not links:
                origem = front.get("source_data")
                motivo = "sem fonte com endereço no post"
                if origem:
                    motivo += f"; o lote de origem ({origem}) só traz citações sem link"
                decisoes.append({**base, "decisao": "pendente-fonte", "motivo": motivo})
            else:
                entrada["fontes"] = links
                decisoes.append({**base, "decisao": "importada", "entrada": entrada})
    return decisoes


def atualizar_timeline_id(caminho: str, novo_id: int) -> bool:
    p = ROOT / caminho
    texto = p.read_text(encoding="utf-8")
    novo, n = re.subn(r"^(timeline_id:\s*).*$", rf"\g<1>{novo_id}", texto, count=1, flags=re.M)
    if n:
        p.write_text(novo, encoding="utf-8")
    return bool(n)


def main() -> int:
    faltando = [c for c in DUPLICATAS if not (ROOT / c).is_file()]
    if faltando:
        sys.exit(f"DUPLICATAS aponta para posts inexistentes: {faltando}")
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    dados = json.loads(LAWFARE.read_text(encoding="utf-8"))
    entradas = dados["assuntos"]
    decisoes = classificar(entradas)

    proximo = max(e["id"] for e in entradas) + 1
    importadas = sorted(
        (d for d in decisoes if d["decisao"] == "importada"),
        key=lambda d: (d["entrada"]["data_evento"], d["post"]),
    )
    for d in importadas:
        e = d["entrada"]
        e["id"] = proximo
        e["meta"] = {
            "observacao": f"{HOJE} importada do post publicado, que não tinha entrada no corpus "
            "(reconciliação lawfare.site, Fase 2). Padrão, dimensão e gravidade ainda não classificados."
        }
        d["id"] = proximo
        proximo += 1

    contagem: dict[str, int] = {}
    for d in decisoes:
        contagem[d["decisao"]] = contagem.get(d["decisao"], 0) + 1
    print(json.dumps(contagem, ensure_ascii=False))
    for d in decisoes:
        if d["decisao"] != "importada":
            print(f"  {d['decisao']:<15} {d.get('id', ''):>5} {d['post']}")
    if importadas:
        print(f"  importadas: #{importadas[0]['id']} a #{importadas[-1]['id']}")

    if args.dry_run:
        return 0

    entradas.extend(d["entrada"] for d in importadas)
    datas = sorted(e["data_evento"][:10] for e in entradas)
    dados["total"] = len(entradas)
    dados["data_extração"] = HOJE
    dados["periodo"] = f"{datas[0]} a {datas[-1]}"
    dados["nota"] = (
        f"{HOJE}: {len(importadas)} entradas importadas de posts publicados sem entrada no corpus "
        f"(#{importadas[0]['id']} a #{importadas[-1]['id']}); registro em "
        f"_data/classificacao-padroes/importacao-posts-sem-id-{HOJE}.json"
    ) if importadas else dados.get("nota")
    LAWFARE.write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    trocados = [d["post"] for d in importadas if atualizar_timeline_id(d["post"], d["id"])]

    registro = {
        "_meta": {
            "data": HOJE,
            "escopo": "Posts publicados em _posts/ sem entrada em _data/lawfare.json, achados pela reconciliação "
            "do lawfare.site (data/reconciliacao/ daquele repositório).",
            "criterio": "Importa como entrada nova só o evento com fonte com endereço; estudos viram páginas; "
            "duplicatas e posts já representados no corpus não entram; posts sem fonte com link ficam pendentes.",
            "contagem": contagem,
            "timeline_id_atualizado": trocados,
        },
        "decisoes": [
            {k: v for k, v in d.items() if k != "entrada"} for d in decisoes
        ],
    }
    destino = REGISTRO_DIR / f"importacao-posts-sem-id-{HOJE}.json"
    destino.write_text(json.dumps(registro, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"gravado: {rel(LAWFARE)} e {rel(destino)}; timeline_id atualizado em {len(trocados)} posts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
