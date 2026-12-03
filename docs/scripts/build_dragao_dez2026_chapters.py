#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gera os artefatos dos capítulos T-282, T-283 e T-284 de "O Dragão e a Onça"
a partir dos dados já integrados ao corpus (lote dez/2026):

  odragaoeaonca/dragao-onca-<slug>.html          dossiê (site da série)
  odragaoeaonca/timeline/timeline-<slug>.html    timeline condensada
  odragaoeaonca/public/dragao-onca-<slug>.webp   herói 1200x675 (og:image)
  dragao-onca-<slug>.html                        dossiê, variante lawfare-timeline (raiz)
  assets/img/dragao-onca-<slug>.webp             herói para os posts Jekyll

Todo texto factual vem de _data/processados (entradas 2116-2149 e T-282..T-284).
O que é síntese aparece marcado como ev-inference, como no resto da série.

Uso:
  python -I -S scripts/build_dragao_dez2026_chapters.py            # gera tudo
  python -I -S scripts/build_dragao_dez2026_chapters.py --no-hero  # sem renderizar imagens
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "odragaoeaonca"
BATCH = ROOT / "_data" / "processados" / "lawfare-batch-dragao-onca-atualizacao-dez2026-2116-2149.json"
THEM = ROOT / "_data" / "processados" / "lawfare-thematic-T282-T284-dragao-onca.json"
# Later single entries of the same chapters (merged with scripts/merge_dragao_main_batch.py)
EXTRA_BATCHES = [ROOT / "_data" / "processados" / "lawfare-batch-dragao-onca-neusoft-2150.json"]
LAWFARE = ROOT / "_data" / "lawfare.json"
LT = "https://lawfare-timeline.vercel.app"
OD = "https://odragaoeaonca.vercel.app"

MESES = "jan fev mar abr mai jun jul ago set out nov dez".split()
UF_NOME = {
    "BR": "Brasil", "CE": "Ceará", "RN": "Rio Grande do Norte", "PB": "Paraíba", "MA": "Maranhão",
    "BA": "Bahia", "PA": "Pará", "AM": "Amazonas", "AP": "Amapá", "AC": "Acre", "MT": "Mato Grosso",
    "GO": "Goiás", "RJ": "Rio de Janeiro", "SP": "São Paulo", "SC": "Santa Catarina",
}
# grade de tiles (mesma do index.html)
UF_GRID = {
    "RR": (2, 0), "AP": (3, 0), "AM": (1, 1), "PA": (2, 1), "MA": (3, 1), "CE": (4, 1), "RN": (5, 1),
    "AC": (0, 2), "RO": (1, 2), "TO": (2, 2), "PI": (3, 2), "PB": (4, 2), "PE": (5, 2),
    "MT": (1, 3), "GO": (2, 3), "BA": (3, 3), "SE": (4, 3), "AL": (5, 3),
    "MS": (1, 4), "DF": (2, 4), "MG": (3, 4), "ES": (4, 4), "SP": (2, 5), "RJ": (3, 5),
    "PR": (2, 6), "SC": (2, 7), "RS": (2, 8),
}

