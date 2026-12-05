from __future__ import annotations

import argparse
import os
import re
import shutil
import zipfile
from dataclasses import dataclass
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
GITHUB = "https://github.com/lubomir-angelov"
LINKEDIN = "https://www.linkedin.com/in/lyubomir-angelov-a09bb010a/"
DAYS = [("20 May", 43, 17), ("21 May", 48, 25), ("22 May", 36, 23), ("23 May", 20, 12), ("26 May", 23, 12)]
CATEGORIES = ["Platforms", "Computer vision", "Applied AI", "Photonics"]
STAGES = [("Production", "Production"), ("PoC", "Proofs of concept")]
TRACKS = [("Scientific", "Research with measured data, held-out evaluation and published benchmarks."),
          ("Enterprise", "Platforms, production systems and proofs of concept built for retail, hospitality and banking.")]
HOME_SCIENTIFIC = ["silicon-photonics", "archaeotopia", "pickup-putdown", "ai-co-scientist"]
HOME_ENTERPRISE = ["hard-rock-platform", "schwarz-platform", "edge-vision", "factory-quality-control"]
# Benchmark figures referenced from content with a line "::figure <key>".
# Bars: (label, value 0..1, series) where series is "base", "main" or "miss".
FIGURES = {
    "photonics-hero": {
        "title": "Calibrating microring models on a measured wafer",
        "meta": ("Silicon photonics", "2,074 rings · 34 dies"),
        "legend": [("main", "Meets the 50 % target"), ("miss", "Below target")],
        "groups": [
            ("Error reduction on held-out dies", [("Group index n_g", 0.669, "main"), ("Loaded Q", 0.739, "main"), ("Propagation loss", 0.576, "main"), ("Self-coupling", 0.461, "miss")]),
        ],
        "note": None,
        "bottom": "12 of 14 acceptance targets pass",
        "link": ("work/silicon-photonics/", "Read the case study"),
        "target": 0.5,
    },
    "archaeotopia-test": {
        "title": "Frozen blind test: baseline against the retrained detector",
        "meta": ("ArchaeoTopia", "249 mounds · 4 unseen sheets"),
        "legend": [("base", "Baseline, mean of 3 checkpoints"), ("main", "Retrained detector")],
        "groups": [
            ("Detector recall within 5 px", [("Baseline", 0.806, "base"), ("Retrained", 0.904, "main")]),
            ("Detector precision", [("Baseline", 0.980, "base"), ("Retrained", 0.991, "main")]),
            ("Detector F1", [("Baseline", 0.888, "base"), ("Retrained", 0.945, "main")]),
            ("End to end, mask IoU ≥ 0.5", [("Baseline", 0.869, "base"), ("Retrained", 0.944, "main")]),
        ],
        "note": "Confidence 0.25. Baseline values are the mean of three checkpoints; the table gives their range.",
        "target": None,
    },
    "archaeotopia-home": {
        "title": "Mound symbols on unseen map sheets",
        "meta": ("Frozen blind test", "249 mounds · 4 sheets"),
        "legend": [("base", "Baseline, mean of 3 checkpoints"), ("main", "Retrained detector")],
        "groups": [
            ("Detector recall within 5 px", [("Baseline", 0.806, "base"), ("Retrained", 0.904, "main")]),
            ("End to end, mask IoU ≥ 0.5", [("Baseline", 0.869, "base"), ("Retrained", 0.944, "main")]),
        ],
        "note": None,
        "bottom": "Precision 0.991 · McNemar p < 10⁻⁵",
        "link": ("work/archaeotopia/", "Read the case study"),
        "target": None,
    },
    "photonics-holdout": {
        "title": "Held-out error reduction, calibrated vs. nominal model",
        "meta": ("Acceptance run", "3 Dec 2026 · 12 of 14 targets pass"),
        "legend": [("main", "Meets the 50 % target"), ("miss", "Below target")],
        "groups": [
            ("IME wafer, held-out dies", [("Group index n_g", 0.669, "main"), ("Loaded Q", 0.739, "main"), ("Propagation loss", 0.576, "main"), ("Self-coupling", 0.461, "miss")]),
            ("UBC chip 10, held-out 2 mm tiles", [("Group index n_g", 0.869, "main"), ("Loaded Q", 0.531, "main"), ("Propagation loss", 0.492, "miss")]),
            ("Synthetic dies", [("Group index n_g", 0.510, "main")]),
        ],
        "note": "Error of the population model on devices it was not fitted to, relative to the nominal design model. Dashed line: the 50 % acceptance target.",
        "target": 0.5,
    },
}
PROJECT_ORDER = ["hard-rock-platform","schwarz-platform","edge-vision","factory-quality-control","headset-recognition","smart-cart","server-recognition","pickup-putdown","archaeotopia","anomaly-detection","hard-rock-recommendations","hard-rock-reporting","complaint-management","ai-co-scientist","silicon-photonics"]
RELATED = {
    "headset-recognition": ["smart-cart","server-recognition"],
    "smart-cart": ["headset-recognition","server-recognition"],
    "server-recognition": ["headset-recognition","smart-cart"],
    "schwarz-platform": ["hard-rock-platform","edge-vision"],
    "edge-vision": ["factory-quality-control","spark-driver"],
    "factory-quality-control": ["edge-vision","smart-cart"],
    "spark-driver": ["edge-vision","schwarz-platform"],
    "cicd-across-platforms": ["edge-vision","hard-rock-platform","schwarz-platform"],
    "pickup-putdown": ["candidate-timing","archaeotopia"],
    "candidate-timing": ["pickup-putdown","archaeotopia"],
    "ai-co-scientist": ["silicon-photonics","archaeotopia"],
    "archaeotopia": ["pickup-putdown","ai-co-scientist"],
    "silicon-photonics": ["ai-co-scientist","archaeotopia"],
    "hard-rock-platform": ["hard-rock-recommendations","hard-rock-reporting"],
    "hard-rock-recommendations": ["hard-rock-platform","hard-rock-reporting"],
    "hard-rock-reporting": ["hard-rock-platform","complaint-management"],
    "complaint-management": ["hard-rock-reporting","ai-co-scientist"],
    "anomaly-detection": ["edge-vision","schwarz-platform"],
}

