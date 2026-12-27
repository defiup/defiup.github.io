# DefiUp Research static site generator. Run from the repo root: python3 tools/build_site.py
import pathlib, re, json, html as H

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://defiup.github.io"
import hashlib
VER = hashlib.md5((ROOT / "assets/site.css").read_bytes() + (ROOT / "assets/site.js").read_bytes()).hexdigest()[:8]
BUILD = hashlib.md5(b"".join(f.read_bytes() for f in sorted((ROOT / "tools").rglob("*")) if f.is_file() and "__pycache__" not in f.parts) + VER.encode()).hexdigest()[:10]   # one id per build; site.js reloads a stale copy
(ROOT / "version.txt").write_text(BUILD + "\n")
NAV = [("Home", ""), ("Daily Notes", "daily/"), ("Weekly Reports", "reports/"), ("Research", "research/"), ("Track Record", "track-record/"), ("About", "about/")]

# ---------- contact icons (user, 2026-12-25): icons only, no names; the name stays as a tooltip and for screen readers ----------
ICONS = json.loads((ROOT / "tools/icons.json").read_text(encoding="utf-8"))   # simple-icons, CC0
MAIL = "M2 4h20a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H2a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2zm10 9.2L2.6 6.6v1.9L12 15.1l9.4-6.6V6.6z"
SOCIAL = [("mail", "Email: defiupmail@gmail.com", "mailto:defiupmail@gmail.com"), ("telegram", "Telegram", "https://t.me/defiupchannel"),
    ("x", "X", "https://x.com/DefiUpX"), ("instagram", "Instagram", "https://www.instagram.com/defiup/"), ("youtube", "YouTube", "https://www.youtube.com/@defiup"),
    ("substack", "Substack", "https://defiup.substack.com"), ("tradingview", "TradingView", "https://www.tradingview.com/u/defiup/"),
    ("coinmarketcap", "CoinMarketCap", "https://coinmarketcap.com/community/profile/defiup/")]
def social():
    return '<div class="soc">' + "".join(f'<a class="i-{k}" href="{u}" title="{n}" aria-label="{n}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{MAIL if k == "mail" else ICONS[k]["path"]}"/></svg></a>' for k, n, u in SOCIAL) + '</div>'

def layout(title, desc, body, depth, active, og="assets/img/w51_thumb.jpg", url=""):
    p = "../" * depth
    nav = "".join(f'<a href="{p}{h}" class="{"on" if n == active else ""}">{n}</a>' for n, h in NAV)
    return f"""<!DOCTYPE html>
<html lang="en" data-build="{BUILD}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H.escape(title)}</title><meta name="description" content="{H.escape(desc)}">
<meta property="og:title" content="{H.escape(title)}"><meta property="og:description" content="{H.escape(desc)}">
<meta property="og:image" content="{SITE}/{og}"><meta property="og:url" content="{SITE}/{url}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{p}assets/favicon.png"><link rel="stylesheet" href="{p}assets/site.css?v={VER}"></head>
<body>
<div class="ticker"><div class="wrap" id="tick"><span><b>DefiUp Research</b>ETH options · DeFi · On-chain data</span></div></div>
<header class="top"><div class="wrap">
<a class="logo" href="{p}"><span class="chip"><img src="{p}assets/icon.png" alt="DefiUp"></span><span>DefiUp<small>RESEARCH</small></span></a>
<nav class="main">{nav}</nav>
<a class="cta" href="https://t.me/defiupchannel">Daily brief on Telegram</a>
<button class="burger" aria-label="Menu">&#9776;</button>
</div></header>
{body}
<footer class="site"><div class="wrap"><div class="cols">
<div><a class="logo" href="{p}"><span class="chip"><img src="{p}assets/icon.png" alt=""></span><span>DefiUp<small>RESEARCH</small></span></a>
<p style="margin-top:14px;max-width:360px">Data-checked research on ETH options, DeFi and on-chain flows. Every number carries its source.</p></div>
<div><h4>Explore</h4><a href="{p}daily/">Daily notes</a><a href="{p}reports/">Weekly reports</a><a href="{p}research/">Research notes</a><a href="{p}track-record/">Track record</a><a href="{p}about/">About</a></div>
<div><h4>Contact</h4>{social()}</div>
</div><div class="legal">© 2026 DefiUp Research. Analysis, not investment advice. Nothing on this site is an offer or a recommendation to buy or sell any asset.</div></div></footer>
<script src="{p}assets/site.js?v={VER}"></script></body></html>"""

def write(rel, text):
    f = ROOT / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding="utf-8")

# ---------- W51 article built from the same content as the PDF ----------
SECTIONS = []
def cls(c):
    c = c.strip()
    return "pos" if c.startswith("+") else "neg" if c.startswith(("−", "-")) else ""
def tbl(head, rows, left=1):
    h = "".join(f'<th class="{"v" if i >= left else ""}">{c}</th>' for i, c in enumerate(head))
    out = f"<table><tr>{h}</tr>"
    for r in rows:
        out += "<tr>" + "".join(f'<td class="{"v " + cls(c) if i >= left else ""}">{c}</td>' for i, c in enumerate(r)) + "</tr>"
    return out + "</table>"