CHAPTERS = [
    {
        "tid": 282, "slug": "nordeste-atlantico", "order": 20, "prio": "Alto", "icon": "🌊",
        "short": "Nordeste Atlântico",
        "h1": "Nordeste Atlântico: renúncia fiscal, território e cadeias fechadas",
        "badge": "● Território e renúncia fiscal · CE · RN · PB · MA · BA",
        "card_desc": "ByteDance no Pecém, SPIC/BNB, CETC, CCCC em São Luís",
        "tl_desc": "ByteDance, SPIC, CETC e o eixo Camaçari",
        "hero_kicker": "RENÚNCIA FISCAL · TERRITÓRIO",
        "hero_title": "NORDESTE<br>ATLÂNTICO",
        "hero_stamp": "CADEIA FECHADA",
        "ufs_on": ["CE", "RN", "PB", "MA"], "ufs_alt": ["BA"],
        "sections": [
            ("ceara", "Ceará — ByteDance no Pecém e CGN", [2133, 2134, 2135, 2136]),
            ("rn", "Rio Grande do Norte — SPIC com crédito do Banco do Nordeste", [2137, 2126]),
            ("paraiba", "Paraíba — CETC quântica e insulina Tonghua Dongbao", [2138, 2139]),
            ("maranhao", "Maranhão — Porto São Luís (CCCC/ICBC)", [2140]),
            ("camacari", "Bahia complementar — BYD Camaçari", [2123, 2124, 2125]),
        ],
        "numbers": [
            ("2134", "> R$ 200 bi", "investimento anunciado pela ByteDance no data center da ZPE do Pecém"),
            ("2124", "R$ 40 mi", "acordo BYD–MPT que encerrou ação de R$ 257 mi por trabalho análogo à escravidão"),
            ("2140", "51% · 70%", "fatia da CCCC no Porto São Luís e parcela financiada pelo ICBC"),
        ],
    },
    {
        "tid": 283, "slug": "amazonia-legal", "order": 21, "prio": "Alto", "icon": "🌳",
        "short": "Amazônia Legal",
        "h1": "Amazônia Legal: o fio, o trilho e o porto",
        "badge": "● Corredores de escoamento · PA · AM · MT · RO · AC · TO",
        "card_desc": "State Grid em Belo Monte, bioceânica, COFCO MT, Taboca",
        "tl_desc": "Belo Monte, bioceânica, COFCO e Taboca",
        "hero_kicker": "CORREDORES · ESCOAMENTO",
        "hero_title": "AMAZÔNIA<br>LEGAL",
        "hero_stamp": "O FIO E O TRILHO",
        "ufs_on": ["PA", "AM", "MT", "AP"], "ufs_alt": ["AC", "RO", "TO"],
        "sections": [
            ("energia", "Energia — State Grid nos linhões de Belo Monte", [2142, 2143]),
            ("bioceanica", "Logística — ferrovia bioceânica rumo a Chancay", [2144, 2145, 2146]),
            ("cofco", "Mato Grosso — COFCO verticaliza a soja", [2147]),
            ("controle", "Controle — Taboca e a Ferrovia Carajás", [2120, 2121, 2148]),
            ("bioeconomia", "Bioeconomia — açaí, GACC e missão federal", [2122, 2149]),
        ],
        "numbers": [
            ("2143", "2.539 km", "linhão Xingu–Rio da State Grid, de Belo Monte (PA) a Paracambi (RJ)"),
            ("2147", "> R$ 2 bi", "COFCO em Rondonópolis (MT), maior complexo de esmagamento de soja do país"),
            ("2144", "5 anos", "memorando Infra S.A.–China State Railway para estudar a bioceânica MT–RO–AC"),
        ],
    },
    {
        "tid": 284, "slug": "fechamento-de-arcos", "order": 22, "prio": "Crítico", "icon": "🔒",
        "short": "Fechamento de arcos",
        "h1": "Fechamento de arcos: a lei que chegou depois da venda",
        "badge": "● Síntese de atualização · dez/2026",
        "card_desc": "Lei 15.506 × Serra Verde, Maricá, CCCC em três capítulos",
        "tl_desc": "PL 2.780 → Lei 15.506 × Serra Verde",
        "hero_kicker": "02/09 → 03/09 → 16/09",
        "hero_title": "A LEI CHEGOU<br>DEPOIS",
        "hero_stamp": "ATIVO JÁ VENDIDO",
        "ufs_on": ["GO", "RJ", "SP", "BA", "SC"], "ufs_alt": [],
        "sections": [
            ("pl2780", "PL 2.780 → Lei 15.506 × Serra Verde", [2118, 2116, 2117, 2119]),
            ("marica", "Rio de Janeiro — royalties de Maricá numa fábrica com a Sinomach", [2129, 2130]),
            ("cccc", "A CCCC em três capítulos — túnel, ponte e ferrovia", [2131, 2132, 2127, 2128]),
            ("sc", "Santa Catarina — polo chinês de imagem médica", [2150, 2141]),
        ],
        "numbers": [
            ("2118", "US$ 750 mi", "capitalização do governo dos EUA na SPV que comprará a Fase 1 da Serra Verde"),
            ("2117", "24 h", "entre a aprovação do PL 2.780 no Senado (02/09) e o fechamento da venda (03/09)"),
            ("2131", "32,4%", "fatia da CCCC na Mota-Engil, vencedora do túnel Santos–Guarujá (R$ 6,8 bi)"),
        ],
    },
]

