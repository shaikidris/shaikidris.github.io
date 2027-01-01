#!/usr/bin/env python3
"""Build the research hub at index.html from data/works.json.

    python3 scripts/build_home.py           # write index.html
    python3 scripts/build_home.py --check   # compare works.json with live Zenodo/Palomar

The page is static HTML: the research table is in the markup itself, so search
engines index it without running JavaScript. The only script on the page
filters rows by area and toggles the theme; without it, every row is shown.
"""

from __future__ import annotations

import html
import json
import re
import sys
import urllib.parse
import subprocess
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
DATA = SITE / "data" / "works.json"
OUT = SITE / "index.html"
BASE = "https://shaikidris.github.io/"
REV = "20261116-seo1"


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def doi_url(doi: str) -> str:
    return "https://doi.org/" + doi


def preprint_url(p: dict) -> str:
    return doi_url(p["doi"]) if p.get("doi") else p["url"]


def palomar_records(w: dict) -> list[dict]:
    return ([w["palomar"]] if w.get("palomar") else []) + w.get("palomar_entries", [])


def preprint_count(works: list[dict]) -> int:
    return len({preprint_url(w["preprint"]) for w in works if w.get("preprint")})


def hexagon_record(w: dict) -> dict | None:
    if w.get("hexagon"):
        return w["hexagon"]
    if w.get("preprint", {}).get("platform") == "Hexagon":
        return w["preprint"]
    return next((a for a in w.get("also", []) if a["label"] == "Hexagon"), None)


def palomar_url(p: dict) -> str:
    return f"https://palomar-registry.org/entry?id={p['id']}&version={p['version']}"


def repo_url(name: str, owner: str) -> str:
    return f"https://github.com/{owner}/{name}"


# --------------------------------------------------------------------------- rows