def take(t): return f'<div class="take"><div class="t">TAKEAWAY</div><div class="b">{t}</div></div>'
def svg(name):
    s = (ROOT / "assets/charts" / name).read_text().split("?>", 1)[-1]
    s = re.sub(r"<!DOCTYPE[^>]*>", "", s)
    s = re.sub(r'width="[\d.]+pt" height="[\d.]+pt"', 'width="100%"', s, count=1)
    return s
def img(name): return f"../../assets/charts/{name}"
def page(n, sec, h1, body, src):
    sid = re.sub(r"[^a-z0-9]+", "-", sec.lower()).strip("-")
    body = body.replace('<div class="chart">', '<figure>').replace('</svg></div>', '</svg></figure>')
    body = re.sub(r'<img class="img" src="([^"]+)">', r'<figure><img src="\1" alt=""></figure>', body)
    SECTIONS.append((sid, sec, h1, body, src))
exec((ROOT / "tools/w51_content.py").read_text(encoding="utf-8"))

VIDEOS = json.loads((pathlib.Path(__file__).resolve().parent / "videos.json").read_text(encoding="utf-8"))
def vbox(rel):
    """the report's own video (tools/videos.json): one click to YouTube"""
    v = VIDEOS.get(rel)
    if not v: return ""
    up = "../" * rel.strip("/").count("/") + "../"
    return f'''<a class="vbox" id="video" href="{v["url"]}" target="_blank" rel="noopener"><span class="vimg"><img src="{up}{v["img"]}" alt=""><span class="vplay"></span></span><span class="vtxt"><b>{H.escape(v["title"])}</b><span class="disc">{H.escape(v["note"])}</span><span class="btn">Watch on YouTube</span></span></a>'''
UPDATES = json.loads((pathlib.Path(__file__).resolve().parent / "updates.json").read_text(encoding="utf-8"))
def ubox(rel):
    """a dated correction at the top of a published page (tools/updates.json); the page itself is never rewritten"""
    return f'<div class="take" id="correction"><div class="t">CORRECTION · {H.escape(UPDATES[rel]["date"].upper())}</div><div class="b">{H.escape(UPDATES[rel]["text"])}</div></div>' if rel in UPDATES else ""
def vlink(rel): return f'<a class="btn ghost2" href="{VIDEOS[rel]["url"]}" target="_blank" rel="noopener">Watch the video</a>' if rel in VIDEOS else ""
def w51():
    toc = "".join(f'<a href="#{s[0]}">{s[1]}</a>' for s in SECTIONS)
    secs = "".join(f'<section id="{sid}"><div class="sec">{sec}</div><h2>{h1}</h2>{body}<div class="srcs">Sources: {src}</div></section>' for sid, sec, h1, body, src in SECTIONS)
    body = f"""<div class="ahero"><img src="../../assets/img/w51_hero.jpg" alt="">
<div class="wrap"><span class="tag">Weekly Report · Week 51/2026</span>
<h1>ETH climbed out of the storm. The fuel is partly borrowed.</h1>
<p class="sub">Ether gained 5.9% while Bitcoin lost 1.4%, after a panic low on 16 December. ETF money came back to ETH, but leverage rebuilt faster than US spot demand, and option buyers are paying up for downside protection.</p>
<div class="byline"><img src="https://github.com/defiup.png" alt=""><span><b>Mahdi Eskandari</b> · 20 December 2026 · 12 min read</span></div></div></div>
<div class="wrap alayout"><aside class="toc"><h4>Contents</h4>{toc}<div class="dl"><a class="btn" href="../DefiUp_Weekly_Report_W51_2026.pdf">Download PDF</a>{vlink("reports/2026-w51/")}</div></aside>
<article>
{ubox("reports/2026-w51/")}{vbox("reports/2026-w51/")}
<div class="keys"><h3>Key takeaways</h3><ul>
<li>ETH/BTC rose 7.5%, from 0.03083 to 0.03313 (Coinbase, Monday to Saturday close).</li>
<li>ETH spot ETFs took in $47.7M, their first weekly inflow in 12 weeks; BTC ETFs lost $902.4M (Farside Investors).</li>
<li>ETH perp open interest rose 7.8% in 7 days to 6.19M ETH, a 1-year z-score of +3.3: part of the rebound was built on borrowed money.</li>
<li>Put skew is near its highest since late 2022, in our 7-year rebuild of ETH implied volatility from 16.8 million Deribit trades.</li>
</ul></div>
{secs}
<div class="dlbox"><div><b>The full 11-page report</b><div class="disc">Charts, tables and sources, as a PDF.</div></div><a class="btn" href="../DefiUp_Weekly_Report_W51_2026.pdf">Download PDF</a></div>
<div class="share">Share: <a href="https://x.com/intent/tweet?url={SITE}/reports/2026-w51/&text=ETH%20climbed%20out%20of%20the%20storm.%20The%20fuel%20is%20partly%20borrowed.">X</a><a href="https://t.me/share/url?url={SITE}/reports/2026-w51/">Telegram</a></div>
<p class="disc">Analysis, not investment advice. Figures as of the times stated in each section.</p>
</article></div>"""
    write("reports/2026-w51/index.html", layout("ETH climbed out of the storm. The fuel is partly borrowed. | DefiUp Weekly Report W51/2026",
        "ETH gained 5.9% while Bitcoin lost 1.4%. ETF money returned to ETH, leverage rebuilt and put skew is near its highest since late 2022.", body, 2, "Weekly Reports", url="reports/2026-w51/"))

