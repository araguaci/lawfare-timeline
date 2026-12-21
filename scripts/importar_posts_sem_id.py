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
  descartada       pending post for which no such source was found (DESCARTES)

A rerun on the same day merges into that day's registry, so decisions about
posts imported by an earlier run are kept.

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
    "_posts/crise-diplomatica/2026-05-01-flavio-bolsonaro-visita-trump-na-casa-branca-e-pede-designacao-de-pcc-e-cv.md": (
        1573,
        "mesma reunião na Casa Branca (27/05/2026) já registrada em 1572 (visita) e 1573 (pedido de designação); "
        "o post a datava em 01/05",
    ),
}

# Front matter date contradicted by the post's own text, checked by hand on 2026-12-21.
DATAS_CORRIGIDAS = {
    "_posts/crise-diplomatica/2026-06-05-fto-entra-em-vigor-publicacao-no-federal-register-criminaliza-suporte-material-a-pcc-e-cv.md": (
        "2026-06-05",
        "vigência da FTO com a publicação no Federal Register; o front matter repetia a data da designação (28/05)",
    ),
    "_posts/decano/2019-01-01-habeas-corpus-para-garotinho-e-rosinha.md": (
        "2019-10-31", "decisão de Gilmar Mendes que soltou os ex-governadores (ConJur, 31/10/2019)",
    ),
    "_posts/decano/2019-01-01-habeas-corpus-para-miguel-iskin-e-gustavo-estellita.md": (
        "2019-09-12", "HC 160178 noticiado em 12/09/2019 (O Imparcial); o post usava 01/01 como data do ano",
    ),
    "_posts/decano/2023-01-01-habeas-corpus-para-roger-abdelmassih.md": (
        "2009-12-23", "liminar no HC 102098, concedida por Gilmar Mendes como presidente do STF (notícia do STF)",
    ),
    "_posts/governo/2023-01-01-timeline-166-palacios-presidenciais-r-268-milhoes-em-reformas-e.md": (
        "2023-12-25", "publicação do levantamento (Seu Dinheiro, 25/12/2023)",
    ),
    "_posts/governo/2023-01-01-timeline-167-cartao-corporativo-da-presidencia-99-dos-r-555-mil.md": (
        "2025-07-16", "sessão do TCU que analisou os gastos (Gazeta do Povo, 17/07/2025)",
    ),
    "_posts/governo/2023-01-10-timeline-168-hotel-de-luxo-em-brasilia-r-216-mil-para-lula-e-ja.md": (
        "2023-01-18", "extrato do pagamento no Diário Oficial de 18/01/2023",
    ),
    "_posts/governo/2025-06-01-timeline-172-desfile-janja-em-paris-r-344-mil-pela-apex-para-ev.md": (
        "2025-06-04", "dia do desfile no Café de l'Homme (Gazeta do Povo)",
    ),
    "_posts/lawfare/2026-03-24-alcolumbre-se-recusa-a-prorrogar-cpi-do-crime-organizado-e-encerra-investigacao-antes-da-votacao-do-relatorio-final.md": (
        "2026-04-07", "Alcolumbre comunicou ao relator que não prorrogaria a CPI (Agência Brasil, 08/04/2026)",
    ),
    "_posts/lawfare/2026-03-24-governo-lula-troca-membros-da-cpi-do-crime-organizado-no-dia-da-votacao-do-relatorio-para-garantir-sua-rejeicao.md": (
        "2026-04-14", "votação do relatório na CPI (Agência Senado, 14/04/2026)",
    ),
    "_posts/stf/2026-03-24-cpi-do-crime-organizado-pede-indiciamento-de-tofoli-alexandre-de-moraes-gilmar-mendes-e-paulo-gonet-por-crimes-de-responsabilidade.md": (
        "2026-04-14", "apresentação do relatório (Agência Senado, 14/04/2026)",
    ),
    "_posts/stf/2026-03-24-dias-tofoli-ameaca-senadores-de-inelegibilidade-em-sessao-oficial-do-stf-por-terem-pedido-seu-indiciamento.md": (
        "2026-04-14", "sessão da 2ª Turma no dia da apresentação do relatório (Jornal de Brasília)",
    ),
    "_posts/stf/2026-03-24-gilmar-mendes-ameaca-senador-de-cassacao-em-discurso-oficial-na-2-turma-do-stf-e-acusa-relator-da-cpi-de-ter-colegas-milicianos.md": (
        "2026-04-14", "sessão da 2ª Turma no dia da apresentação do relatório (CartaCapital)",
    ),
}

# Pending-source posts with no verifiable source found, checked by hand on 2026-12-21.
DESCARTES = {
    "_posts/decano/2024-06-17-habeas-corpus-substitutivo-para-reconhecer-redutor-em-caso-de-droga.md":
        "nenhuma decisão de 17/06/2024 identificável: o post não cita processo nem partes e a única fonte é um post de Instagram",
    "_posts/governo/2023-01-01-timeline-173-viagens-internacionais-do-governo-lula-2023-r-29-m.md":
        "R$ 29 milhões em hospedagem só aparece de segunda mão (Revista Oeste citando O Globo, sem endereço); "
        "outras apurações dão valores incompatíveis (R$ 7,3 mi, R$ 47 mi no mandato)",
    "_posts/governo/2024-01-01-timeline-177-viagens-federais-sob-sigilo-r-405-milhoes-em-2024.md":
        "R$ 405 milhões em 2024 não encontrado; a cifra publicada é de R$ 418 milhões em 2025 (Revista Oeste), outro ano",
    "_posts/governo/2025-01-01-timeline-178-custeio-administrativo-federal-r-324-bilhoes-no-1o.md":
        "R$ 32,4 bilhões no 1º semestre de 2025 não consta dos boletins de custeio administrativo do Ministério do "
        "Planejamento nem da imprensa consultada",
}