@dataclass
class Entry:
    key: str
    section: str
    meta: dict[str, str]
    body: str

    @property
    def path(self):
        return f"{'work' if self.section == 'projects' else self.section}/{self.key}/"

def load_entries():
    entries = {}
    for path in sorted((ROOT / "content").glob("*/*.md")):
        front, body = path.read_text().split("\n\n", 1)
        meta = dict(line.split(": ",1) for line in front.splitlines())
        entries[path.stem] = Entry(path.stem, path.parent.name, meta, body)
    return entries

def rel(page, target):
    return os.path.relpath(target or ".", start=page or ".") + ("/" if not Path(target).suffix else "")

def anchor(page, target, label, cls=""):
    return f'<a class="{cls}" href="{escape(rel(page,target))}">{escape(label)}</a>'

def header(page, active):
    nav = []
    for label, path in [("Home",""),("Work","work/"),("Notes","notes/"),("About","about/")]:
        current = (' aria-current="page"' if page == path else ' aria-current="location"') if active == label else ''
        nav.append(f'<a href="{rel(page,path)}"{current}>{label}</a>')
    return f'<header class="mast"><a class="brand" href="{rel(page,"")}"><span class="mark" aria-hidden="true">LA</span><span>Lyubomir Angelov</span></a><nav aria-label="Main navigation">{"".join(nav)}</nav></header>'

def page_html(page, name, desc, main, active):
    footer = f'<footer><div><span class="footer-name">Lyubomir Angelov</span><span class="location">Burgas, Bulgaria</span></div><div class="footlinks"><a href="{GITHUB}">GitHub</a><a href="{LINKEDIN}">LinkedIn</a></div></footer>'
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(name)} · Lyubomir Angelov</title><meta name="description" content="{escape(desc,quote=True)}">
<meta name="theme-color" content="#f8f8f4"><link rel="stylesheet" href="{rel(page,'assets/style.css')}"></head>
<body><a class="skip" href="#main">Skip to content</a><div class="container">{header(page,active)}<main id="main">{main}</main>{footer}</div></body></html>'''

EVENT_STATS = '<div class="tiles tiles-3"><div class="tile"><div class="tile-value">259</div><div class="tile-label">annotated event groups</div></div><div class="tile"><div class="tile-value">170 / 89</div><div class="tile-label">pickups / putdowns</div></div><div class="tile"><div class="tile-value">0.434</div><div class="tile-label">event F1 from clip timing alone, no pixels</div></div></div>'

def event_plot(page, link=False, stats=False):
    columns = []
    for date, pickup, putdown in DAYS:
        squares = "".join(f'<b class="{"pick" if n < pickup else "put"}"></b>' for n in range(pickup+putdown))
        columns.append(f'<div class="col" aria-label="{date}, {pickup} pickups and {putdown} putdowns"><div class="total">{pickup+putdown}</div><div class="dots" aria-hidden="true">{squares}</div><div class="day">{date}</div></div>')
    credit = anchor(page,"work/pickup-putdown/","Read the case study","on-dark") if link else "One square = one event"
    return f'''<figure class="event-figure"><div class="plate-meta"><span>CV workshop</span><span>May 2026</span></div>