EV_LABEL = {
    "ev-confirmed": ("tag-confirmed", "ev-confirmed"),
    "ev-contested": ("tag-teal", "ev-contested"),
    "ev-alleged": ("tag-inference", "ev-alleged"),
    "ev-inference": ("tag-inference", "ev-inference"),
}

e = html.escape


def fmt_date(d: str, prec: str = "day") -> str:
    y, m, dd = (d.split("-") + ["01", "01"])[:3]
    mes = MESES[int(m) - 1]
    if prec == "year":
        return y
    if prec == "month":
        return f"{mes}/{y}"
    return f"{dd}/{mes}/{y}"


def id_ranges(ids) -> str:
    """[2116,2117,2118,2129,2130,2141] -> '2116–2118 · 2129–2130 · 2141'."""
    s = sorted(set(ids))
    out, start, prev = [], s[0], s[0]
    for i in s[1:] + [None]:
        if i is not None and i == prev + 1:
            prev = i
            continue
        out.append(f"{start}–{prev}" if prev != start else str(start))
        if i is not None:
            start = prev = i
    return " · ".join(out)


def load_posts() -> dict[int, str]:
    data = json.loads(LAWFARE.read_text(encoding="utf-8"))["assuntos"]
    out = {}
    for a in data:
        fa = (a.get("fonte_arquivo") or "").replace("\\", "/")
        stem = Path(fa).stem
        if stem:
            out[a["id"]] = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", stem)
    return out


POSTS: dict[int, str] = {}


def post_url(i: int) -> str:
    slug = POSTS.get(i)
    return f"{LT}/posts/{slug}/" if slug else f"{LT}/"


def linkify(text: str) -> str:
    """id_NNNN e (NNNN) de ids do lote viram links para a ficha no lawfare-timeline."""
    t = e(text)
    t = re.sub(r"id_(\d{3,4})", lambda m: f'<a href="{post_url(int(m.group(1)))}" target="_blank">id_{m.group(1)}</a>', t)

    def paren(m):
        inner = re.sub(
            r"(?<![\d/])(21[1-4]\d)(?![\d/])",
            lambda n: f'<a href="{post_url(int(n.group(1)))}" target="_blank">{n.group(1)}</a>'
            if 2116 <= int(n.group(1)) <= 2149 else n.group(1),
            m.group(1),
        )
        return f"({inner})"

    return re.sub(r"\(([^()]*)\)", paren, t)


# ------------------------------------------------------------------ navegação

def nav_card(ch: dict, href: str, current: bool = False) -> str:
    cls = "series-card is-current" if current else "series-card"
    return (f'    <a class="{cls}" href="{href}"><div class="series-card-id">{ch["order"]} · T-{ch["tid"]} · {ch["prio"]}</div>'
            f'<div class="series-card-chapter">{ch["icon"]} {e(ch["short"])}</div>'
            f'<div class="series-card-desc">{e(ch["card_desc"])}</div></a>\n')


def tl_nav_card(ch: dict, current: bool = False) -> str:
    cls = "series-card is-current" if current else "series-card"
    return (f'    <a class="{cls}" href="./timeline-{ch["slug"]}.html"><div class="series-card-id">{ch["order"]} · T-{ch["tid"]}</div>'
            f'<div class="series-card-chapter">{ch["icon"]} {e(ch["short"])}</div>'
            f'<div class="series-card-desc">{e(ch["tl_desc"])}</div></a>\n')


def strip_chapter_cards(block: str) -> str:
    """The RJ template may already carry the cards of these chapters (nav insert); drop them before re-adding."""
    slugs = "|".join(re.escape(c["slug"]) for c in CHAPTERS)
    return re.sub(r'[ \t]*<a class="series-card[^"]*" href="[^"]*(?:' + slugs + r')\.html">.*?</a>\n', "", block)


