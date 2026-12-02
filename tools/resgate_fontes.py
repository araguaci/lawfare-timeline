#!/usr/bin/env python3
"""Rescue-queue helper: check sources of G1/G2 entries and propose fixes.

Runs locally so only the compact result needs to be read. For every entry in
the rescue queue (G1/G2 whose documentation is "fraca" or "ausente", see
tools/count_dimensions.py) it:

1. requests each non-compilation source URL and records the HTTP status
   (404/410 = vanished), the page title and the page's own summary
   (og:description / meta description);
2. asks the Wayback Machine whether a snapshot exists (archive.org/wayback/available);
3. for entries without any own source, searches pt.wikipedia.org for the entry
   title and keeps the top hit only when its title matches closely, with the
   article's lead (REST summary) as the description basis.

Nothing in _data/ is written. Output: --out JSON with one record per entry and
a short summary on stdout.

Usage:
  python tools/resgate_fontes.py --out <file.json> [--limit N] [--ids 80,85]
"""
from __future__ import annotations

import argparse
import collections
import difflib
import html
import importlib.util
import json
import re
import sys
import time
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

UA = "Mozilla/5.0 (compatible; lawfare-timeline-source-check/1.0)"
ROOT = Path(__file__).resolve().parent.parent


def load_cd():
    spec = importlib.util.spec_from_file_location("cd", ROOT / "tools" / "count_dimensions.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def get(url: str, timeout: int = 25, limit: int = 400_000):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "pt-BR,pt;q=0.9"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.geturl(), r.read(limit).decode(r.headers.get_content_charset() or "utf-8", "replace")
    except urllib.error.HTTPError as exc:
        return exc.code, url, ""
    except Exception as exc:  # DNS, TLS, timeout: record and move on
        return None, url, type(exc).__name__


META = [r'<meta[^>]+property=["\']og:description["\'][^>]+content=["\']([^"\']+)',
        r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\']og:description',
        r'<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']+)',
        r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+name=["\']description']


def page_info(body: str):
    title = re.search(r"<title[^>]*>(.*?)</title>", body, re.S | re.I)
    desc = None
    for pat in META:
        m = re.search(pat, body, re.I)
        if m:
            desc = m.group(1)
            break
    clean = lambda s: re.sub(r"\s+", " ", html.unescape(s)).strip() if s else None
    return clean(title.group(1)) if title else None, clean(desc)


def wayback(url: str):
    api = "https://archive.org/wayback/available?url=" + urllib.parse.quote(url, safe="")
    status, _, body = get(api, timeout=20)
    if status != 200:
        return None
    try:
        snap = json.loads(body).get("archived_snapshots", {}).get("closest")
    except ValueError:
        return None
    return snap.get("url") if snap and snap.get("available") else None


def norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9 ]+", " ", s).strip()


def wiki_lookup(title: str):
    q = urllib.parse.quote(title)
    api = f"https://pt.wikipedia.org/w/api.php?action=query&list=search&srsearch={q}&srlimit=3&format=json"
    status, _, body = get(api)
    if status != 200:
        return None
    try:
        hits = json.loads(body)["query"]["search"]
    except (ValueError, KeyError):
        return None
    best = None
    for h in hits:
        ratio = difflib.SequenceMatcher(None, norm(title), norm(h["title"])).ratio()
        if best is None or ratio > best[0]:
            best = (ratio, h["title"])
    if not best or best[0] < 0.6:
        return {"candidato": best[1] if best else None, "similaridade": round(best[0], 2) if best else 0, "aceito": False}
    page = best[1]
    st, _, summ = get("https://pt.wikipedia.org/api/rest_v1/page/summary/" + urllib.parse.quote(page.replace(" ", "_")))
    extract = json.loads(summ).get("extract") if st == 200 else None
    return {"titulo": page, "url": "https://pt.wikipedia.org/wiki/" + urllib.parse.quote(page.replace(" ", "_")),
            "similaridade": round(best[0], 2), "aceito": True, "extract": extract}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--limit", type=int)
    ap.add_argument("--ids")
    ap.add_argument("--sleep", type=float, default=1.0)
    a = ap.parse_args()

    cd = load_cd()
    data = json.loads((ROOT / "_data" / "lawfare.json").read_text(encoding="utf-8"))
    entries = next(v for v in data.values() if isinstance(v, list))
    url_years = collections.defaultdict(list)
    for e in entries:
        y = str(e.get("data_evento") or e.get("data_iso") or "")[:4]
        for u in {str(u).strip() for u in e.get("fontes") or [] if str(u).strip().startswith("http")}:
            url_years[u].append(y)
    comp = {u for u, ys in url_years.items() if len(ys) >= cd.SHARED and len(set(ys)) > 1}

    queue = [e for e in entries
             if any(t in ("G1", "G2") for t in e.get("tags", [])) and cd.doc_state(e, comp) != "propria"]
    if a.ids:
        wanted = {int(x) for x in a.ids.split(",")}
        queue = [e for e in queue if e["id"] in wanted]
    if a.limit:
        queue = queue[: a.limit]

    out, stats = [], collections.Counter()
    for i, e in enumerate(queue, 1):
        urls = [str(u).strip() for u in e.get("fontes") or [] if str(u).strip().startswith("http")]
        own = [u for u in urls if u not in comp]
        rec = {"id": e["id"], "titulo": e.get("titulo"), "descricao": e.get("descricao"), "fontes": []}
        for u in own:
            status, final, body = get(u)
            t, dsc = page_info(body) if status == 200 else (None, None)
            wb = wayback(u)
            rec["fontes"].append({"url": u, "status": status, "final": final if final != u else None,
                                  "titulo_pagina": t, "resumo_pagina": dsc, "wayback": wb})
            stats["fonte_ok" if status == 200 else "fonte_quebrada"] += 1
            stats["com_wayback" if wb else "sem_wayback"] += 1
            time.sleep(a.sleep)
        if not own:
            rec["wikipedia"] = wiki_lookup(e.get("titulo") or "")
            stats["wiki_aceito" if rec["wikipedia"] and rec["wikipedia"].get("aceito") else "wiki_sem_match"] += 1
            time.sleep(a.sleep)
        out.append(rec)
        if i % 25 == 0:
            print(f"[{i}/{len(queue)}] {dict(stats)}", flush=True)
            a.out.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    a.out.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"entradas: {len(out)} | {dict(stats)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