<figcaption>Shelf interactions</figcaption><div class="legend"><span><i class="pick"></i>Pickup</span><span><i class="put"></i>Putdown</span></div>
<div class="plot">{"".join(columns)}</div>{EVENT_STATS if stats else ""}<div class="plate-bottom"><span>259 events · 42 recordings</span><span>{credit}</span></div></figure>'''

def small_visual(key):
    if key == "edge-vision":
        return '<div class="mini time" aria-hidden="true"><div class="mini-label">Preprocessing time</div><div class="ministat">10h <em>to</em> 1h</div><div class="timelines"><i></i><i></i></div><div class="mini-sub">training-data preprocessing</div></div>'
    if key == "hard-rock-platform":
        return '<div class="mini infra" aria-hidden="true"><div class="mini-label">Private analytics platform</div><div class="arch-band">Azure · 5 stages</div><div class="arch-child">Databricks</div><div class="arch-child">Snowflake</div></div>'
    if key == "schwarz-platform":
        return '<div class="mini stat platform-mini" aria-hidden="true"><div class="mini-label">Multi-tenant AI platform</div><div class="ministat">300+</div><div class="mini-sub">applications · 3 stages per project</div></div>'
    if key == "factory-quality-control":
        return '<div class="mini flow" aria-hidden="true"><div class="mini-label">Quality gate</div><div class="flow-steps"><span>YOLOv7</span><span>OCR</span><span>Rules</span></div><div class="mini-sub">pass / fail per package</div></div>'
    return '<div class="mini maps" aria-hidden="true"><div class="mini-label">Blind-test recall</div><div class="recall"><i style="--v:81%">0.81</i><i style="--v:90%">0.90</i></div><div class="recall-keys"><span>Baseline</span><span>Retrained</span></div></div>'

def stat_plate(meta, title, stats, bottom, page, link):
    tiles = "".join(f'<div class="tile"><div class="tile-value">{v}</div><div class="tile-label">{escape(l)}</div></div>' for v, l in stats)
    return f'''<figure class="bench-figure stat-plate"><div class="plate-meta"><span>{escape(meta[0])}</span><span>{escape(meta[1])}</span></div>
<figcaption>{escape(title)}</figcaption><div class="tiles">{tiles}</div><div class="plate-bottom"><span>{escape(bottom)}</span><span>{anchor(page,link,"Read the case study","on-dark")}</span></div></figure>'''

def cosci_plate(page):
    tiles = [("41 / 41", "papers OCR’d, graph-ingested and voiced"), ("10,693", "entities in the knowledge graph"),
             ("27.8 h", "audio rendered, ~121× real time"), ("470", "unit tests across 6 services")]
    tile_html = "".join(f'<div class="tile"><div class="tile-value">{v}</div><div class="tile-label">{escape(l)}</div></div>' for v, l in tiles)
    stages = [("Graph ingest", 25.6, "25.6 h"), ("OCR, 421 pages", 7.0, "7.0 h"), ("Speech synthesis", 0.23, "14 min")]
    bars = "".join(f'<div class="bar-row" title="{escape(l)}: {t} of GPU time"><span class="bar-label">{escape(l)}</span><span class="bar-track"><b class="main" style="--v:{max(v/25.6*100,1.5):.1f}%"></b></span><span class="bar-value">{t}</span></div>' for l, v, t in stages)
    return f'''<figure class="bench-figure stat-plate"><div class="plate-meta"><span>Local AI Co-Scientist</span><span>one RTX 5090</span></div>