def dossie_nav(current_slug: str) -> str:
    """Navegação da série copiada do capítulo RJ (sem is-current) + os 3 novos."""
    src = (SITE / "dragao-onca-rj.html").read_text(encoding="utf-8")
    m = re.search(r'(  <section class="series-nav" id="serie">.*?</section>)', src, re.S)
    block = strip_chapter_cards(m.group(1).replace("series-card is-current", "series-card"))
    new = "".join(nav_card(c, f"/dragao-onca-{c['slug']}.html", c["slug"] == current_slug) for c in CHAPTERS)
    return block.replace('  </div>\n  <a class="series-hub"', new + '  </div>\n  <a class="series-hub"', 1)


def timeline_nav(current_slug: str) -> str:
    src = (SITE / "timeline" / "timeline-rj.html").read_text(encoding="utf-8")
    m = re.search(r'(<section class="series-nav" id="serie">.*?</section>)', src, re.S)
    block = strip_chapter_cards(m.group(1).replace("series-card is-current", "series-card"))
    new = "".join(tl_nav_card(c, c["slug"] == current_slug) for c in CHAPTERS)
    return block.replace('  </div>\n  <a class="series-hub"', new + '  </div>\n  <a class="series-hub"', 1)


# ------------------------------------------------------------------ dossiê