# ---------- research note 15 Dec ----------
def skew():
    figs = [
        ("The setup: a forced-selling day, not a capitulation", "Price fell hard, but positioning did not reset: open interest measured in ETH kept rising through the drop. That matters for how the options market is pricing the next move.", 2),
        ("Skew: puts are bid, upside calls are ignored", "The 30-day 25-delta risk reversal stood at −13.7 vol points, the 4th percentile of its history. 10-delta puts carried a +28 vol premium over at-the-money (96th percentile), while far upside calls sat at the 1st percentile.", 3),
        ("Where the premium sits: 25-delta puts against calls by tenor", "Selling a 25-delta put paid a premium at the 99th percentile of its own history at both 14 and 60 days. The front end of the curve is where fear was concentrated; by 6 months puts were back near normal.", 4),
        ("What the chain implies: odds of ETH below key levels", "Risk-neutral odds of ETH below $1,242 were 17% by the 25 December expiry, 32% by 29 January and 39% by 26 March. These are the price of insurance, not a forecast: they overstate the real-world probability when fear is this elevated.", 5),
        ("Dealer gamma: short, so moves may get amplified", "Under the standard assumption that clients buy puts and sell calls, dealer gamma was about −$4.1M per 1% move, turning neutral near $1,476. Dealer books are not observable, so this is a map, not a fact.", 6),
        ("How I read it, and what would change my mind", "Rich put premium on top of unflushed leverage is a fragile mix, not a bottom signal. What would change the view: open interest falling in coin terms, the risk reversal back above its 25th percentile, and ETF inflows for several days in a row.", 7),
    ]
    toc = "".join(f'<a href="#s{i}">{t}</a>' for i, (t, _, _) in enumerate(figs, 1))
    secs = "".join(f'<section id="s{i}"><div class="sec">Part {i} of 6</div><h2>{t}</h2><p>{d}</p><figure><img src="../../assets/img/skew1215_p{pg}.jpg" alt="{H.escape(t)}" loading="lazy"><figcaption>Slide {pg} of 7 of the original note.</figcaption></figure></section>' for i, (t, d, pg) in enumerate(figs, 1))
    body = f"""<div class="ahero"><img src="../../assets/img/skew1215_hero.jpg" alt="">
<div class="wrap"><span class="tag">Research note · ETH options</span>
<h1>ETH crash insurance is priced near its historical extreme</h1>
<p class="sub">What Deribit's ETH options said after a $660M liquidation day: skew, put premium by tenor, risk-neutral odds and dealer gamma, and what would change the picture.</p>
<div class="byline"><img src="https://github.com/defiup.png" alt=""><span><b>Mahdi Eskandari</b> · 15 December 2026 · 6 min read</span></div></div></div>
<div class="wrap alayout"><aside class="toc"><h4>Contents</h4>{toc}<div class="dl"><a class="btn" href="../DefiUp_ETH_Options_Skew_2026-12-15.pdf">Download PDF</a></div></aside>
<article>
<div class="keys"><h3>Key takeaways</h3><ul>
<li>ETH fell 5.6% to about $1,385 as more than $660M of leverage was liquidated across crypto in 24 hours.</li>
<li>Short-dated downside protection was priced near its historical extreme, while far upside calls were near the cheapest in their history (1st percentile).</li>
<li>ETH perp open interest in coin terms was up 6.5% since 2 December: the price flushed, but the leverage did not.</li>
</ul></div>
{secs}
<div class="dlbox"><div><b>The original 7-slide note</b><div class="disc">Every number with its source, as a PDF.</div></div><a class="btn" href="../DefiUp_ETH_Options_Skew_2026-12-15.pdf">Download PDF</a></div>
<p class="disc">Sources: Deribit order book and option chain (15 Dec 2026), CoinGlass, CoinGecko, BLS, exchange APIs; DefiUp reconstruction of Deribit trades since 2019. Analysis, not investment advice.</p>
</article></div>"""
    write("research/2026-12-15-eth-crash-insurance/index.html", layout("ETH crash insurance is priced near its historical extreme | DefiUp Research",
        "Deribit ETH options after a $660M liquidation day: skew at the 4th percentile, put premium at the 99th percentile, risk-neutral odds and dealer gamma.", body, 2, "Research", og="assets/img/skew1215_thumb.jpg", url="research/2026-12-15-eth-crash-insurance/"))

# ---------- daily notes ----------
SIGN = re.compile(r'(?<![\w.])([+−]\$?\d[\d,.]*(?:%|M|B|K)?)')
def colour(t):
    t = H.escape(t)
    return SIGN.sub(lambda m: f'<span class="{"pos" if m.group(1)[0] == "+" else "neg"}">{m.group(1)}</span>', t)
def _load(folder):
    return [json.loads(f.read_text(encoding="utf-8")) for f in (ROOT / "tools" / folder).glob("*.json")]
DAILY = [(j["date"], j["title"], j["dek"], j["lang"]) for j in sorted(_load("daily"), key=lambda j: j["date"], reverse=True)]
def ddate(d):
    import datetime
    return datetime.date.fromisoformat(d).strftime("%A, %-d %B %Y")
def sdate(d):
    import datetime
    return datetime.date.fromisoformat(d).strftime("%-d %b %Y")