<figcaption>Turning a research corpus into memory and audio</figcaption><div class="tiles">{tile_html}</div><div class="bar-group cosci-bars"><div class="bar-group-name">GPU time per stage</div>{bars}</div><div class="plate-bottom"><span>Agent query API in progress</span><span>{anchor(page,"work/ai-co-scientist/","Read the case study","on-dark")}</span></div></figure>'''

def dashboard(page, key):
    if key == "silicon-photonics":
        return stat_plate(("Silicon photonics", "IME wafer · 2,074 rings"), "Mapping fabrication variation across a wafer",
            [("2.42 → 0.68 nm", "held-out resonance error, wafer mean vs. spatial model"), ("0.953", "coverage of the 95 % intervals"),
             ("4.6 mm", "correlation length of the variation"), ("99.2 %", "devices characterised automatically")],
            "Reproducible to rtol 10⁻⁶", page, "work/silicon-photonics/")
    if key == "archaeotopia":
        return bench_figure("archaeotopia-home", page)
    if key == "pickup-putdown":
        return event_plot(page, True, stats=True)
    if key == "ai-co-scientist":
        return cosci_plate(page)
    return ""

def card_label(entry):
    m = entry.meta
    org = m["Organization"].split(" · ")[0]
    return f'{org} · {m["Category"]}' if m.get("Track") == "Scientific" else org

def relabel(html, cls, label):
    """Put the card's organisation (and category) into the visual's own label."""
    return re.sub(rf'(<div class="{cls}"><span>|<div class="{cls}">)[^<]*', lambda mt: mt.group(1)+escape(label), html, count=1)

def featured_card(page, entry):
    m = entry.meta
    visual = relabel(small_visual(entry.key), "mini-label", card_label(entry))
    return f'<a class="feature" href="{rel(page,entry.path)}"><h3 class="card-title">{escape(m["Title"])}</h3>{visual}<div class="feature-copy"><p>{escape(m["Summary"])}</p></div></a>'

def dashboard_card(page, entry):
    m = entry.meta
    figure = relabel(dashboard(page, entry.key), "plate-meta", card_label(entry))
    href = rel(page,entry.path)
    return f'<article class="dash-card"><h3 class="card-title"><a href="{href}">{escape(m["Title"])}</a></h3>{figure}<a class="dash-copy" href="{href}"><p>{escape(m["Summary"])}</p></a></article>'

def row(page, entry):
    m = entry.meta
    return f'<a class="project-row" href="{rel(page,entry.path)}"><div><div class="eyebrow">{escape(m["Organization"])}</div><h3>{escape(m["Title"])}</h3><p>{escape(m["Summary"])}</p></div><span class="row-status">{escape(m["Status"])}</span></a>'

def home(entries):
    science = "".join(dashboard_card("",entries[k]) for k in HOME_SCIENTIFIC)
    enterprise = "".join(featured_card("",entries[k]) for k in HOME_ENTERPRISE)
    notes = "".join(row("",entries[k]) for k in ["cicd-across-platforms","candidate-timing","spark-driver"])
    return f'''<section class="hero"><div class="hero-type"><p class="eyebrow hero-label"><span class="rule"></span>AI architect &amp; software engineer</p>