def row(w: dict, owner: str) -> str:
    pre = w.get("preprint")
    hx = hexagon_record(w)
    pals = palomar_records(w)
    title = esc(w["title"])
    title_html = (f'<a href="{esc(w["primary"]["url"] if w.get("primary") else hx["url"] if hx else preprint_url(pre))}" rel="noopener" '
                  f'data-goatcounter-click="hub-title-{w["id"]}">{title}</a>') if pre else title
    msc = "".join(f'<span class="chip">{esc(m)}</span>' for m in w.get("msc", []))

    if pre:
        extra = "".join(
            f' · <a href="{esc(a["url"])}" rel="noopener">{esc(a["label"])}</a>'
            for a in w.get("also", []) if a["label"] != "Hexagon")
        license_label = ' · CC BY 4.0' if pre.get('license', 'CC BY 4.0') else ''
        preprint = (f'<span class="ver">v{esc(pre["version"])}</span>'
                    f'<span class="date">{esc(pre["date"])}</span>'
                    f'<a class="doi" href="{esc(preprint_url(pre))}" rel="noopener" '
                    f'data-goatcounter-click="hub-doi-{w["id"]}">{esc(pre.get("doi", pre.get("label", "Read preprint")))}</a>'
                    f'<span class="sub">{esc(pre.get("platform", "Zenodo"))}{license_label}{extra}</span>')
        if hx and pre.get("platform") != "Hexagon":
            hx_version = f' · v{esc(hx["version"])}' if hx.get("version") else ''
            hx_date = f'<span class="date">{esc(hx["date"])}</span>' if hx.get("date") else ''
            preprint = (f'<a class="btn btn-sm" href="{esc(hx["url"])}" '
                        f'data-goatcounter-click="hub-hexagon-{w["id"]}">Read on Hexagon{hx_version}</a>'
                        + hx_date + '<details><summary>Alternate archives</summary>' + preprint + '</details>')
        if w.get("primary"):
            primary = w["primary"]
            preprint = (f'<a class="btn btn-sm" href="{esc(primary["url"])}" '
                        f'data-goatcounter-click="hub-primary-{w["id"]}">Read on {esc(primary["platform"])}</a>'
                        + '<details><summary>Versioned archive</summary>' + preprint + '</details>')
    else:
        preprint = '<span class="none">Not yet released</span>'

    repos = " · ".join(f'<a href="{repo_url(r, owner)}" rel="noopener">{esc(r)}</a>'
                       for r in w.get("repos", []))
    if w.get("lean_snapshot"):
        repos = (f'<a href="{esc(w["lean_snapshot"])}" rel="noopener">Lean source · '
                 f'{esc(w["lean_snapshot"].split("/")[-1][:10])}</a>')
    sw = w.get("software")
    sw_html = (f'<span class="sub">Lean archive <a href="{doi_url(sw["doi"])}" rel="noopener">'
               f'{esc(sw["doi"].split("zenodo.")[-1])}</a></span>') if sw else ""
    formal_parts = []
    for pal in pals:
        decl = pal["declarations"]
        formal_parts.append((f'<span class="sub">{esc(pal.get("title", ""))}</span>' if pal.get("title") else '') +
              (f'<a class="palomar" href="{palomar_url(pal)}" rel="noopener" '
              f'data-goatcounter-click="hub-palomar-{w["id"]}">'
              f'<span class="pid">View on Palomar · {esc(pal["id"].replace("PALOMAR-", ""))}</span>'
              f'<span class="pv">v{pal["version"]}</span></a>'
              f'<span class="trust">{esc(pal["trust"])} trust · {decl} declaration{"s" if decl != 1 else ""}</span>') +
              (f'<a class="sub" href="{esc(pal["source_url"])}" rel="noopener">Registered source snapshot</a>'
               if pal.get("source_url") and pal["source_url"] != w.get("lean_snapshot") else ''))
    formal = ''.join(formal_parts) if pals else f'<span class="sub">{esc(w.get("formal_note", "No registered formalization linked."))}</span>'
    if pals and w.get("lean_snapshot") and w.get("formal_note"):
        formal = f'<span class="sub">{esc(w["formal_note"])}</span>' + formal
    if len(pals) > 1:
        formal = f'<details><summary>{len(pals)} Palomar records · {sum(p["declarations"] for p in pals)} theorem listings</summary>{formal}</details>'
    formal += f'<span class="sub repos">{repos}</span>{sw_html}'
    if w.get("prove2me"):
        formal += f'<a class="sub" href="{esc(w["prove2me"])}" rel="noopener">Prove2Me mission</a>'

    ex = w.get("explainer")
    if ex:
        stale = pre and ex.get("covers") and ex["covers"] != pre["version"]
        note = (f'<span class="sub">written for v{esc(ex["covers"])}</span>' if stale else "")
        lean = (f'<a class="sub" href="{esc(w["lean_map"])}">Theorem → Lean map</a>'
                if w.get("lean_map") else "")
        explore = (f'<a class="btn btn-sm" href="{esc(ex["url"])}" '
                   f'data-goatcounter-click="hub-explainer-{w["id"]}">{esc(ex["label"])}</a>'
                   f'{note}{lean}')
    else:
        explore = '<span class="none">—</span>'

    return f"""
      <tr data-area="{esc(w['area'])}">
        <td data-label="Result" class="c-result">
          <span class="wtitle">{title_html}</span>
          <span class="summary">{esc(w['summary'])}</span>
          <span class="chips">{msc}</span>
        </td>
        <td data-label="Preprint" class="c-pre">{preprint}</td>
        <td data-label="Formal verification" class="c-formal">{formal}</td>
        <td data-label="Explore" class="c-explore">{explore}</td>
      </tr>"""


def table(d: dict) -> str:
    owner = d["author"]["github"]
    groups = []
    for a in d["areas"]:
        ws = [w for w in d["works"] if w["area"] == a["id"]]
        if not ws:
            continue
        body = "".join(row(w, owner) for w in ws)
        groups.append(f"""
    <tbody data-area="{esc(a['id'])}">
      <tr class="group"><th colspan="4" scope="rowgroup">
        <span class="gname">{esc(a['name'])}</span>
        <span class="gblurb">{esc(a['blurb'])}</span>
      </th></tr>{body}
    </tbody>""")
    return f"""
  <div class="worktable-wrap">
  <table class="worktable">
    <caption class="sr-only">Preprints, Lean formalizations, Palomar registry entries and explainers</caption>
    <thead><tr>
      <th scope="col">Result</th><th scope="col">Preprint</th>
      <th scope="col">Formal verification</th><th scope="col">Explore</th>
    </tr></thead>{''.join(groups)}
  </table>
  </div>"""