def parse_daily(text):
    out, toc, lead = [], [], ""
    for blk in text.strip().split("\n\n"):
        L = [x.strip() for x in blk.strip().split("\n") if x.strip()]
        if not L or L[0].startswith("📊") or L[0].startswith("Analysis, not"):
            continue
        if L[0].startswith("⚡"):
            lead = f'<p class="lead">{colour(L[0][1:].strip())}</p>' + "".join(f'<p class="meta">{colour(x)}</p>' for x in L[1:])
            continue
        if L[0].startswith("Bottom line:"):
            out.append(take(colour(" ".join(L)[len("Bottom line:"):].strip()))); continue
        first = L[0]
        if not first[0].isascii():
            head = first[1:].strip()
            if ":" in head and len(L) == 1 or head.startswith(("Key ETH levels", "This week", "Ahead", "Next")):
                k, _, v = head.partition(":")
                body_lines, h2 = [v.strip()] + L[1:], k.strip()
            else:
                body_lines, h2 = L[1:], head
            sid = re.sub(r"[^a-z0-9]+", "-", h2.lower()).strip("-")[:40]
            toc.append((sid, re.sub(r"\s*\(.*$", "", h2)))
            rows, rest, lis = [], [], []
            for x in body_lines:
                m = re.match(r"^(Dec \d+|Week|\d+ days):\s*([^|]+)\|\s*(.+)$", x)
                if m: rows.append([m.group(1), m.group(2).strip(), m.group(3).strip()])
                elif x.startswith("•"): lis.append(colour(x[1:].strip()))
                elif " | " in x and h2.startswith("Key"): rest.append("<ul class='lv'>" + "".join(f"<li>{colour(y)}</li>" for y in x.split(" | ")) + "</ul>")
                else: rest.append(f"<p>{colour(x)}</p>")
            html_ = ""
            if rows: html_ += tbl(["Day", "BTC ETFs ($M)", "ETH ETFs ($M)"], rows)
            if lis: html_ += "<ul>" + "".join(f"<li>{x}</li>" for x in lis) + "</ul>"
            html_ += "".join(rest)
            out.append(f'<section id="{sid}"><h2>{H.escape(h2)}</h2>{html_}</section>')
        else:
            out.append("".join(f"<p>{colour(x)}</p>" for x in L))
    return lead, out, toc

DAILY_CARDS = []
def daily():
    for i, (d, title, dek, lang) in enumerate(DAILY):
        k = d[5:7] + d[8:10]
        lead, secs, toc = parse_daily((ROOT / f"tools/daily/{d}.txt").read_text(encoding="utf-8"))
        rel = f"daily/{d}/"
        slides = sorted((ROOT / "assets/img/daily").glob(f"{k}_s*.jpg"))
        gal = ""
        if slides:
            gal = '<section id="slides"><h2>The day in slides</h2><div class="gal">' + "".join(
                f'<a href="../../assets/img/daily/{f.name}"><img src="../../assets/img/daily/{f.name}" alt="Slide {j}" loading="lazy"></a>' for j, f in enumerate(slides, 1)) + "</div></section>"
            toc.append(("slides", "Slides"))
        note = '<p class="disc">First published in Persian on the DefiUp Telegram channel; English translation of the same note.</p>' if lang == "fa" else ""
        newer = DAILY[i - 1] if i > 0 else None
        older = DAILY[i + 1] if i + 1 < len(DAILY) else None
        pn = '<div class="pn">' + (f'<a href="../{older[0]}/">← {sdate(older[0])}: {H.escape(older[1])}</a>' if older else "<span></span>") + \
             (f'<a href="../{newer[0]}/">{sdate(newer[0])}: {H.escape(newer[1])} →</a>' if newer else "<span></span>") + "</div>"
        tochtml = "".join(f'<a href="#{a}">{b}</a>' for a, b in toc)
        body = f"""<div class="ahero"><img src="../../assets/img/daily/{k}_hero.jpg" alt="">
<div class="wrap"><span class="tag">Daily note · {ddate(d)}</span>
<h1>{H.escape(title)}</h1>
<p class="sub">{H.escape(dek)}</p>
<div class="byline"><img src="https://github.com/defiup.png" alt=""><span><b>Mahdi Eskandari</b> · {sdate(d)} · 4 min read</span></div></div></div>
<div class="wrap alayout"><aside class="toc"><h4>In this note</h4>{tochtml}<div class="dl"><a class="btn" href="../">All daily notes</a></div></aside>
<article>{lead}{"".join(secs)}{gal}{note}
<div class="share">Share: <a href="https://x.com/intent/tweet?url={SITE}/{rel}&text={H.escape(title)}">X</a><a href="https://t.me/share/url?url={SITE}/{rel}">Telegram</a></div>
{pn}
<p class="disc">Every figure carries its source and time. Analysis, not investment advice.</p>
</article></div>"""
        write(rel + "index.html", layout(f"{title} | DefiUp Daily {sdate(d)}", dek, body, 2, "Daily Notes", og=f"assets/img/daily/{k}_thumb.jpg", url=rel))
        DAILY_CARDS.append((rel, f"assets/img/daily/{k}_thumb.jpg", f"Daily note · {sdate(d)}", title, dek, ddate(d)))