def dossie(ch: dict, th: dict, B: dict, variant: str) -> str:
    rj = (SITE / "dragao-onca-rj.html").read_text(encoding="utf-8")
    css = re.search(r"<style>(.*?)</style>", rj, re.S).group(1)
    css += """
.hero{margin:0 0 28px}.hero img{width:100%;height:auto;border-radius:10px;border:1px solid var(--border);display:block}
.timeline-content b{color:var(--text)}
.timeline-content .lac{display:block;font-size:13px;color:var(--text2);margin-top:6px;font-style:italic}
.timeline-content .ficha{font-family:var(--mono);font-size:11px;margin-left:6px}
"""
    ids = [i for _, _, sec in ch["sections"] for i in sec]
    ents = [B[i] for i in ids]
    ufs = sorted({x["uf"] for x in ents})
    pats = sorted({p for x in ents for p in x.get("patterns") or []} | set(th.get("patterns") or []))
    dates = sorted(x["date"] for x in ents)
    nsrc = sum(len(x.get("sources") or []) for x in ents)
    img = (f"public/dragao-onca-{ch['slug']}.webp" if variant == "site" else f"assets/img/dragao-onca-{ch['slug']}.webp")
    og_img = (f"{OD}/public/dragao-onca-{ch['slug']}.webp" if variant == "site" else f"{LT}/assets/img/dragao-onca-{ch['slug']}.webp")
    canon = f"{OD}/dragao-onca-{ch['slug']}.html" if variant == "site" else f"{LT}/dragao-onca-{ch['slug']}.html"
    rng = id_ranges(ids)
    desc =re.sub(r"\s*\([^)]*\)", "", th["summary"])[:220].rsplit(" ", 1)[0] + "…"

    head_extra = ""
    if variant == "site":
        head_extra = ('<link rel="icon" href="/favicon.ico" sizes="48x48">\n'
                      '<link rel="icon" href="/public/icons/icon-32.png" type="image/png" sizes="32x32">\n'
                      '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n'
                      '<link rel="manifest" href="/manifest.webmanifest">\n'
                      '<meta name="theme-color" content="#080c10">\n')

    nav_links = "\n".join(
        ['    <a href="#lede">Sumário</a>', '    <a href="#dados">Números</a>']
        + [f'    <a href="#{a}">{e(t.split(" — ")[0])}</a>' for a, t, _ in ch["sections"]]
        + ['    <a href="#analise">Análise</a>', '    <a href="#lacunas">Lacunas</a>', '    <a href="#fontes">Fontes</a>']
    )

    stats = "".join(
        f'<div class="stat-card"><div class="num">{e(n)}</div><div class="label">{e(lbl)} '
        f'(<a href="{post_url(int(i))}" target="_blank">id_{i}</a>)</div></div>'
        for i, n, lbl in ch["numbers"]
    )
    stats += (f'<div class="stat-card"><div class="num">{len(ents)}</div><div class="label">eventos main-track '
              f'· {fmt_date(dates[0], "month")} a {fmt_date(dates[-1], "month")}</div></div>')

    secs = []
    for anchor, title, sec_ids in ch["sections"]:
        items = []
        for i in sec_ids:
            x = B[i]
            cls, lab = EV_LABEL.get(x.get("evidence_status", ""), ("tag-teal", x.get("evidence_status", "")))
            outlets = " · ".join(dict.fromkeys(s.get("outlet", "") for s in x.get("sources") or [] if s.get("outlet")))
            lac = x.get("lacuna_investigativa") or ""
            pat_tags = "".join('<span class="tag tag-teal">' + p + "</span>" for p in x.get("patterns") or [])
            items.append(
                f'  <div class="timeline-item">\n'
                f'    <div class="timeline-date">{fmt_date(x["date"], x.get("date_precision", "day"))}</div>\n'
                f'    <div class="timeline-content"><b>{e(x["title"])}</b> <span class="tag {cls}">{lab}</span>'
                f'{pat_tags}<br>'
                f'{linkify(x["summary"])}'
                + (f'<span class="lac">Lacuna: {linkify(lac)}</span>' if lac else "")
                + f'\n      <span class="src">{e(outlets)} · <a class="ficha" href="{post_url(i)}" target="_blank">ficha id_{i} ↗</a></span>\n'
                f'    </div>\n  </div>'
            )
        secs.append(f'  <h2 id="{anchor}">{e(title)}</h2>\n' + "\n".join(items))

    ponto = th.get("ponto_de_inflexao") or ""
    ponto_html = f'  <div class="callout sovereign"><p><strong>Ponto de inflexão:</strong> {linkify(ponto)}</p></div>\n' if ponto else ""

    fontes, n = [], 0
    for i in ids:
        for s in B[i].get("sources") or []:
            if not s.get("url"):
                continue
            n += 1
            d = f' ({s["date"]})' if s.get("date") else ""
            fontes.append(f'    <li>{n}. {e(s.get("title", "Fonte"))} — <a href="{e(s["url"])}" target="_blank">{e(s.get("outlet", "fonte"))}</a>{d} · id_{i}</li>')

    footer_extra = ""
    stats_js = ""
    if variant == "site":
        footer_extra = ('      <div class="footdev">Desenvolvido por <a href="https://www.artesdosul.com/" target="_blank" rel="noopener">@artesdosul</a></div>\n'
                        '  <div id="ads-counter"></div>\n')
        stats_js = ('<script defer src="https://stats.artesdosul.com/v.js"\n  data-site="Zjt0Xma8E766TTRDfK0L"\n'
                    '  data-key="pk_a9d707d4d64804ab5736f17d85c8674b"></script>\n'
                    '<script defer src="https://stats.artesdosul.com/c.js"\n  data-site="Zjt0Xma8E766TTRDfK0L"\n'
                    '  data-key="pk_a9d707d4d64804ab5736f17d85c8674b"\n  data-target="#ads-counter"></script>\n')

    script = re.search(r"(<script>\nconst links.*?</script>)", rj, re.S).group(1)
    analise_html = linkify(re.sub(r"^ev-inference:\s*", "", th["analise"]))

    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
{head_extra}<title>O Dragão e a Onça — {e(ch['short'])} | lawfare-timeline</title>
<meta name="description" content="{e(desc)} Série O Dragão e a Onça — CC0.">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:title" content="O Dragão e a Onça — {e(ch['short'])}">
<meta property="og:description" content="{e(ch['card_desc'])} — IDs {rng}, T-{ch['tid']}.">
<meta property="og:image" content="{og_img}">
<meta property="og:locale" content="pt_BR">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="O Dragão e a Onça — {e(ch['short'])}">
<meta name="twitter:description" content="{e(ch['card_desc'])}.">
<style>{css}</style>
</head>
<body>