def explainer_cards(d: dict) -> str:
    cards = []
    for w in d["works"]:
        ex = w.get("explainer")
        if not ex:
            continue
        edition = ex.get("edition") or f"Manuscript v{ex['covers']}"
        cards.append(f"""
      <a class="tile excard" href="{esc(ex['url'])}" data-goatcounter-click="hub-card-{w['id']}">
        <span class="eyebrow-sm">{esc(next(a['name'] for a in d['areas'] if a['id'] == w['area']))}</span>
        <b>{esc(ex.get('headline', w['title']))}</b>
        <span>{esc(ex['features'][0].upper() + ex['features'][1:])}.</span>
        <span class="covers">{esc(edition)}</span>
      </a>""")
    return "".join(cards)


def explainer_page(work: dict, author: str, body: str, *, math: bool = False) -> str:
    ex = work["explainer"]
    canonical = BASE.rstrip("/") + ex["url"]
    preprint = work["preprint"]
    hexagon = hexagon_record(work)
    paper = (hexagon or {}).get("url") or preprint_url(preprint)
    platform = "Hexagon" if hexagon else preprint.get("platform", "Zenodo")
    records = palomar_records(work)
    links = [(paper, f"Preprint on {platform}")]
    if preprint_url(preprint) != paper:
        links.append((preprint_url(preprint), f"Preprint on {preprint.get('platform', 'Zenodo')}"))
    if ex.get("lean_source"):
        links.append((ex["lean_source"], "Pinned Lean 4 source"))
    if len(records) == 1:
        links.append((palomar_url(records[0]), f"Palomar v{records[0]['version']}"))
    elif records:
        links.append(("#palomar-records", "Palomar records"))
    actions = "\n".join(
        f'      <a class="btn{" btn-primary" if i == 0 else ""}" href="{esc(url)}">{esc(label)}</a>'
        for i, (url, label) in enumerate(links)
    )
    registry = ""
    if len(records) > 1:
        items = "\n".join(
            f'      <li><a href="{esc(palomar_url(record))}">{esc(record["title"])}</a></li>'
            for record in records
        )
        registry = f"""
    <h2 id="palomar-records">Palomar records</h2>
    <ul>
{items}
    </ul>"""

    title, lead, url = esc(ex["headline"]), esc(ex["lead"]), esc(canonical)
    math_script = '<script defer src="/assets/mathjax/tex-chtml.js"></script>\n' if math else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<!-- Generated by scripts/{'build_paper.py' if math else 'build_home.py'} from data/works.json and content/explainers/. -->
<title>{title} | {esc(author)}</title>
<meta name="description" content="{lead}">
<meta name="author" content="{esc(author)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{lead}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}assets/og-home.png">
<meta property="og:image:alt" content="Mathematics research by {esc(author)}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/site.css">
<link rel="stylesheet" href="/assets/reading.css">
{math_script}<script data-goatcounter="https://shaikidris.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
</head>
<body class="current-reading">
<a class="skip" href="#main">Skip to content</a>
<header class="masthead"><div class="wrap">
  <a class="brand" href="/">{esc(author)}</a>
  <nav><a href="/#research">Research</a><a href="/#explainers">Explainers</a></nav>
</div></header>
<main id="main">
<article>
  <section class="hero"><div class="wrap"><div class="col">
    <h1 class="paper-title">{title}</h1>
    <p class="tagline">{lead}</p>
    <p class="byline">{esc(author)} · Graduate explainer</p>
    <div class="actions">
{actions}
    </div>
  </div></div></section>
  <section class="doc"><div class="wrap"><div class="col">
{body.rstrip()}{registry}
  </div></div></section>
</article>
</main>
<footer><div class="wrap"><div class="col">
  <a href="/#explainers">More graduate explainers</a>