# ---------- documents (research notes and reports published as slide PDFs) ----------
DOCJ = sorted(_load("docs"), key=lambda j: j["iso"], reverse=True)
DOCS = [(j["rel"], j["key"], j["tag"], j["title"], j["dek"], j["date"], "../" + j["pdf"], j["read"], j["summary"], j["points"], j["sources"]) for j in DOCJ]
def docs():
    for rel, k, tag, title, dek, date, pdf, read, paras, keys, srcs in DOCS:
        pages = sorted((ROOT / "assets/img/docs").glob(f"{k}_p-*.jpg"), key=lambda f: int(f.stem.split("-")[-1]))
        n = len(pages)
        hero = f"{k}_hero.jpg" if (ROOT / f"assets/img/docs/{k}_hero.jpg").exists() else "evprem1223_hero.jpg"   # never the cover page: its title would show behind ours
        figs = "".join(f'<figure><img src="../../assets/img/docs/{f.name}" alt="Page {j} of {n}" loading="lazy"><figcaption>Page {j} of {n}</figcaption></figure>' for j, f in enumerate(pages, 1))
        active = "Research" if rel.startswith("research") else "Weekly Reports"
        body = f"""<div class="ahero"><img src="../../assets/img/docs/{hero}" alt="">
<div class="wrap"><span class="tag">{tag}</span>
<h1>{H.escape(title)}</h1>
<p class="sub">{H.escape(dek)}</p>
<div class="byline"><img src="https://github.com/defiup.png" alt=""><span><b>Mahdi Eskandari</b> · {date} · {read}</span></div></div></div>
<div class="wrap alayout"><aside class="toc"><h4>Contents</h4><a href="#summary">Summary</a><a href="#points">Key points</a><a href="#pages">The full note ({n} pages)</a><div class="dl"><a class="btn" href="{pdf}">Download PDF</a>{vlink(rel)}</div></aside>
<article>
{ubox(rel)}{vbox(rel)}
<section id="summary"><h2>Summary</h2>{"".join(f"<p>{colour(x)}</p>" for x in paras)}</section>
<div class="keys" id="points"><h3>Key points</h3><ul>{"".join(f"<li>{colour(x)}</li>" for x in keys)}</ul></div>
<section id="pages"><h2>The full note</h2>{figs}</section>
<div class="dlbox"><div><b>The original {n}-page note</b><div class="disc">Every number with its source, as a PDF.</div></div><a class="btn" href="{pdf}">Download PDF</a></div>
<p class="disc">Sources: {srcs} Analysis, not investment advice.</p>
</article></div>"""
        write(rel + "index.html", layout(f"{title} | DefiUp Research", dek, body, 2, active, og=f"assets/img/docs/{k}_thumb.jpg", url=rel))

def dcard(rel, k, tag, title, dek, date, read):
    return (rel, f"assets/img/docs/{k}_thumb.jpg", tag, title, dek, f"{date} · {read}")

W51 = {"iso": "2026-12-20", "rel": "reports/2026-w51/", "thumb": "assets/img/w51_thumb.jpg", "hero": "assets/img/w51_hero.jpg", "tag": "Weekly Report · W51", "title": "ETH climbed out of the storm. The fuel is partly borrowed.",
       "short": "ETF money came back to ETH, but leverage rebuilt faster than US spot demand, and put skew is near its highest since late 2022.",
       "long": "Ether gained 5.9% while Bitcoin lost 1.4%. ETF money came back to ETH, but leverage rebuilt faster than US spot demand, and option buyers are paying up for downside protection.", "meta": "20 Dec 2026 · 12 min read"}
SKEW = {"iso": "2026-12-15", "rel": "research/2026-12-15-eth-crash-insurance/", "thumb": "assets/img/skew1215_thumb.jpg", "tag": "Research · ETH options", "title": "ETH crash insurance is priced near its historical extreme",
        "short": "Skew at the 4th percentile, put premium at the 99th, and leverage that did not flush.", "meta": "15 Dec 2026 · 6 min read"}
def _doc_item(j):
    hero = f"assets/img/docs/{j['key']}_hero.jpg"
    return {"iso": j["iso"], "rel": j["rel"], "thumb": f"assets/img/docs/{j['key']}_thumb.jpg", "hero": hero if (ROOT / hero).exists() else "assets/img/docs/" + sorted((ROOT / "assets/img/docs").glob(f"{j['key']}_p-*.jpg"), key=lambda f: int(f.stem.split("-")[-1]))[0].name,
            "tag": j["tag"], "title": j["title"], "short": j["dek"], "long": j["dek"], "meta": f"{j['date']} · {j['read']}"}
REP_ITEMS = sorted([W51] + [_doc_item(j) for j in DOCJ if j["kind"] == "report"], key=lambda x: x["iso"], reverse=True)
RES_ITEMS = sorted([SKEW] + [_doc_item(j) for j in DOCJ if j["kind"] == "research"], key=lambda x: x["iso"], reverse=True)
def _card(x): return (x["rel"], x["thumb"], x["tag"], x["title"], x["short"], x["meta"])
REPORTS = [_card(x) for x in REP_ITEMS]
RESEARCH = [_card(x) for x in RES_ITEMS]

METHOD = [("reports/2026-w51/#06-method", "assets/charts/iv_chart_atm30_dvol.png", "Method · Volatility", "Seven years of ETH implied volatility, rebuilt from 16.8 million trades", "How we fitted a daily smile from every Deribit ETH option trade since 2019, and how it checks against DVOL.", "Part of Weekly Report W51")]