<nav class="navbar">
  <div class="nav-brand">🐉 O Dragão e a Onça</div>
  <div class="nav-links">
{nav_links}
  </div>
</nav>

<div class="wrap">

  <span class="control-badge">{e(ch['badge'])}</span>
  <h1>{e(ch['h1'])}</h1>
  <div class="subtitle">O Dragão e a Onça — série Brasil–China, capítulo {ch['order']} · {e(ch['short'])}</div>

  <div class="meta-row">
    <span>IDs main-track: {rng}</span>
    <span>Temático: T-{ch['tid']}</span>
    <span>UFs: {' · '.join(ufs)}</span>
    <span>Publicado: 03/12/2026</span>
    <span class="tag tag-confirmed">ev-confirmed (fatos)</span>
    <span class="tag tag-inference">ev-inference (síntese)</span>
  </div>

  <figure class="hero"><img src="{img}" width="1200" height="675" alt="Capa do capítulo {e(ch['short'])}: mapa de estados do Brasil com {', '.join(UF_NOME.get(u, u) for u in ch['ufs_on'])} em destaque"></figure>

  <p id="lede" class="lede">{linkify(th['summary'])}</p>

  <h2 id="dados">Números do capítulo</h2>
  <div class="stat-grid">{stats}</div>
  <p class="refs">Padrões ativados no capítulo: {' '.join(f'<span class="tag tag-teal">{p}</span>' for p in pats)} · {nsrc} fontes citadas.</p>

{chr(10).join(secs)}

  <h2 id="analise">Análise</h2>
{ponto_html}  <div class="callout verdict">
    <p><span class="tag tag-inference">ev-inference</span> {analise_html}</p>
  </div>

  <h2 id="lacunas">Lacunas</h2>
  <div class="callout warn">
    <p>{linkify(th.get('lacuna_investigativa') or 'Sem lacuna registrada no temático; ver as lacunas de cada evento acima.')}</p>
  </div>

  <h2 id="fontes">Fontes</h2>
  <ul class="refs">
{chr(10).join(fontes)}
  </ul>

{dossie_nav(ch['slug'])}

<footer>
    lawfare-timeline · CC0 1.0 Universal — domínio público total · @araguaci<br>
    Capítulo {e(ch['short'])} · série O Dragão e a Onça · IDs {rng} / T-{ch['tid']}
{footer_extra}</footer>

</div>

<button id="gotop" onclick="window.scrollTo({{top:0,behavior:'smooth'}})">↑ TOPO</button>

{script}

