# DefiUp Research static site generator. Run from the repo root: python3 tools/build_site.py
import pathlib, re, html as H

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://defiup.github.io"
NAV = [("Home", ""), ("Weekly Reports", "reports/"), ("Research", "research/"), ("Track Record", "track-record/"), ("About", "about/")]

def layout(title, desc, body, depth, active, og="assets/img/w51_thumb.jpg", url=""):
    p = "../" * depth
    nav = "".join(f'<a href="{p}{h}" class="{"on" if n == active else ""}">{n}</a>' for n, h in NAV)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H.escape(title)}</title><meta name="description" content="{H.escape(desc)}">
<meta property="og:title" content="{H.escape(title)}"><meta property="og:description" content="{H.escape(desc)}">
<meta property="og:image" content="{SITE}/{og}"><meta property="og:url" content="{SITE}/{url}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{p}assets/favicon.png"><link rel="stylesheet" href="{p}assets/site.css"></head>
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
<div><h4>Research</h4><a href="{p}reports/">Weekly reports</a><a href="{p}research/">Research notes</a><a href="{p}track-record/">Track record</a></div>
<div><h4>Follow</h4><a href="https://x.com/DefiUpX">X</a><a href="https://t.me/defiupchannel">Telegram</a><a href="https://www.tradingview.com/u/defiup/">TradingView</a><a href="https://coinmarketcap.com/community/profile/defiup/">CoinMarketCap</a></div>
<div><h4>Contact</h4><a href="mailto:defiupmail@gmail.com">defiupmail@gmail.com</a><a href="{p}about/">About</a><a href="{p}cv/Mahdi_Eskandari_CV.pdf">CV (PDF)</a></div>
</div><div class="legal">© 2026 DefiUp Research. Analysis, not investment advice. Nothing on this site is an offer or a recommendation to buy or sell any asset.</div></div></footer>
<script src="{p}assets/site.js"></script></body></html>"""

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

def w51():
    toc = "".join(f'<a href="#{s[0]}">{s[1]}</a>' for s in SECTIONS)
    secs = "".join(f'<section id="{sid}"><div class="sec">{sec}</div><h2>{h1}</h2>{body}<div class="srcs">Sources: {src}</div></section>' for sid, sec, h1, body, src in SECTIONS)
    body = f"""<div class="ahero"><img src="../../assets/img/w51_hero.jpg" alt="">
<div class="wrap"><span class="tag">Weekly Report · Week 51/2026</span>
<h1>ETH climbed out of the storm. The fuel is partly borrowed.</h1>
<p class="sub">Ether gained 5.9% while Bitcoin lost 1.4%, after a panic low on 16 December. ETF money came back to ETH, but leverage rebuilt faster than US spot demand, and option buyers are paying up for downside protection.</p>
<div class="byline"><img src="https://github.com/defiup.png" alt=""><span><b>Mahdi Eskandari</b> · 20 December 2026 · 12 min read</span></div></div></div>
<div class="wrap alayout"><aside class="toc"><h4>Contents</h4>{toc}<div class="dl"><a class="btn" href="../DefiUp_Weekly_Report_W51_2026.pdf">Download PDF</a></div></aside>
<article>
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

REPORTS = [("reports/2026-w51/", "assets/img/w51_thumb.jpg", "Weekly Report · W51", "ETH climbed out of the storm. The fuel is partly borrowed.",
            "ETF money came back to ETH, but leverage rebuilt faster than US spot demand, and put skew is near its highest since late 2022.", "20 Dec 2026 · 12 min read")]
RESEARCH = [("research/2026-12-15-eth-crash-insurance/", "assets/img/skew1215_thumb.jpg", "Research · ETH options", "ETH crash insurance is priced near its historical extreme",
             "Skew at the 4th percentile, put premium at the 99th, and leverage that did not flush.", "15 Dec 2026 · 6 min read")]

METHOD = [("reports/2026-w51/#06-method", "assets/charts/iv_chart_atm30_dvol.png", "Method · Volatility", "Seven years of ETH implied volatility, rebuilt from 16.8 million trades", "How we fitted a daily smile from every Deribit ETH option trade since 2019, and how it checks against DVOL.", "Part of Weekly Report W51")]

def card(c, p):
    href, th, tag, t, d, m = c
    return f'<a class="card" href="{p}{href}"><div class="th"><img src="{p}{th}" alt="" loading="lazy"></div><div class="bd"><span class="tag dark">{tag}</span><h3>{t}</h3><p>{d}</p><div class="mt">{m}</div></div></a>'

def listing(rel, title, intro, items, active):
    body = f'<div class="pagehead"><div class="wrap"><span class="tag">DefiUp Research</span><h1>{title}</h1><p>{intro}</p></div></div><div class="wrap"><div class="cards" style="margin-top:30px">{"".join(card(c, "../") for c in items)}</div></div>'
    write(rel + "index.html", layout(f"{title} | DefiUp Research", intro, body, 1, active, url=rel))