def card(c, p):
    href, th, tag, t, d, m = c
    return f'<a class="card" href="{p}{href}"><div class="th"><img src="{p}{th}" alt="" loading="lazy"></div><div class="bd"><span class="tag dark">{tag}</span><h3>{t}</h3><p>{d}</p><div class="mt">{m}{" · ▶ video" if href in VIDEOS else ""}</div></div></a>'

def listing(rel, title, intro, items, active):
    body = f'<div class="pagehead"><div class="wrap"><span class="tag">DefiUp Research</span><h1>{title}</h1><p>{intro}</p></div></div><div class="wrap"><div class="cards" style="margin-top:30px">{"".join(card(c, "../") for c in items)}</div></div>'
    write(rel + "index.html", layout(f"{title} | DefiUp Research", intro, body, 1, active, url=rel))

# ---------- track record ----------
FJ = json.loads((ROOT / "tools/forecasts.json").read_text(encoding="utf-8"))
EVID = {f["id"]: f.get("evidence", "") for f in FJ}
F = [(f["id"], f["logged"], f["statement"], f["date"], f["p"], f["outcome"]) for f in FJ]
def fdate(t):
    import datetime
    d, m = t.split()
    return datetime.date(2027 if m == "Jan" else 2026, {"Dec": 12, "Jan": 1}[m], int(d))
def track():
    import datetime
    today = datetime.datetime.now(datetime.timezone.utc).date()
    scored = [f for f in F if f[5] is not None]
    brier = sum((f[4] - f[5]) ** 2 for f in scored) / len(scored)
    hits = sum(1 for f in scored if (f[4] >= .5) == (f[5] == 1))
    upcoming = sorted([f for f in F if f[5] is None and fdate(f[3]) >= today], key=lambda f: (fdate(f[3]), -f[4]))
    pending = sorted([f for f in F if f[5] is None and fdate(f[3]) < today], key=lambda f: fdate(f[3]), reverse=True)
    done = sorted(scored, key=lambda f: (fdate(f[3]), f[0]), reverse=True)
    def when(f):
        n = (fdate(f[3]) - today).days
        return "today" if n == 0 else "tomorrow" if n == 1 else f"in {n} days"
    def row(f, mode):
        fid, lg, st, hz, pr, oc = f
        if mode == "up":
            b = f'<span class="badge b-open">Resolves {when(f)}</span>'
        elif mode == "pend":
            b = '<span class="badge b-open">Being scored</span>'
        else:
            b = '<span class="badge b-yes">Happened</span>' if oc == 1 else '<span class="badge b-no">Did not happen</span>'
        right = "" if oc is None else ("right" if (pr >= .5) == (oc == 1) else "wrong")
        br = "–" if oc is None else f"{(pr - oc) ** 2:.3f}"
        return f'<tr data-o="{"" if oc is None else oc}"><td class="c"><b>{hz}</b></td><td class="c">{st}<br><span class="disc">{fid} · logged {lg}{(" · " + H.escape(EVID[fid])) if oc is not None and EVID.get(fid) else ""}</span></td><td class="v"><b>{int(round(pr*100))}%</b></td><td>{b}</td><td class="v">{br}</td></tr>'
    head = '<tr><th>Date</th><th>Forecast</th><th class="v">Probability</th><th>Outcome</th><th class="v">Brier</th></tr>'
    def table(fs, mode, tid=""):
        return f'<table class="tr" {tid}>{head}{"".join(row(f, mode) for f in fs)}</table>'
    nh = sum(1 for f in done if f[5] == 1)
    pend_html = f'<div class="sechead"><h2>Awaiting the result</h2><span class="disc">Date passed; scored in the next weekly report</span></div>{table(pending, "pend")}' if pending else ""
    body = f"""<div class="pagehead"><div class="wrap"><span class="tag">Accountability</span><h1>Track record</h1>
<p>Every forecast is written down with a probability before the outcome is known, then scored when its date passes. The misses stay on the page.</p></div></div>
<div class="wrap" style="max-width:1080px">
<div class="stats"><div class="stat"><b>{len(upcoming)}</b><span>open forecasts still to resolve</span></div><div class="stat"><b>{len(scored)}</b><span>scored so far, of {len(F)} logged since 6 Dec 2026</span></div>
<div class="stat"><b>{hits} of {len(scored)}</b><span>scored calls on the right side of 50%</span></div><div class="stat"><b>{brier:.3f}</b><span>mean Brier score (0 is perfect, 0.25 equals a coin flip)</span></div></div>
<div class="sechead"><h2>Coming up</h2><span class="disc">Soonest first. Each one is on the record before the outcome.</span></div>
{table(upcoming, "up")}
{pend_html}
<div class="sechead"><h2>Scored</h2><div class="filt"><button class="on" data-f="">All ({len(done)})</button><button data-f="1">Happened ({nh})</button><button data-f="0">Did not happen ({len(done) - nh})</button></div></div>
{table(done, "done", 'id="scored"')}
<p class="disc" style="margin:18px 0 0">How to read it: the probability is how likely we said the event was. The Brier score is (probability − outcome)², averaged over scored forecasts: a call made at 20% that happens costs 0.64; a call at 93% that happens costs 0.005. Early numbers rest on few forecasts and will move. Forecasts about our own positions are kept private and are not listed. Forecasts written before this site opened on 21 Dec 2026 come from our internal ledger. Correction, 27 Dec 2026: nine W51 forecasts showed the day they were uploaded (20 Dec) as their log date; they now show the day they were written (15 to 19 Dec). Probabilities and outcomes did not change. Last updated {today.strftime("%-d %b %Y")}.</p>
<script>document.querySelectorAll('.filt button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.filt button').forEach(x=>x.classList.remove('on'));b.classList.add('on');document.querySelectorAll('#scored tr[data-o]').forEach(r=>r.style.display=(!b.dataset.f||r.dataset.o===b.dataset.f)?'':'none')}})</script>
</div>"""
    write("track-record/index.html", layout("Track record | DefiUp Research", "Every DefiUp forecast with its probability, its outcome and its Brier score, misses included.", body, 1, "Track Record", url="track-record/"))
    return brier, len(scored), hits