</div></div></footer>
</body>
</html>
"""


def write_explainer_pages(d: dict) -> None:
    for work in d["works"]:
        ex = work.get("explainer", {})
        if "headline" not in ex:
            continue
        route = ex["url"]
        if not re.fullmatch(r"/[a-z0-9]+(?:-[a-z0-9]+)*/", route):
            raise ValueError(f"Invalid explainer route: {route}")
        body = (SITE / "content" / "explainers" / f"{work['id']}.html").read_text(encoding="utf-8")
        output = SITE / route.strip("/") / "index.html"
        output.parent.mkdir(exist_ok=True)
        output.write_text(explainer_page(work, d["author"]["name"], body), encoding="utf-8")


def jsonld(d: dict) -> str:
    a = d["author"]
    person = {"@type": "Person", "@id": BASE + "#author", "name": a["name"], "url": BASE,
              "identifier": f"https://orcid.org/{a['orcid']}",
              "sameAs": [f"https://orcid.org/{a['orcid']}", f"https://github.com/{a['github']}", a['linkedin'], a['gigalean']]}
    parts = []
    for i, w in enumerate(d["works"], 1):
        item = {"@type": "ScholarlyArticle", "name": w["title"], "abstract": w["summary"],
                "author": {"@type": "Person", "@id": person['@id'], "name": a["name"]}}
        if hexagon_record(w):
            item["sameAs"] = hexagon_record(w)["url"]
        if w.get("preprint"):
            p = w["preprint"]
            item.update({"url": preprint_url(p), "datePublished": p["date"], "version": p["version"]})
            if p.get("doi"):
                item["identifier"] = {"@type": "PropertyValue", "propertyID": "DOI", "value": p["doi"]}
            if p.get("license", "CC BY 4.0"):
                item["license"] = "https://creativecommons.org/licenses/by/4.0/"
        else:
            item["url"] = palomar_url(w["palomar"])
        hx = hexagon_record(w)
        if hx:
            item["url"] = hx["url"]
            alternates = [preprint_url(w["preprint"])] + [x["url"] for x in w.get("also", [])]
            item["sameAs"] = list(dict.fromkeys(url for url in alternates if url != hx["url"]))
            item["identifier"] = {"@type": "PropertyValue", "propertyID": "Hexagon", "value": hx["url"].rsplit('/', 1)[-1]}
            if hx.get("version"):
                item["version"] = hx["version"]
            if hx.get("date"):
                item["datePublished"] = hx["date"]
            item["license"] = "https://creativecommons.org/licenses/by/4.0/"
        if w.get("primary"):
            primary_url = w["primary"]["url"]
            alternates = [preprint_url(w["preprint"])] + [x["url"] for x in w.get("also", [])]
            item["url"] = primary_url
            item["sameAs"] = list(dict.fromkeys(url for url in alternates if url != primary_url))
        if w.get("lean_snapshot"):
            item["subjectOf"] = {"@type": "SoftwareSourceCode", "url": w["lean_snapshot"]}
            item["sameAs"] = list(dict.fromkeys(item.get("sameAs", []) + [a["url"] for a in w["also"]]))
        parts.append({"@type": "ListItem", "position": i, "item": item})
    doc = {"@context": "https://schema.org", "@type": "ProfilePage", "url": BASE,
           "name": f"{a['name']} — Mathematics research",
           "mainEntity": person,
           "hasPart": {"@type": "ItemList", "name": "Research preprints and formalizations",
                       "itemListElement": parts}}
    return json.dumps(doc, ensure_ascii=False, indent=1)


# --------------------------------------------------------------------------- page

def page(d: dict) -> str:
    a = d["author"]
    works = d["works"]
    n_pre = preprint_count(works)
    n_pal = sum(len(palomar_records(w)) for w in works)
    n_decl = sum(p["declarations"] for w in works for p in palomar_records(w))
    social_rev = f"{REV}-{n_pre}-{n_pal}-{n_decl}"
    n_ex = sum(1 for w in works if w.get("explainer"))
    filters = "".join(
        f'<button type="button" class="chip-btn" data-filter="{esc(x["id"])}" aria-pressed="false">{esc(x["name"])}</button>'
        for x in d["areas"])
    desc = (f"{a['name']}: {n_pre} open preprints in number theory, graph theory, algebra and complexity — "
            f"with selected results formalized in Lean 4 and registered on Palomar.")
    orcid = f"https://orcid.org/{a['orcid']}"
    zenodo = ("https://zenodo.org/search?q=" +
              urllib.parse.quote(f'metadata.creators.person_or_org.identifiers.identifier:"{a["orcid"]}"'))

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<!-- Generated by scripts/build_home.py from data/works.json. Edit those, not this file. -->
<title>{esc(a['name'])} — Mathematics research, preprints and Lean formalizations</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{BASE}">
<meta name="author" content="{esc(a['name'])}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">

<meta property="og:type" content="profile">
<meta property="og:site_name" content="{esc(a['name'])} — Mathematics">
<meta property="og:title" content="{esc(a['name'])} — Mathematics research">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{BASE}">
<meta property="og:image" content="{BASE}assets/og-home.png?v={social_rev}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(a['name'])} — mathematics research and formal verification">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(a['name'])} — Mathematics research">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{BASE}assets/og-home.png?v={social_rev}">
<meta name="twitter:image:alt" content="{esc(a['name'])} — mathematics research and formal verification">

<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/site.css?v={REV}">
<link rel="stylesheet" href="/assets/home.css?v={REV}">

<script type="application/ld+json">
{jsonld(d)}
</script>
<script>
  (function () {{
    try {{ var t = localStorage.getItem("theme");
      if (t) document.documentElement.setAttribute("data-theme", t); }} catch (e) {{}}
    document.documentElement.classList.add("js");
  }})();
</script>
<script data-goatcounter="https://shaikidris.goatcounter.com/count"
        async src="https://gc.zgo.at/count.js"></script>
</head>

<body class="hub">
<a class="skip" href="#main">Skip to content</a>

<header class="masthead">
  <div class="wrap">
    <a class="brand" href="/">{esc(a['name'])}</a>
    <nav>
      <a href="#research">Research</a>
      <a href="#explainers" class="opt">Explainers</a>
      <a href="#verification" class="opt">Verification</a>
      <a href="{orcid}" rel="noopener me" class="opt">ORCID</a>
      <button class="theme-toggle" id="theme-toggle" type="button" aria-label="Toggle colour theme" title="Toggle colour theme">◐</button>
    </nav>
  </div>
</header>

<main id="main">

<section class="hero hub-hero">
  <div class="wrap">
    <p class="eyebrow">Mathematics · Formal verification</p>
    <h1>{esc(a['name'])}</h1>
    <p class="tagline">
      {esc(a['affiliation'])} working in number theory, graph theory, algebra and complexity.
      My first result on Collatz descent was a personal breakthrough.
      I proved quantitative bounds for almost all starting integers in the sense of natural density.
      Since then, I’ve proved cases of Gallai’s path-decomposition conjecture and the
      rank-one Dixmier conjecture for elements of mass at most six.
      I also study spectral graph bounds, construct counterexamples to exact color-critical
      two-eigenvalue conjectures, and develop polynomial fault-detection algorithms.
      I formalize some of my proofs in Lean&nbsp;4. Selected results are registered in Palomar.
    </p>
    <p class="professional-note">
      Outside mathematics, I work in engineering leadership at Zeta, with a background in
      distributed data systems, cloud infrastructure and Apache open-source software.
      <a href="{esc(a['linkedin'])}" rel="noopener me">Professional profile →</a>
    </p>
    <div class="actions">
      <a class="btn btn-primary" href="#research">Browse the research</a>
      <a class="btn" href="{orcid}" rel="noopener me">ORCID</a>
      <a class="btn" href="{esc(a['linkedin'])}" rel="noopener me">LinkedIn</a>
      <a class="btn" href="https://palomar-registry.org/" rel="noopener">Palomar registry</a>
      <a class="btn" href="{esc(a['gigalean'])}" rel="noopener me">GigaLean profile</a>
      <a class="btn" href="https://hexagonmath.org/search?q=idris+ali+shaik" rel="noopener">Papers on Hexagon</a>
      <a class="btn" href="https://github.com/{esc(a['github'])}" rel="noopener me">GitHub</a>
      <a class="btn" href="{zenodo}" rel="noopener">All records on Zenodo</a>
    </div>
    <dl class="stats">
      <div><dt>Open preprints</dt><dd>{n_pre}</dd></div>
      <div><dt>Palomar entries</dt><dd>{n_pal}</dd></div>
      <div><dt>Registered theorem listings</dt><dd>{n_decl}</dd></div>
      <div><dt>Graduate explainers</dt><dd>{n_ex}</dd></div>
    </dl>
  </div>
</section>

<section id="research" class="research">
  <div class="wrap">
    <div class="sechead">
      <div>
        <h2>Research</h2>
      </div>
      <div class="filters" role="group" aria-label="Filter by area">
        <button type="button" class="chip-btn" data-filter="all" aria-pressed="true">All</button>{filters}
      </div>
    </div>
    {table(d)}
    <p class="tablenote">Versions and dates are those of the latest public record. Titles link to the
    paper record; Zenodo records also list earlier versions. SSRN dates identify the public revision.
    A shared preprint is counted once; theorem listings are counted per registry entry.</p>
  </div>
</section>

<section id="explainers">
  <div class="wrap">
    <h2>Graduate explainers</h2>
    <p class="lede">Worked examples and proof guides for first-year graduate students, with links to the
    preprints and checked Lean declarations. <a href="/kkp-guide/">Spectral graph theory guide</a> · <a href="/gallai-guide/">Gallai path decomposition guide</a> · <a href="/polylog-guide/">Collatz first-passage guide</a></p>
    <div class="grid excards">{explainer_cards(d)}
    </div>
  </div>
</section>

<section id="verification">
  <div class="wrap narrow">
    <h2>What the formal verification certifies</h2>
    <p>
      Each Palomar entry records a Lean&nbsp;4 project at one pinned GitHub commit, the selected
      declarations that were machine-checked against it, and an archival fork that preserves the source.
      A <em>high</em> trust level means the registry's checks passed for those declarations.
    </p>
    <p>
      This is <strong>mechanical verification and preservation, not peer review</strong>. It certifies the
      listed declarations — not every specialization, remark or literature comparison in the manuscript.
      Each manuscript is written to be checked independently of its formalization.
    </p>
    <div class="note caution">
      <p><strong>Scope.</strong> The Collatz results are almost-all statements in natural density, or
      positive-density statements; none proves the Collatz conjecture or excludes exceptional cycles or
      divergent orbits. The path-decomposition results settle specific cases; Gallai's conjecture in
      general remains open. The Dixmier result covers mass at most six in the stated grading;
      the general Dixmier conjecture remains open.</p>
    </div>
    <p><a href="https://palomar-registry.org/about" rel="noopener">About the Palomar registry →</a></p>
  </div>
</section>

</main>

<footer>
  <div class="wrap">
    <p style="margin:0">
      © 2026 {esc(a['name'])} · Licences are specified by each linked record;
      Lean code under the licence of each repository ·
      <a href="{orcid}" rel="noopener me">ORCID</a> ·
      <a href="https://github.com/{esc(a['github'])}" rel="noopener me">GitHub</a>
    </p>
    <p style="margin:.45rem 0 0;font-size:.85rem">
      Privacy-friendly, cookieless page and interaction counts are collected
      with <a href="https://www.goatcounter.com/help/privacy" rel="noopener">GoatCounter</a>;
      no form values are sent.
    </p>
  </div>
</footer>

<script>
  (function () {{
    var btn = document.getElementById("theme-toggle");
    btn && btn.addEventListener("click", function () {{
      var root = document.documentElement, cur = root.getAttribute("data-theme");
      if (!cur) cur = window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
      var next = cur === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try {{ localStorage.setItem("theme", next); }} catch (e) {{}}
    }});
    var chips = [].slice.call(document.querySelectorAll(".chip-btn"));
    var groups = [].slice.call(document.querySelectorAll(".worktable tbody[data-area]"));
    function apply(f) {{
      chips.forEach(function (c) {{ c.setAttribute("aria-pressed", String(c.dataset.filter === f)); }});
      groups.forEach(function (g) {{ g.hidden = !(f === "all" || g.dataset.area === f); }});
    }}
    chips.forEach(function (c) {{ c.addEventListener("click", function () {{ apply(c.dataset.filter); }}); }});
  }})();
</script>
</body>
</html>
"""