<h1>Lyubomir<br><em>Angelov</em></h1><p class="intro">I build data platforms and applied AI systems. My work takes me from the retail shelf and the data center to photonic chips and the symbols on an archaeologist’s map.</p>
<div class="actions">{anchor("","work/","Explore my work","primary")}{anchor("","about/","About me","text-link")}</div></div>
{bench_figure("photonics-hero")}</section>
<section class="home-section"><div class="section-head"><h2>Scientific work</h2>{anchor("","work/scientific/","View all scientific work","text-link")}</div><p class="section-blurb">Independent research with measured data, held-out evaluation and published benchmarks.</p><div class="dashboards">{science}</div></section>
<section class="home-section"><div class="section-head"><h2>Enterprise work</h2>{anchor("","work/enterprise/","View all enterprise work","text-link")}</div><div class="features">{enterprise}</div></section>
<section class="home-section"><div class="section-head"><h2>Engineering notes</h2>{anchor("","notes/","All notes","text-link")}</div>{notes}</section>'''

def ordered_projects(entries):
    projects = [entries[k] for k in PROJECT_ORDER if k in entries]
    return projects + [e for e in entries.values() if e.section=="projects" and e not in projects]

def by_category(page, items):
    cats = {}
    for e in items:
        cats.setdefault(e.meta["Category"],[]).append(e)
    return "".join(f'<h3 class="subgroup">{escape(cat)}</h3>'+"".join(row(page,e) for e in cats[cat]) for cat in dict.fromkeys(CATEGORIES+list(cats)) if cat in cats)

def track_items(entries, track):
    return [e for e in ordered_projects(entries) if e.meta.get("Track","Enterprise")==track]

def work_index(page, entries):
    cards = []
    for track, blurb in TRACKS:
        items = track_items(entries, track)
        cats = ", ".join(dict.fromkeys(e.meta["Category"] for e in items))
        titles = "".join(f"<li>{escape(e.meta['Title'])}</li>" for e in items[:4])
        cards.append(f'<a class="track-card" href="{rel(page,"work/"+track.lower()+"/")}"><h2>{escape(track)}</h2><p>{escape(blurb)}</p><ul>{titles}</ul><span class="track-more">View {escape(track.lower())} work →</span></a>')
    return f'<div class="index-head"><h1>My <em>work</em></h1><p>Case studies from scientific research and enterprise engineering. The scientific work is independent research; my enterprise roles are covered in more detail in my CV.</p></div><div class="track-cards">{"".join(cards)}</div>'

def track_page(page, entries, track):
    blurb = dict(TRACKS)[track]
    items = track_items(entries, track)
    if track == "Enterprise":
        jumps, sections = [], []
        for stage, label in STAGES:
            group = [e for e in items if e.meta.get("Stage")==stage]
            if not group:
                continue
            key = stage.lower()
            jumps.append(f'<a href="#{key}">{escape(label)} <span>{len(group)}</span></a>')
            sections.append(f'<section class="group" id="{key}"><h2>{escape(label)}</h2>{by_category(page, group)}</section>')
        nav = f'<nav class="jumps" aria-label="Stages">{"".join(jumps)}</nav>'
        body = "".join(sections)
    else:
        nav, body = "", f'<section class="group">{by_category(page, items)}</section>'
    other = [t for t, _ in TRACKS if t != track][0]
    count = f'{len(items)} case studies'
    if track == "Enterprise":
        count += "".join(f' · {sum(e.meta.get("Stage")==st for e in items)} {lab.lower()}' for st, lab in STAGES)
    else:
        count += f' · {len(dict.fromkeys(e.meta["Category"] for e in items))} research areas'
    return f'<div class="crumb">{anchor(page,"work/","Work")}<span>/</span>{escape(track)}</div><div class="index-head"><p class="eyebrow track-count">{escape(count)}</p><h1>{escape(track)} <em>work</em></h1><p>{escape(blurb)}</p>{nav}</div>{body}<p class="track-switch">{anchor(page,"work/"+other.lower()+"/","See "+other.lower()+" work","text-link")}</p>'

def notes_index(page, entries):
    return '<div class="index-head"><h1>Engineering <em>notes</em></h1><p>Short posts on the experiments and engineering decisions behind my projects.</p></div>' + "".join(row(page,e) for e in entries.values() if e.section=="notes")

def redirect_html(target):
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0; url={target}"><link rel="canonical" href="{target}"><title>Moved</title></head><body><p>This page has moved to <a href="{target}">{target}</a>.</p></body></html>'

def article(entry, entries):
    page, m = entry.path, entry.meta
    plural = entry.section.capitalize()
    sections = []
    current = None
    for line in entry.body.splitlines():
        if line.startswith("## "):
            current = (line[3:],[])
            sections.append(current)
        elif line.strip():
            if current is None:
                current = ("",[])
                sections.append(current)
            current[1].append(line.strip())
    blocks = []
    contents = []
    for idx,(title,pars) in enumerate(sections,1):
        content = render_blocks(page, pars)
        blocks.append(f'<section id="section-{idx}"><h2>{escape(title)}</h2>{content}</section>')
        contents.append(f'<a href="#section-{idx}">{escape(title)}</a>')
    figure = event_plot(page) if entry.key=="pickup-putdown" else ""
    related = [entries[k] for k in RELATED.get(entry.key,[]) if k in entries]
    more = '<section class="related"><h2>Related reading</h2>'+ "".join(row(page,e) for e in related)+'</section>' if related else ""
    if entry.section == "projects":
        track = m.get("Track","Enterprise")
        crumb = f'{anchor(page,"work/","Work")}<span>/</span>{anchor(page,"work/"+track.lower()+"/",track)}<span>/</span>{escape(m["Category"])}'
    else:
        crumb = f'{anchor(page,entry.section+"/",plural)}<span>/</span>{escape(m["Category"])}'
    return f'''<div class="crumb">{crumb}</div>