def about(nscored):
    """company page (user, 2026-12-25): what DefiUp does; the founder is only a small photo, name and title at the very end; no CV on the site"""
    body = f"""<div class="pagehead"><div class="wrap"><span class="tag">About DefiUp</span><h1>Crypto research you can check</h1><p>DefiUp is an independent research publisher for Ethereum and Bitcoin. We follow options and volatility, DeFi, on-chain data, ETF flows and the global economy, and we name the source behind every number.</p></div></div>
<div class="wrap about">
<div class="stats">
<div class="stat"><b>7 days</b><span>a week: six daily notes and one weekly report</span></div>
<div class="stat"><b>16.8M</b><span>Deribit option trades behind our 7-year history of ETH implied volatility</span></div>
<div class="stat"><b>{len(F)}</b><span>forecasts logged with a probability since 6 December 2026</span></div>
<div class="stat"><b>{nscored}</b><span>of them already scored in public, misses included</span></div>
</div>
<div class="intro">
<p class="big">A lot of market commentary is hard to check. Charts travel without a source, missed forecasts quietly disappear, and options data is rarely explained in plain words.</p>
<p>DefiUp was started to do this work in the open. We begin with primary data, say what it shows and where it falls short, and keep our forecasts on a <a href="../track-record/">public record</a>. We write for investors, traders and analysts, and for readers who are still learning. You do not need a background in options to follow a DefiUp note.</p>
</div>
<div class="sechead"><h2>What we cover</h2><a href="../research/">All research →</a></div>
<div class="method">
<div class="card"><h3>Options and volatility</h3><p>Implied and realized volatility, skew, open interest and expiries on Deribit, read against a 7-year history we rebuilt trade by trade.</p></div>
<div class="card"><h3>DeFi on Ethereum</h3><p>What it costs to borrow on Aave, what staking pays, and how deep the main Uniswap pools are.</p></div>
<div class="card"><h3>On-chain data</h3><p>Supply, realized price and holder behaviour, from sources such as CryptoQuant and Coin Metrics.</p></div>
<div class="card"><h3>ETF flows</h3><p>Money moving in and out of the US spot Bitcoin and Ether funds, from Farside Investors, always tied to its trading day.</p></div>
<div class="card"><h3>Global macro</h3><p>Central banks, the dollar, and government bond yields in the US, Japan and China, and what they mean for crypto.</p></div>
<div class="card"><h3>Risk education</h3><p>Our series <i>Options Risk, Explained</i> takes one idea at a time and shows it with real market data. <a href="../research/2026-12-19-eth-options-iv-vs-hv/">Start with No. 1</a>.</p></div>
</div>
<div class="sechead"><h2>Our standards</h2><a href="../track-record/">Track record →</a></div>
<div class="std">
<div><span class="n">01</span><h3>Primary sources first</h3><p>We go to the source itself wherever we can: exchanges for prices, central banks for policy, Farside Investors for ETF flows. A number we cannot check is left out.</p></div>
<div><span class="n">02</span><h3>Outside claims, tested</h3><p>Before we repeat an analysis from another research firm, we test it against independent data and say whether it holds.</p></div>
<div><span class="n">03</span><h3>Forecasts on the record</h3><p>Each forecast gets a probability before the outcome is known and a score afterwards. The misses stay on the page.</p></div>
<div><span class="n">04</span><h3>Corrections in the open</h3><p>Published notes are not rewritten. If a figure turns out to be wrong, a dated correction goes at the top, <a href="../reports/2026-w51/#correction">as in our W51 report</a>.</p></div>
<div><span class="n">05</span><h3>AI use, declared</h3><p>AI tools help us with data work, drafting, cover art and the voice in our videos. Every figure is checked against its source before it is published.</p></div>
<div><span class="n">06</span><h3>Analysis, not advice</h3><p>We do not give buy or sell signals and we never promise returns. Disclosure: DefiUp's founder trades crypto markets himself.</p></div>
</div>
<div class="sechead" id="schedule"><h2>What we publish, and when</h2></div>
<table><tr><th>When</th><th>What</th></tr>
<tr><td>Monday to Saturday</td><td><a href="../daily/">Daily note</a>: ETH and BTC prices, the news that moved the market, ETF flows, options and leverage, DeFi rates and macro.</td></tr>
<tr><td>Wednesday</td><td><a href="../research/">Research note</a>, rotating between <i>Options Risk, Explained</i>, the <i>On-chain check</i> and the <i>Macro note</i>. Extra notes appear when a result is strong enough to publish.</td></tr>
<tr><td>Sunday</td><td><a href="../reports/">Weekly report</a>, with new forecasts for the week ahead, a video version on <a href="https://www.youtube.com/@defiup">YouTube</a> and a one-page volatility letter on <a href="https://defiup.substack.com">Substack</a>.</td></tr>
<tr><td>Last Sunday of the month</td><td>The weekly report is also the monthly review, with the month's forecast scorecard.</td></tr></table>
<div class="join"><div><h3>Get in touch</h3><p>Questions, corrections, data and collaboration are all welcome.</p></div>
{social()}</div>
<div class="founder"><img src="https://github.com/defiup.png" alt="Mahdi Eskandari" width="104" height="104"><div><b>Mahdi Eskandari</b><span>Founder &amp; Head of Research</span></div></div>
</div>"""
    write("about/index.html", layout("About DefiUp | Independent crypto research", "DefiUp is an independent research publisher for Ethereum and Bitcoin: options and volatility, DeFi, on-chain data, ETF flows and macro, with a public track record.", body, 1, "About", url="about/"))