{stats_js}</body>
</html>
"""


# ------------------------------------------------------------------ timeline

def timeline(ch: dict, th: dict, B: dict) -> str:
    rj = (SITE / "timeline" / "timeline-rj.html").read_text(encoding="utf-8")
    css = re.search(r"<style>(.*?)</style>", rj, re.S).group(1)
    css += ".tag.tr{background:rgba(212,52,44,.12);color:var(--dragon2);border:1px solid rgba(212,52,44,.25)}\n.tldesc a{color:var(--jaguar2)}\n"
    ids = [i for _, _, sec in ch["sections"] for i in sec]
    ents = sorted((B[i] for i in ids), key=lambda x: x["date"])
    pats = sorted({p for x in ents for p in x.get("patterns") or []})
    rows = []
    for x in ents:
        ev = x.get("evidence_status", "")
        tg = "tg" if ev == "ev-confirmed" else "tgo" if ev == "ev-contested" else "tr"
        rows.append(
            f'<div class="tli"><div class="tld">{fmt_date(x["date"], x.get("date_precision", "day"))}</div><div>'
            f'<div class="tltitle">{e(x["title"])} <span class="tag {tg}">{ev}</span></div>'
            f'<div class="tldesc">{e(x["summary"][:260].rsplit(" ", 1)[0])}… '
            f'<a href="{post_url(x["id"])}" target="_blank">id_{x["id"]} ↗</a></div></div></div>'
        )
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>O Dragão e a Onça — {e(ch['short'])} | Lawfare Timeline</title>
<meta name="description" content="{e(ch['card_desc'])} — timeline condensada T-{ch['tid']}. Série O Dragão e a Onça — CC0.">
<link rel="canonical" href="{OD}/timeline/timeline-{ch['slug']}.html">
<meta property="og:title" content="O Dragão e a Onça — {e(ch['short'])}">
<meta property="og:description" content="{e(ch['tl_desc'])}">
<meta property="og:image" content="{OD}/public/dragao-onca-{ch['slug']}.webp">
<meta property="og:type" content="website">
<style>{css}</style>
</head>
<body>
<header>
  <div class="hbadge">T-{ch['tid']} · {e(ch['tl_desc'])}</div>
  <h1>O <span>Dragão</span> e a Onça — <em>{e(ch['short'])}</em></h1>
  <div class="hmeta">
    <span class="hm"><b>Padrões:</b> {' · '.join(pats)}</span>
    <span class="hm"><b>Ordem:</b> {ch['order']}/22</span>
    <span class="hm"><b>IDs:</b> {id_ranges(ids)}</span>
    <span class="hm"><b>T-{ch['tid']}</b></span>
  </div>
  <a class="dossie-link" href="../dragao-onca-{ch['slug']}.html">→ Dossiê completo · dragao-onca-{ch['slug']}.html</a>
</header>
<main>
<section class="sec">
  <div class="sec-title">{ch['icon']} {e(ch['short'])}</div>
  <div class="sec-sub">{e(ch['card_desc'])} — T-{ch['tid']}.</div>
  <div class="panel"><p class="body">{e(th['summary'])}</p></div>
</section>

<section class="sec">
  <div class="sec-title">🕐 Linha do tempo verificada</div>
  <div class="sec-sub">{len(ents)} eventos · ordem cronológica · condensado do dossiê</div>
  <div class="panel">{''.join(rows)}</div>
</section>
</main>
<footer>
{timeline_nav(ch['slug'])}
  <div class="footcc0">⚖ <b>CC0 1.0</b> — Domínio Público · <a href="./index.html">timeline/</a> · série "O Dragão e a Onça"</div>
</footer>
</body>
</html>
"""


# ------------------------------------------------------------------ herói