# ---------- track record ----------
F = [  # id, logged, statement, horizon, p, outcome (1/0/None)
 ("F-2026-W49-1","6 Dec","At least one ETH daily close (00:00 UTC, Coinbase) below $1,242 by 13 Dec","13 Dec",0.30,0),
 ("F-2026-W49-2","6 Dec","At least one ETH daily close above $1,540 by 13 Dec","13 Dec",0.20,0),
 ("F-2026-W49-3","6 Dec","Deribit ETH index at or below $1,178.25 by 13 Dec","13 Dec",0.15,0),
 ("F-2026-W49-4","6 Dec","The Fed raises its rate by 0.25 points on 9 Dec","9 Dec",0.93,1),
 ("F-2026-W49-5","6 Dec","ETH moves at least 3.83% (either way) in the 24 hours after the FOMC decision","10 Dec",0.55,0),
 ("F-2026-W49-6","6 Dec","Weekly net flow into ETH spot ETFs (Farside, 7 to 11 Dec) is positive","11 Dec",0.10,0),
 ("F-2026-W49-8","6 Dec","ETH DVOL closes below 80 on 13 Dec","13 Dec",0.35,1),
 ("F-2026-11-1","6 Dec","At least one ETH daily close below $1,178 by 31 Dec","31 Dec",0.30,None),
 ("F-2026-11-2","6 Dec","ETH daily close on 31 Dec above $1,540","31 Dec",0.25,None),
 ("F-2026-11-3","6 Dec","The deleveraging flag (7-day open interest 10% below its 30-day high, funding ≤ 0) turns on at least one day by 31 Dec","31 Dec",0.35,None),
 ("F-2026-11-4","6 Dec","At least one of four recovery signals turns on by 3 Jan (weekly ETF inflow; 30-day stablecoin growth ≥ 0; 90-day DXY change < 0; Coinbase premium > 0 for 3 days)","3 Jan",0.35,None),
 ("F-2026-11-6","6 Dec","At least one BTC weekly close above $54,000 by 3 Jan","3 Jan",0.15,None),
 ("F-2026-W50-1","13 Dec","At least one ETH daily close below $1,400 by 20 Dec","20 Dec",0.30,1),
 ("F-2026-W50-2","13 Dec","At least one ETH daily close above $1,560 by 20 Dec","20 Dec",0.20,1),
 ("F-2026-W50-3","13 Dec","Deribit ETH index at or below $1,178.25 by 20 Dec","20 Dec",0.07,None),
 ("F-2026-W50-4","13 Dec","Weekly net flow into ETH spot ETFs (Farside, 14 to 18 Dec) is positive","18 Dec",0.30,1),
 ("F-2026-W50-5","13 Dec","ETH DVOL below 70 at the 23:00 UTC bar on 20 Dec","20 Dec",0.45,None),
 ("F-2026-W50-6","13 Dec","BTC weekly close (21 Dec 00:00 UTC) above $51,700","21 Dec",0.15,None),
 ("F-2026-W50-8","13 Dec","The deleveraging flag turns on at least one day by 20 Dec","20 Dec",0.12,None),
 ("F-2026-W50-9","13 Dec","The Coinbase premium is positive on at least one day by 20 Dec","20 Dec",0.25,None),
 ("F-2026-W51-1","20 Dec","The Bank of Japan raises its policy rate on 18 Dec","18 Dec",0.65,1),
 ("F-2026-W51-2","20 Dec","USD/JPY daily close on 18 Dec below 158.60 (2% under the 14 Dec close)","18 Dec",0.25,0),
 ("F-2026-W51-3","20 Dec","ETH daily close on 19 Dec below $1,314","19 Dec",0.28,0),
 ("F-2026-W51-4","20 Dec","7-day average ETH taker buy volume on Binance (CryptoQuant) below $4.5B in the reading for 21 Dec","21 Dec",0.85,None),
 ("F-2026-W51-5","20 Dec","The dollar index (DXY) does not close above 107 on any day through 31 Dec","31 Dec",0.60,None),
 ("F-2026-W51-6","20 Dec","The whale-ratio divergence between Coinbase and Binance does not survive to 22 Dec","23 Dec",0.60,None),
 ("F-2026-W51-7","20 Dec","Every BTC daily close from 18 to 24 Dec stays above $43,018","24 Dec",0.65,None),
 ("F-2026-W51-8","20 Dec","ETH open interest z-score (coin terms) falls below +2 by 24 Dec","24 Dec",0.35,None),
 ("F-2026-W51-9","20 Dec","ETH daily close on 22 Dec (Coin Metrics) above $1,500","22 Dec",0.60,None),
 ("F-2026-W51-10","20 Dec","ETH daily close on 21 Dec (00:00 UTC, Coinbase) above $1,538","21 Dec",0.65,None),
 ("F-2026-W51-11","20 Dec","Deribit settlement price of the 25 Dec quarterly expiry below $1,770","25 Dec",0.85,None),
 ("F-2026-W51-12","20 Dec","No BTC daily close below $41,000 from 20 to 27 Dec","27 Dec",0.80,None),
 ("F-2026-W52-1","20 Dec","At least one ETH daily close above $1,588.60 by 27 Dec","27 Dec",0.50,None),
 ("F-2026-W52-2","20 Dec","At least one ETH daily close below $1,450 by 27 Dec","27 Dec",0.30,None),
 ("F-2026-W52-3","20 Dec","Net flow into ETH spot ETFs (Farside) from 21 to 24 Dec is positive","24 Dec",0.55,None),
 ("F-2026-W52-4","20 Dec","ETH DVOL below 70 at the 23:00 UTC bar on 27 Dec","27 Dec",0.45,None),
 ("F-2026-W52-5","20 Dec","Binance ETH perp open interest below 2.8M ETH at the 23:00 UTC bar on 27 Dec","27 Dec",0.40,None),
]
def track():
    scored = [f for f in F if f[5] is not None]
    brier = sum((f[4] - f[5]) ** 2 for f in scored) / len(scored)
    hits = sum(1 for f in scored if (f[4] >= .5) == (f[5] == 1))
    rows = ""
    for fid, lg, st, hz, pr, oc in F:
        b = '<span class="badge b-open">Open</span>' if oc is None else ('<span class="badge b-yes">Happened</span>' if oc == 1 else '<span class="badge b-no">Did not happen</span>')
        br = "–" if oc is None else f"{(pr - oc) ** 2:.3f}"
        rows += f'<tr><td class="c"><b>{fid}</b><br><span class="disc">logged {lg}</span></td><td class="c">{st}</td><td class="c">{hz}</td><td class="v">{int(round(pr*100))}%</td><td>{b}</td><td class="v">{br}</td></tr>'
    body = f"""<div class="pagehead"><div class="wrap"><span class="tag">Accountability</span><h1>Track record</h1>
<p>Every forecast is written down with a probability before the outcome is known, then scored when its date passes. The misses stay on the page.</p></div></div>
<div class="wrap" style="max-width:1080px">
<div class="stats"><div class="stat"><b>{len(F)}</b><span>forecasts logged since 6 Dec 2026</span></div><div class="stat"><b>{len(scored)}</b><span>scored so far</span></div>
<div class="stat"><b>{brier:.3f}</b><span>mean Brier score (0 is perfect, 0.25 equals a coin flip)</span></div><div class="stat"><b>{hits} of {len(scored)}</b><span>scored calls on the right side of 50%</span></div></div>
<p class="disc" style="margin:14px 0 0">How to read it: the Brier score is (probability − outcome)², averaged. A call made at 20% that happens costs 0.64; a call at 93% that happens costs 0.005. Early numbers rest on few forecasts and will move. Forecasts about our own positions are kept private and are not listed. Last updated 21 Dec 2026; open forecasts are scored after their dates in the weekly report.</p>
<table class="tr"><tr><th>Forecast</th><th>Statement</th><th>Date</th><th class="v">Probability</th><th>Outcome</th><th class="v">Brier</th></tr>{rows}</table>
</div>"""
    write("track-record/index.html", layout("Track record | DefiUp Research", "Every DefiUp forecast with its probability, its outcome and its Brier score, misses included.", body, 1, "Track Record", url="track-record/"))
    return brier, len(scored), hits