<header class="article-title"><div class="eyebrow">{escape(m["Organization"])} <span>·</span> {escape(m["Status"])}</div><h1>{escape(m["Title"])}</h1><p>{escape(m["Summary"])}</p></header>
<div class="article-layout"><aside class="contents"><h2>On this page</h2>{"".join(contents)}</aside><div class="prose">{"".join(blocks)}{figure}</div></div>{more}'''

def inline(text):
    out = escape(text)
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', out)

def render_blocks(page, lines):
    """Paragraphs, '- ' lists, '|' tables and '::figure key' lines."""
    html, i = [], 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(f"<li>{inline(lines[i][2:])}</li>"); i += 1
            html.append(f"<ul>{''.join(items)}</ul>")
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            head = "".join(f'<th scope="col">{inline(c)}</th>' for c in rows[0])
            body = "".join("<tr>"+"".join(f'<td>{inline(c)}</td>' for c in r)+"</tr>" for r in rows[1:])
            html.append(f'<div class="table-wrap"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')
        elif line.startswith("::figure "):
            html.append(bench_figure(line.split(None,1)[1])); i += 1
        else:
            html.append(f"<p>{inline(line)}</p>"); i += 1
    return "".join(html)

def bench_figure(key, page=""):
    f = FIGURES[key]
    legend = "".join(f'<span><i class="{s}"></i>{escape(label)}</span>' for s, label in f["legend"])
    target = f'<div class="target" style="--t:{f["target"]*100:.1f}%" aria-hidden="true"></div>' if f["target"] is not None else ""
    groups = []
    for name, bars in f["groups"]:
        rows = []
        for label, value, series in bars:
            pct = f"{value*100:.1f}%"
            shown = f"{value:.3f}" if f["target"] is None else f"{value*100:.0f} %"
            flag = ' <span class="flag">below target</span>' if series == "miss" else ""
            rows.append(f'<div class="bar-row" title="{escape(name)}: {escape(label)} {shown}"><span class="bar-label">{escape(label)}</span><span class="bar-track">{target}<b class="{series}" style="--v:{pct}"></b></span><span class="bar-value">{shown}{flag}</span></div>')
        groups.append(f'<div class="bar-group"><div class="bar-group-name">{escape(name)}</div>{"".join(rows)}</div>')
    return f'''<figure class="bench-figure"><div class="plate-meta"><span>{escape(f["meta"][0])}</span><span>{escape(f["meta"][1])}</span></div>
<figcaption>{escape(f["title"])}</figcaption><div class="legend">{legend}</div>{"".join(groups)}{f'<p class="bench-note">{escape(f["note"])}</p>' if f.get("note") else ""}{f'<div class="plate-bottom"><span>{escape(f["bottom"])}</span><span>{anchor(page,f["link"][0],f["link"][1],"on-dark")}</span></div>' if f.get("link") else ""}</figure>'''

def about():
    p = "about/"
    return f'''<div class="index-head"><p class="eyebrow">Burgas, Bulgaria</p><h1>About <em>me</em></h1><p>I’m Lyubomir Angelov, a software engineer and AI architect. I have been programming since I was twelve, and I bring a background in archaeology to my research.</p></div>