def hero_html(ch: dict) -> str:
    tiles = []
    for uf, (c, r) in UF_GRID.items():
        cls = "on" if uf in ch["ufs_on"] else "alt" if uf in ch["ufs_alt"] else ""
        tiles.append(f'<div class="t {cls}" style="grid-column:{c + 1};grid-row:{r + 1}">{uf}</div>')
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=IBM+Plex+Mono:wght@500;600&family=Noto+Serif+SC:wght@900&display=swap');
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:675px;overflow:hidden;background:#080c10;font-family:'IBM Plex Mono',monospace;color:#e8ecf0;position:relative}}
.bg{{position:absolute;inset:0;background:radial-gradient(ellipse at 22% 55%,rgba(232,178,61,.16),transparent 55%),radial-gradient(ellipse at 88% 30%,rgba(197,61,79,.28),transparent 55%),linear-gradient(135deg,#080c10 0%,#14100a 55%,#1a0a0c 100%)}}
.grain{{position:absolute;inset:0;background-image:repeating-linear-gradient(0deg,rgba(255,255,255,.018) 0 1px,transparent 1px 3px)}}
.map{{position:absolute;left:70px;top:70px;display:grid;grid-template-columns:repeat(6,62px);grid-template-rows:repeat(9,56px);gap:6px}}
.t{{border:1px solid rgba(255,255,255,.10);border-radius:6px;display:flex;align-items:center;justify-content:center;font-size:13px;color:rgba(255,255,255,.28);background:rgba(255,255,255,.02)}}
.t.on{{background:linear-gradient(135deg,#d4af5a,#a8822f);color:#140d02;font-weight:600;border-color:#e8c982;box-shadow:0 0 22px rgba(232,178,61,.35)}}
.t.alt{{border:1px dashed #d4af5a;color:#e8c982}}
.kick{{position:absolute;left:520px;top:150px;font-size:18px;letter-spacing:3px;color:#e8c982}}
.kick:after{{content:'';display:block;width:120px;height:2px;background:#d4af5a;margin-top:14px}}
h1{{position:absolute;left:515px;top:200px;font-family:'Bebas Neue';font-size:132px;line-height:.9;color:#f2efe8;letter-spacing:1px}}
.id{{position:absolute;left:40px;top:28px;font-size:14px;letter-spacing:2px;color:#a8b3be}}
.id:after{{content:'';display:block;width:130px;height:1px;background:#d4af5a;margin-top:8px}}
.seal{{position:absolute;right:46px;top:36px;font-family:'Noto Serif SC';font-size:40px;color:#e0596b;border:3px solid #c53d4f;border-radius:8px;width:72px;height:72px;display:flex;align-items:center;justify-content:center;transform:rotate(-6deg)}}
.stamp{{position:absolute;right:70px;bottom:118px;font-family:'Bebas Neue';font-size:44px;letter-spacing:2px;color:#e0596b;border:4px solid #c53d4f;padding:2px 18px;transform:rotate(-7deg);opacity:.88}}
.foot{{position:absolute;left:520px;bottom:64px;font-size:15px;color:#a8b3be;letter-spacing:1px}}
</style></head><body><div class="bg"></div><div class="grain"></div>
<div class="id">T-{ch['tid']} · CAP. {ch['order']}</div><div class="seal">龍</div>
<div class="map">{''.join(tiles)}</div>
<div class="kick">{e(ch['hero_kicker'])}</div>
<h1>{ch['hero_title']}</h1>
<div class="foot">O DRAGÃO E A ONÇA · BRASIL × CHINA</div>
<div class="stamp">{e(ch['hero_stamp'])}</div>
</body></html>"""


def render_heroes(work: Path) -> None:
    # rodando com -I -S (um .pth do site-packages quebra o Python deste Windows): incluir o caminho à mão
    import site
    for sp in site.getsitepackages():
        if sp not in sys.path:
            sys.path.append(sp)
    from playwright.sync_api import sync_playwright
    from PIL import Image

    work.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page(viewport={"width": 1200, "height": 675})
        for ch in CHAPTERS:
            src = work / f"hero-{ch['slug']}.html"
            src.write_text(hero_html(ch), encoding="utf-8")
            page.goto(src.as_uri())
            page.wait_for_timeout(1500)
            png = work / f"hero-{ch['slug']}.png"
            page.screenshot(path=str(png))
            im = Image.open(png).convert("RGB")
            for dst in (SITE / "public" / f"dragao-onca-{ch['slug']}.webp",
                        ROOT / "assets" / "img" / f"dragao-onca-{ch['slug']}.webp"):
                dst.parent.mkdir(parents=True, exist_ok=True)
                im.save(dst, "WEBP", quality=84)
            print(f"  herói {ch['slug']}")
        browser.close()


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-hero", action="store_true")
    ap.add_argument("--work", default=str(ROOT / "_data" / "_backup" / "hero-work"))
    args = ap.parse_args()

    POSTS.update(load_posts())
    B = {x["id"]: x for x in json.loads(BATCH.read_text(encoding="utf-8"))["entries"]}
    for extra in EXTRA_BATCHES:
        B.update({x["id"]: x for x in json.loads(extra.read_text(encoding="utf-8"))["entries"]})
    T = {x["id"]: x for x in json.loads(THEM.read_text(encoding="utf-8"))["entries"]}

    def write(p: Path, text: str, crlf: bool) -> None:
        # mesmo final de linha dos modelos: submódulo em CRLF, raiz em LF
        p.write_bytes((text.replace("\n", "\r\n") if crlf else text).encode("utf-8"))

    for ch in CHAPTERS:
        th = T[ch["tid"]]
        write(SITE / f"dragao-onca-{ch['slug']}.html", dossie(ch, th, B, "site"), True)
        write(ROOT / f"dragao-onca-{ch['slug']}.html", dossie(ch, th, B, "root"), False)
        write(SITE / "timeline" / f"timeline-{ch['slug']}.html", timeline(ch, th, B), True)
        print(f"  dossiê + timeline {ch['slug']}")
    if not args.no_hero:
        render_heroes(Path(args.work))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