def about():
    body = """<div class="pagehead"><div class="wrap"><span class="tag">About</span><h1>Mahdi Eskandari</h1><p>Founder of DefiUp Research. Independent researcher and trader in digital-asset markets since 2018.</p></div></div>
<div class="wrap" style="max-width:900px"><div class="alayout" style="grid-template-columns:200px 1fr">
<div><img src="https://github.com/defiup.png" alt="Mahdi Eskandari" style="width:200px;border-radius:14px;border:1px solid var(--line)"></div>
<article>
<p>I have worked in crypto markets for about eight years: spot and futures from 2018, DeFi from 2019 (staking, lending loops, liquid staking and liquidity provision on Aave, Lido and Uniswap), and ETH options on Deribit and Derive for about three years.</p>
<p>DefiUp is how I publish that work. Each day starts from primary data: exchange order books and option chains, ETF flows from Farside Investors, on-chain data from CryptoQuant and Coin Metrics, and central-bank statements. Analyses from Glassnode, CryptoQuant, Santiment and others are tested against independent data before I repeat them, and forecasts go on the <a href="../track-record/">track record</a> before the outcome is known.</p>
<p>The research uses Python and AI tools for data work and drafting, and every AI-produced figure is checked against the source before publication. The largest single project so far is a seven-year rebuild of ETH implied volatility from 16.8 million Deribit option trades.</p>
<p>Based in Famagusta, Northern Cyprus. Open to remote research roles in crypto: market research, options and volatility, DeFi risk and on-chain analysis.</p>
<div class="dlbox"><div><b>CV</b><div class="disc">One page, PDF.</div></div><a class="btn" href="../cv/Mahdi_Eskandari_CV.pdf">Download CV</a></div>
<p><b>Contact:</b> <a href="mailto:defiupmail@gmail.com">defiupmail@gmail.com</a> · <a href="https://x.com/DefiUpX">X</a> · <a href="https://t.me/defiupchannel">Telegram</a> · <a href="https://www.tradingview.com/u/defiup/">TradingView</a> · <a href="https://coinmarketcap.com/community/profile/defiup/">CoinMarketCap</a> · <a href="https://github.com/defiup">GitHub</a></p>
</article></div></div>"""
    write("about/index.html", layout("About | DefiUp Research", "Mahdi Eskandari: crypto market research, ETH options, DeFi and on-chain analysis.", body, 1, "About", url="about/"))