def home(brier, nscored, hits):
    FT = REP_ITEMS[0]
    side = "".join(f'<a class="it" href="{c[0]}"><span class="tag dark">{c[2]}</span><b>{c[3]}</b><span>{c[5]}</span></a>' for c in DAILY_CARDS[:2] + RESEARCH[:2]) + \
        '<a class="it" href="track-record/"><span class="tag dark">Track record</span><b>Every forecast, scored, misses included</b><span>Updated weekly</span></a>'
    body = f"""<div class="wrap">
<div class="hero">
<div class="feature"><img src="{FT["hero"]}" alt=""><div class="in"><span class="tag">{FT["tag"]}</span>
<h1>{H.escape(FT["title"])}</h1>
<p>{H.escape(FT["long"])}</p>
<span class="btn">Read the report</span></div><a class="stretch" href="{FT["rel"]}" aria-label="Read the report"></a></div>
<div class="side"><h3>Latest</h3>{side}</div>
</div>
<div class="stats">
<div class="stat"><b>16.8M</b><span>Deribit option trades behind our 7-year ETH implied-vol history</span></div>
<div class="stat"><b>0.989</b><span>correlation of that rebuild with Deribit's DVOL index</span></div>
<div class="stat"><b>{len(F)}</b><span>forecasts logged with a probability, scored in public</span></div>
<div class="stat"><b>Daily</b><span>ETH and BTC market brief, every number with its source</span></div>
</div>
<div class="sechead"><h2>Daily notes</h2><a href="daily/">All daily notes →</a></div>
<div class="cards">{"".join(card(c, "") for c in DAILY_CARDS[:6])}</div>
<div class="sechead"><h2>Research and weekly reports</h2><a href="research/">All research →</a></div>
<div class="cards">{"".join(card(c, "") for c in RESEARCH[:3] + REPORTS[1:2] + RESEARCH[3:4] + METHOD[:6 - len(RESEARCH[:3] + REPORTS[1:2] + RESEARCH[3:4])])}</div>
<div class="sechead"><h2>How the work is done</h2></div>
<div class="method">
<div class="card"><span class="n">01</span><h3>Sourced numbers</h3><p>Every figure names its source and time: exchange data, Farside Investors for ETF flows, CryptoQuant, Coin Metrics, Deribit, central-bank statements. If it cannot be checked, it is left out.</p></div>
<div class="card"><span class="n">02</span><h3>Outside claims, tested</h3><p>Analyses from Glassnode, CryptoQuant, Santiment and others are tested against independent data and graded, and open calls are re-judged every week.</p></div>
<div class="card"><span class="n">03</span><h3>Calls on the record</h3><p>Forecasts are logged with a probability before the outcome is known and scored afterwards. <a href="track-record/">See the track record</a>.</p></div>
</div>
<div class="join"><div><h3>Get the daily brief</h3><p>ETH and BTC every day: price, ETF flows, options, DeFi rates and macro, with sources.</p></div>
{social()}</div>
</div>"""
    write("index.html", layout("DefiUp Research | ETH options, DeFi and on-chain research",
        "Data-checked research on ETH options, DeFi and on-chain flows: weekly reports, research notes and a public track record.", body, 0, "Home"))

w51(); skew(); daily(); docs()
listing("daily/", "Daily notes", "Monday to Saturday: ETH and BTC price, the news that moved the market, ETF flows, options and leverage, Ethereum DeFi rates and global macro, every number with its source.", DAILY_CARDS, "Daily Notes")
listing("reports/", "Weekly reports", "Every Sunday: the week in ETH and BTC, ETF flows, volatility and skew, leverage, on-chain and macro, with the levels and signals for the week ahead. The last Sunday of each month doubles as the monthly review.", REPORTS, "Weekly Reports")
listing("research/", "Research", "Every Wednesday, rotating between Options Risk, Explained, On-chain checks and the Macro note, plus extra notes when the data produces a strong result.", RESEARCH, "Research")
b, n, h = track(); about(n); home(b, n, h)
print("built", round(b, 4), n, h)
import subprocess, sys
if subprocess.run([sys.executable, str(ROOT / "tools/check_site.py")]).returncode: sys.exit("build stopped: fix the site check first")