# --------------------------------------------------------------------------- check

def get(url: str, *, accept: str = "application/json"):
    # curl uses the system trust store; python.org builds of Python ship without
    # one until "Install Certificates.command" is run.
    out = subprocess.run(["curl", "-fsSL", "--max-time", "30",
                          "-A", "shaikidris-site-check", "-H", f"Accept: {accept}", url],
                         capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def zenodo_version(url: str, latest: dict) -> str:
    """Prefer the author label. Unlabelled records display the repository version index."""
    label = latest["metadata"].get("version")
    if label:
        return str(label).lstrip("vV")
    record = get(url, accept="application/vnd.inveniordm.v1+json")
    versions = record["versions"]
    if (str(record["id"]) != str(latest["id"])
            or record["pids"]["doi"]["identifier"] != latest["doi"]
            or not record["is_published"] or not versions["is_latest"]):
        raise ValueError(f"Inconsistent Zenodo version metadata for {latest['doi']}")
    return str(versions["index"])


def registration_drift(work: dict, pal: dict, entry: dict) -> list[str]:
    """Check the selected version, even when its registry ID has not changed."""
    problems = []
    if (entry["id"], entry["version"], entry["status"]) != (pal["id"], pal["version"], "registered"):
        problems.append("registration ID, version or status")
    if entry["trust"]["level"] != pal["trust"]:
        problems.append("trust level")
    if len(entry["formalization"]["theorem_names"]) != pal["declarations"]:
        problems.append("selected declaration count")
    repo = entry["source"]["repository"]
    if repo.split("/", 1)[-1] not in work["repos"]:
        problems.append("repository")
    url = f'https://github.com/{repo}/tree/{entry["source"]["commit"]}'
    if pal.get("source_url", url) != url:
        problems.append("registered source commit")
    return problems


def check(d: dict) -> int:
    drift = 0
    orcid = d["author"]["orcid"]
    known_pre = {w["preprint"]["concept"] for w in d["works"] if w.get("preprint", {}).get("concept")}
    registered = {}
    for w in d["works"]:
        for pal in palomar_records(w):
            if pal["id"] in registered:
                raise ValueError(f"Duplicate registration {pal['id']}")
            registered[pal["id"]] = (w, pal)

    for w in d["works"]:
        pre = w.get("preprint")
        if pre and pre.get("doi", "").startswith("10.5281/zenodo."):
            rid = pre["doi"].split("zenodo.")[-1]
            url = f"https://zenodo.org/api/records/{rid}/versions/latest"
            latest = get(url)
            v = zenodo_version(url, latest)
            if v != pre["version"] or latest["doi"] != pre["doi"]:
                drift += 1
                print(f"[preprint] {w['id']}: works.json v{pre['version']} -> Zenodo v{v} ({latest['doi']})")
            ex = w.get("explainer")
            if ex and ex.get("covers") and ex["covers"] != v:
                print(f"[explainer] {w['id']}: {ex['url']} written for v{ex['covers']}, latest v{v} (banner should say so)")
        for pal in palomar_records(w):
            rec = get(f"https://data.palomar-registry.org/versions/{pal['id']}.json")
            top = max((x["version"] for x in rec["entries"] if x.get("status") == "registered"), default=0)
            if top != pal["version"]:
                drift += 1
                print(f"[palomar] {w['id']}: works.json v{pal['version']} -> registry v{top}")

    q = urllib.parse.urlencode({"q": f'creators.orcid:"{orcid}"', "size": 25})
    for r in get(f"https://zenodo.org/api/records?{q}")["hits"]["hits"]:
        if r["metadata"]["resource_type"].get("type") == "publication" and r.get("conceptdoi") not in known_pre:
            drift += 1
            print(f"[new preprint] {r['metadata']['title']} ({r['doi']}) is not in works.json")
    q = urllib.parse.urlencode({"q": d["author"]["github"]})
    feed = get(f"https://data.palomar-registry.org/api/v1/results?{q}")
    if feed.get("next") or feed.get("dropped"):
        raise ValueError("Incomplete Palomar feed. Check all pages before reporting parity.")
    for e in feed["entries"]:
        if e["id"] in registered:
            work, record = registered.pop(e["id"])
            for field in registration_drift(work, record, e):
                drift += 1
                print(f"[palomar] {work['id']}: check {field} for {e['id']}")
        elif any(a.get("name") == d["author"]["name"] for a in e.get("authors", [])):
            drift += 1
            print(f"[new palomar] {e['id']} v{e['version']}: {e['title']} is not in works.json")
    for missing in registered:
        drift += 1
        print(f"[palomar] {missing} is missing from the public catalogue")

    print("no drift" if not drift else f"{drift} item(s) differ from the live records")
    return 1 if drift else 0


def main() -> None:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    if "--check" in sys.argv:
        sys.exit(check(d))
    write_explainer_pages(d)
    OUT.write_text("\n".join(line.rstrip() for line in page(d).splitlines()) + "\n", encoding="utf-8")
    from build_sitemap import write_sitemap
    write_sitemap(SITE, BASE)
    print(f"wrote {OUT} ({OUT.stat().st_size:,} bytes, {len(d['works'])} works)")


if __name__ == "__main__":
    main()