def home(brier, nscored, hits):
    side = "".join(f'<a class="it" href="{c[0]}"><span class="tag dark">{c[2]}</span><b>{c[3]}</b><span>{c[5]}</span></a>' for c in REPORTS + RESEARCH) + \
        '<a class="it" href="track-record/"><span class="tag dark">Track record</span><b>Every forecast, scored, misses included</b><span>Updated weekly</span></a>'
    body = f"""<div class="wrap">
<div class="hero">
<div class="feature"><img src="assets/img/w51_hero.jpg" alt=""><div class="in"><span class="tag">Weekly Report · Week 51/2026</span>
<h1>ETH climbed out of the storm. The fuel is partly borrowed.</h1>
<p>Ether gained 5.9% while Bitcoin lost 1.4%. ETF money came back to ETH, but leverage rebuilt faster than US spot demand, and option buyers are paying up for downside protection.</p>
<span class="btn">Read the report</span></div><a class="stretch" href="reports/2026-w51/" aria-label="Read the report"></a></div>
<div class="side"><h3>Latest</h3>{side}</div>
</div>
<div class="stats">
<div class="stat"><b>16.8M</b><span>Deribit option trades behind our 7-year ETH implied-vol history</span></div>
<div class="stat"><b>0.989</b><span>correlation of that rebuild with Deribit's DVOL index</span></div>
<div class="stat"><b>{len(F)}</b><span>forecasts logged with a probability, scored in public</span></div>
<div class="stat"><b>Daily</b><span>ETH and BTC market brief, every number with its source</span></div>
</div>
<div class="sechead"><h2>Latest research</h2><a href="research/">All research →</a></div>
<div class="cards">{"".join(card(c, "") for c in REPORTS + RESEARCH + METHOD)}</div>
<div class="sechead"><h2>How the work is done</h2></div>
<div class="method">
<div class="card"><span class="n">01</span><h3>Sourced numbers</h3><p>Every figure names its source and time: exchange data, Farside Investors for ETF flows, CryptoQuant, Coin Metrics, Deribit, central-bank statements. If it cannot be checked, it is left out.</p></div>
<div class="card"><span class="n">02</span><h3>Outside claims, tested</h3><p>Analyses from Glassnode, CryptoQuant, Santiment and others are tested against independent data and graded, and open calls are re-judged every week.</p></div>
<div class="card"><span class="n">03</span><h3>Calls on the record</h3><p>Forecasts are logged with a probability before the outcome is known and scored afterwards. <a href="track-record/">See the track record</a>.</p></div>
</div>
<div class="join"><div><h3>Get the daily brief</h3><p>ETH and BTC every day: price, ETF flows, options, DeFi rates and macro, with sources.</p></div>
<div class="btns"><a class="btn" href="https://t.me/defiupchannel">Telegram</a><a class="btn ghost" href="https://x.com/DefiUpX">Follow on X</a></div></div>
</div>"""
    write("index.html", layout("DefiUp Research | ETH options, DeFi and on-chain research",
        "Data-checked research on ETH options, DeFi and on-chain flows: weekly reports, research notes and a public track record.", body, 0, "Home"))

w51(); skew()
listing("reports/", "Weekly reports", "Every Sunday: the week in ETH and BTC, ETF flows, volatility and skew, leverage, on-chain and macro, with the levels and signals for the week ahead.", REPORTS, "Weekly Reports")
listing("research/", "Research", "Deeper studies of ETH options, volatility, DeFi lending and on-chain flows.", RESEARCH, "Research")
b, n, h = track(); about(); home(b, n, h)
print("built", round(b, 4), n, h)