# Analytical syntheses filed as events, checked by hand on 2026-12-21.
ESTUDOS = {
    "_posts/operacoes/2026-05-07-timeline-169-dimensao-sistemica-banco-master-como-vetor-de-captura.md":
        "síntese analítica do caso Master, não é evento",
    "_posts/operacoes/2026-05-07-timeline-170-padrao-0x0-ativado-beneficiarios-finais-do-esquema-master.md":
        "síntese analítica do caso Master, não é evento",
}

# Front matter fields that override the defaults process_post derives from the body.
CAMPOS_DO_POST = ("relevancia", "impacto_diplomatico", "tipo_escandalo", "valor_envolvido", "pais", "prioridade")

# Field labels of the post templates that the body parser takes for people.
ROTULOS = {"id", "categoria", "relevancia", "impacto diplomatico", "tipo de escandalo", "pais", "ref id",
           "id timeline", "tipo de registro", "status", "verificado", "valor envolvido", "prioridade"}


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


def limpar_entrada(entrada: dict, front: dict, corpo: str, caminho: str) -> None:
    """Fix what process_post gets wrong on these templates: front matter fields,
    template labels taken for people, acronyms matched inside words, dates."""
    if str(front.get("title") or "").strip():
        entrada["titulo"] = str(front["title"]).strip()  # the body parser strips leading quotes
    for campo in CAMPOS_DO_POST:
        if front.get(campo) not in (None, ""):
            entrada[campo] = front[campo]
    entrada["pessoas_envolvidas"] = [
        p for p in entrada.get("pessoas_envolvidas") or []
        if norm(p) not in ROTULOS and not str(p).rstrip().endswith(":") and not re.match(r"\d", str(p))
        and not CODIGO_ANTIGO.match(str(p)) and p not in (entrada.get("instituicoes_envolvidas") or [])
    ]
    entrada["instituicoes_envolvidas"] = [
        i for i in entrada.get("instituicoes_envolvidas") or []
        if re.search(rf"(?<!\w){re.escape(str(i))}(?!\w)", corpo, re.I)
    ]
    if caminho in DATAS_CORRIGIDAS:
        dia, _ = DATAS_CORRIGIDAS[caminho]
        entrada["data_evento"] = dia
        entrada["data_iso"] = f"{dia}T00:00:00.000Z"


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

        front, corpo = parse_front_matter(f.read_text(encoding="utf-8"))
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
        elif caminho in ESTUDOS:
            decisoes.append({**base, "decisao": "estudo", "motivo": ESTUDOS[caminho]})
        elif caminho in DESCARTES:
            decisoes.append({**base, "decisao": "descartada", "motivo": DESCARTES[caminho]})
        elif caminho in DUPLICATAS:
            alvo, motivo = DUPLICATAS[caminho]
            decisoes.append({**base, "decisao": "duplicata", "id": alvo, "motivo": motivo})
        else:
            entrada = process_post(f, ROOT, POSTS)
            entrada["fonte_arquivo"] = caminho
            limpar_entrada(entrada, front, front.get("title", "") + "\n" + corpo, caminho)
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
    faltando = [c for c in (*DUPLICATAS, *DATAS_CORRIGIDAS, *DESCARTES, *ESTUDOS) if not (ROOT / c).is_file()]
    if faltando:
        sys.exit(f"DUPLICATAS, DATAS_CORRIGIDAS, DESCARTES ou ESTUDOS apontam para posts inexistentes: {faltando}")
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
        obs = (f"{HOJE} importada do post publicado, que não tinha entrada no corpus "
               "(reconciliação lawfare.site, Fase 2). Padrão, dimensão e gravidade ainda não classificados.")
        if d["post"] in DATAS_CORRIGIDAS:
            obs += f" Data corrigida para {DATAS_CORRIGIDAS[d['post']][0]}: {DATAS_CORRIGIDAS[d['post']][1]}."
        e["meta"] = {"observacao": obs}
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

    destino = REGISTRO_DIR / f"importacao-posts-sem-id-{HOJE}.json"
    if destino.is_file():
        anterior = json.loads(destino.read_text(encoding="utf-8"))
        novas = {d["post"] for d in decisoes}
        decisoes = [d for d in anterior["decisoes"] if d["post"] not in novas] + decisoes
        trocados = anterior["_meta"].get("timeline_id_atualizado", []) + trocados
        contagem = {}
        for d in decisoes:
            contagem[d["decisao"]] = contagem.get(d["decisao"], 0) + 1

    registro = {
        "_meta": {
            "data": HOJE,
            "escopo": "Posts publicados em _posts/ sem entrada em _data/lawfare.json, achados pela reconciliação "
            "do lawfare.site (data/reconciliacao/ daquele repositório).",
            "criterio": "Importa como entrada nova só o evento com fonte com endereço; estudos viram páginas; "
            "duplicatas e posts já representados no corpus não entram; posts sem fonte com link ficam pendentes "
            "até a fonte ser achada (seção Fontes verificadas no post) ou o post ser descartado.",
            "contagem": contagem,
            "timeline_id_atualizado": trocados,
        },
        "decisoes": [
            {k: v for k, v in d.items() if k != "entrada"} for d in decisoes
        ],
    }
    destino.write_text(json.dumps(registro, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"gravado: {rel(LAWFARE)} e {rel(destino)}; timeline_id atualizado em {len(trocados)} posts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