<div class="about-layout"><div class="prose"><section><h2>Early foundations</h2><p>I began programming in C++ at the age of twelve. Throughout my school years I competed in mathematics and programming competitions, which taught me to reason a problem through before writing any code.</p><p>I studied at the Nancho Popovich High School in Shumen and, alongside it, at the A&amp;B Programming School, where professors from Shumen University gave us an education equivalent to a computer science degree, covering algorithms, data structures and the fundamentals of computing.</p></section>
<section><h2>How I work</h2><p>I enjoy building software the way I enjoy a good book or a strategy board game. I like diving deep into the design, then switching into focused engineering to carry the decisions through. Typing the code has never been my favorite part of the craft. What I enjoy most is finding the best approach and then bending the codebase into the right shape and form. That skill is still relevant in the age of AI, and arguably more so, given the sheer volume and speed of the code being produced today.</p></section>
<section><h2>From archaeology to engineering</h2><p>I studied archaeology at Sofia University before making software engineering my profession. Years later the two fields came together in AI ArchaeoTopia, a project with the Bulgarian Academy of Sciences in which I recognize archaeological symbols on scanned historical maps. That work is also the subject of my master’s thesis in Artificial Intelligence at Burgas Free University.</p></section>
<section><h2>Building and operating systems</h2><p>At Schwarz Digits I moved from Hadoop operations to building a multi-tenant AI platform on Azure, then to computer vision, where I was responsible for the CI/CD of the team’s microservices and shared library, and later to data delivery. That range shaped how I approach architecture: a model has to fit the environment where people will deploy it, run it and investigate its mistakes.</p><p>At Hard Rock International I led the architecture of the Azure analytics platform and built its private Databricks environment in-house, designed the real-time recommendation engine and delivered the CI/CD for a reporting agent used by casino teams. At Commerzbank Digital Center I helped take a complaint-processing system for bank employees from proof of concept to production.</p></section>
<section><h2>Current research interests</h2><p>I’m interested in how engineers verify the outputs of an AI system. That question connects my work on classifying retail video, reading symbols on historical maps, extracting evidence from research papers and comparing photonic devices with their measurements from the lab.</p></section></div>
<aside class="about-links"><h2>Find me online</h2><a href="{GITHUB}">GitHub</a><a href="{LINKEDIN}">LinkedIn</a>{anchor(p,"work/","Browse my work")}</aside></div>'''

def build(output, bundle=False):
    entries = load_entries()
    pages = [("","Engineering portfolio","Data platforms, computer vision and applied AI by Lyubomir Angelov.",home(entries),"Home"),
             ("about/","About","About Lyubomir Angelov, a Bulgarian software engineer and AI architect.",about(),"About")]
    pages.append(("work/","Work","Scientific and enterprise work by Lyubomir Angelov.",work_index("work/",entries),"Work"))
    for track, _ in TRACKS:
        url = "work/"+track.lower()+"/"
        pages.append((url,track+" work",track+" work by Lyubomir Angelov.",track_page(url,entries,track),"Work"))
    pages.append(("notes/","Engineering notes","Engineering notes by Lyubomir Angelov.",notes_index("notes/",entries),"Notes"))
    for e in entries.values():
        pages.append((e.path,e.meta["Title"],e.meta["Summary"],article(e, entries),"Work" if e.section=="projects" else e.section.capitalize()))
    for path,title,desc,body,section in pages:
        dest=output/path/"index.html"
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_text(page_html(path,title,desc,body,section),encoding="utf-8")
    # Old /projects/ URLs redirect to /work/.
    redirects = {"projects/": "work/", **{f"projects/{e.key}/": e.path for e in entries.values() if e.section=="projects"}}
    for src, dst in redirects.items():
        dest = output/src/"index.html"
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_text(redirect_html(rel(src,dst)),encoding="utf-8")
    (output/"assets").mkdir(exist_ok=True)
    shutil.copyfile(ROOT/"style.css",output/"assets/style.css")
    if (ROOT/"static").is_dir():
        shutil.copytree(ROOT/"static",output,dirs_exist_ok=True)
    (output/".nojekyll").touch()
    if bundle:
        dest=output/"downloads"/"github-pages.zip"
        dest.parent.mkdir(exist_ok=True)
        with zipfile.ZipFile(dest,"w",zipfile.ZIP_DEFLATED) as z:
            for src in [ROOT/"build.py",ROOT/"style.css",ROOT/"README.md",*sorted((ROOT/"content").glob("*/*.md")),*sorted(f for f in (ROOT/"static").rglob("*") if f.is_file())]:
                z.write(src,src.relative_to(ROOT))
            for src in sorted(output.rglob("*")):
                if src.is_file() and src.relative_to(output).parts[0]!="downloads":
                    z.write(src,Path("docs")/src.relative_to(output))
    print(f"Built {len(pages)} pages in {output}.")

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,default=ROOT/"docs")
    parser.add_argument("--bundle",action="store_true")
    args=parser.parse_args()
    build(args.output,args.bundle)
