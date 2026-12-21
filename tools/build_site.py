# DefiUp Research static site generator. Run from the repo root: python3 tools/build_site.py
import pathlib, re, html as H

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://defiup.github.io"
import hashlib
VER = hashlib.md5((ROOT / "assets/site.css").read_bytes() + (ROOT / "assets/site.js").read_bytes()).hexdigest()[:8]
NAV = [("Home", ""), ("Daily Notes", "daily/"), ("Weekly Reports", "reports/"), ("Research", "research/"), ("Track Record", "track-record/"), ("About", "about/")]

def layout(title, desc, body, depth, active, og="assets/img/w51_thumb.jpg", url=""):
    p = "../" * depth
    nav = "".join(f'<a href="{p}{h}" class="{"on" if n == active else ""}">{n}</a>' for n, h in NAV)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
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
<div><h4>Research</h4><a href="{p}daily/">Daily notes</a><a href="{p}reports/">Weekly reports</a><a href="{p}research/">Research notes</a><a href="{p}track-record/">Track record</a></div>
<div><h4>Follow</h4><a href="https://x.com/DefiUpX">X</a><a href="https://t.me/defiupchannel">Telegram</a><a href="https://www.instagram.com/defiup/">Instagram</a><a href="https://www.tradingview.com/u/defiup/">TradingView</a><a href="https://coinmarketcap.com/community/profile/defiup/">CoinMarketCap</a></div>
<div><h4>Contact</h4><a href="mailto:defiupmail@gmail.com">defiupmail@gmail.com</a><a href="{p}about/">About</a><a href="{p}cv/Mahdi_Eskandari_CV.pdf">CV (PDF)</a></div>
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

# ---------- daily notes ----------
SIGN = re.compile(r'(?<![\w.])([+−]\$?\d[\d,.]*(?:%|M|B|K)?)')
def colour(t):
    t = H.escape(t)
    return SIGN.sub(lambda m: f'<span class="{"pos" if m.group(1)[0] == "+" else "neg"}">{m.group(1)}</span>', t)
DAILY = [  # date, title, dek, original language
    ("2026-12-19", "ETH breaks out of its December box", "ETH reached $1,561 (+8.5% in 24h), above the $1,538 top of the range that had held since Dec 9, with stocks, the tokenisation story and ETF inflows behind it.", "en"),
    ("2026-12-18", "ETH pushes to the top of its range while BTC lags", "A 6.1% climb from $1,413 to $1,499, most of it at the US stock open. The Bank of Japan hiked without a yen shock; leverage is rising with price.", "en"),
    ("2026-12-17", "ETH −6.6%, then a full rebound", "ETH fell to $1,310.85, held its range floor and climbed back above $1,400. BTC ETFs bled for a fifth day while crash insurance stayed expensive.", "en"),
    ("2026-12-16", "Extreme fear: ETH sits on its $1,350 support", "ETH held up better than BTC, which slipped below $44K. Crash insurance at the 99th percentile, China's 10-year yield at a record low.", "fa"),
    ("2026-12-15", "$660M liquidated, but leverage was not flushed", "ETH fell 5.6% to $1,385. Open interest in coin terms rose through the drop, and core PPI came in at twice the forecast.", "fa"),
    ("2026-12-14", "Bitcoin ends a 9-week losing streak; Hormuz casts a shadow", "BTC closed the week up about 3%, ETH gained on BTC, and Circle minted a net $1.2B of USDC: the first sign of returning liquidity in a year.", "fa"),
]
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
DOCS = [  # rel, key, tag, title, dek, date, pdf, read, abstract paragraphs, key points, sources
    ("research/2026-12-19-eth-options-iv-vs-hv/", "ivhv1219", "Options Risk, Explained · No. 1", "Are ETH options cheap? One day says yes",
     "Implied against realized volatility, and why a single crash day can make options look cheap for a month.", "19 December 2026",
     "../DefiUp_Options_Risk_Explained_01_IV_vs_HV.pdf", "5 min read",
     ["Implied volatility (Deribit's DVOL) is what options charge for the next 30 days of movement. Realized volatility (HV30) is how much ETH actually moved over the last 30 days.",
      "On 19 December at 00:00 UTC, DVOL was 70.6 and 30-day realized volatility was 86.4: a ratio of 0.82, so options priced about 18% less movement than ETH had just delivered. Take out one session, the −14.8% day of 5 December, and realized volatility drops to 70.4, almost exactly where DVOL sits. The ratio goes to 1.00.",
      "Close-to-close volatility squares every return, so one crash day dominates the month. It also leaves the window on a fixed date: 5 December drops out on 4 January, and the −8.2% day of 21 November on 21 December. Unless new large moves arrive, the 'cheap options' signal fades on its own, with no change in option prices."],
     ["Match the horizon: 30-day implied against 30-day realized.", "Recompute realized volatility without the largest day.", "Mark the dates when big days leave the window.", "Check the calendar: US PCE and GDP on 23 December, Deribit's quarterly expiry on 25 December.", "Size so that being wrong is survivable."],
     "Deribit DVOL and Coinbase ETH-USD (TradingView feed), DefiUp calculations."),
    ("research/2026-12-18-weekly-macro-note-w51/", "macro1218", "Weekly Macro Note · W51", "Central banks split, stocks rallied, ETH outran BTC",
     "Three of the four big central banks hiked within ten days. Stocks rallied anyway, and ETH beat BTC over the week.", "18 December 2026",
     "../DefiUp_Weekly_Macro_Note_W51_2026-12-18.pdf", "4 min read",
     ["The Fed hiked on 9 December, the ECB by 0.25 to 2.75% on 17 December and the Bank of Japan by 0.25 to 1.50% on 18 December. The Bank of England held at 4.00%, but only by 5 votes to 4. The yen barely moved after the Bank of Japan (USD/JPY 161.0 to 161.3): no carry-trade unwind.",
      "Bond map: 10-year yields at 5.04% in the UK, 4.99% in the US, 2.66% in Japan and 1.49% in China, a record low. US bonds (AGG, total return) have now spent 76 months below their August 2020 peak.",
      "Risk appetite: on Thursday the S&P 500 rose 3.2%, the Nasdaq 4.1% and chip stocks 8.7%, and credit confirmed the move. In crypto, ETH gained 3.8% over 7 days while BTC lost 2.2%; Bitcoin ETFs lost $1.11B in 5 days but outflows were shrinking, and Ether ETFs took in $49M on 17 December."],
     ["Next week: US PCE and Q3 GDP on Wednesday 23 December, Deribit's quarterly expiry on Christmas Day, thin holiday liquidity.", "What I am watching: an ETH daily close above $1,510, and the US 10-year yield above 5%."],
     "Bank of England, ECB, FXStreet, CNBC, Eastmoney, Yahoo Finance, Zacks, Coinbase, Farside Investors."),
    ("research/2026-12-17-eth-supply-check/", "supply1217", "On-chain check · Ethereum", "Is ETH supply lining up to sell? Five on-chain checks",
     "One popular CryptoQuant claim, checked against a second data provider, plus three more supply checks.", "17 December 2026",
     "../DefiUp_ETH_Supply_Check_2026-12-17.pdf", "5 min read",
     ["The claim (CryptoQuant): about 1.2M ETH moved onto exchanges in 30 days. The check (Coin Metrics, independent data): +1.09M ETH net inflow over the same 30 days. Exchange balances bottomed at 14.84M on 16 November and are back at 15.93M, after a year-long drain from 17.9M. Verdict: confirmed by two providers.",
      "Day by day the providers disagree: on 5 December one shows −368K ETH and the other +50K. Exchange-wallet labels differ, so a single day can mislead. Trade the trend, not the day."],
     ["Staking exit queue: 1.52M ETH waiting to exit against 0.28M to enter (5.5 to 1), about a 27-day wait.", "Stablecoins on exchanges: down 20% in 90 days, twice as fast as all stablecoins on Ethereum (−10%).", "New issuance: +0.83% a year, small next to exchange flows.", "What would change the view: exchange balances back under 15M ETH, the exit queue under 2 to 1, and exchange stablecoins growing faster than the chain."],
     "CryptoQuant, Coin Metrics, DefiLlama, validatorqueue.com."),
    ("reports/2026-w50/", "w50", "Weekly Report · W50", "Fed priced in. Fear deflated. Leverage stayed.",
     "The Fed hiked, CPI came in on target, and ETH implied volatility still dropped 18 points in a week.", "13 December 2026",
     "../DefiUp_Weekly_Report_W50_2026.pdf", "8 min read",
     ["Price: ETH +3.5% to $1,474, BTC +3.1% to $47,942. The Fed-day high ($1,509) did not hold.",
      "Volatility: Deribit's ETH DVOL fell from 90.5 to 72.8. Options had priced a move of about 3.2% in ETH for CPI; the 6-hour move was about 0.7%. Event risk was over-priced.",
      "ETF flows (Farside Investors): BTC +$571M, the first inflow week after six weeks of outflows. ETH −$21.7M, an 11th straight outflow week, but the smallest of the streak."],
     ["Skew: crash insurance is still expensive. 10-delta puts near the 91st percentile of their range, upside calls near the 3rd.", "Leverage: ETH open interest only about 5% below its 30-day high and funding stayed positive. No flush yet.", "On-chain: ETH about 36% below CryptoQuant's realized price, and the Coinbase premium negative every day.", "Read: fear has deflated, but a bottom is not confirmed. That takes leverage clearing out and US spot demand coming back."],
     "TradingView, Coinbase, Deribit, Farside Investors, CryptoQuant, Coinalyze, Federal Reserve, BLS."),
]
def docs():
    for rel, k, tag, title, dek, date, pdf, read, paras, keys, srcs in DOCS:
        pages = sorted((ROOT / "assets/img/docs").glob(f"{k}_p-*.jpg"), key=lambda f: int(f.stem.split("-")[-1]))
        n = len(pages)
        figs = "".join(f'<figure><img src="../../assets/img/docs/{f.name}" alt="Page {j} of {n}" loading="lazy"><figcaption>Page {j} of {n}</figcaption></figure>' for j, f in enumerate(pages, 1))
        active = "Research" if rel.startswith("research") else "Weekly Reports"
        body = f"""<div class="ahero"><img src="../../assets/img/docs/{k}_p-1.jpg" alt="" style="object-position:center 20%">
<div class="wrap"><span class="tag">{tag}</span>
<h1>{H.escape(title)}</h1>
<p class="sub">{H.escape(dek)}</p>
<div class="byline"><img src="https://github.com/defiup.png" alt=""><span><b>Mahdi Eskandari</b> · {date} · {read}</span></div></div></div>
<div class="wrap alayout"><aside class="toc"><h4>Contents</h4><a href="#summary">Summary</a><a href="#points">Key points</a><a href="#pages">The full note ({n} pages)</a><div class="dl"><a class="btn" href="{pdf}">Download PDF</a></div></aside>
<article>
<section id="summary"><h2>Summary</h2>{"".join(f"<p>{colour(x)}</p>" for x in paras)}</section>
<div class="keys" id="points"><h3>Key points</h3><ul>{"".join(f"<li>{colour(x)}</li>" for x in keys)}</ul></div>
<section id="pages"><h2>The full note</h2>{figs}</section>
<div class="dlbox"><div><b>The original {n}-page note</b><div class="disc">Every number with its source, as a PDF.</div></div><a class="btn" href="{pdf}">Download PDF</a></div>
<p class="disc">Sources: {srcs} Analysis, not investment advice.</p>
</article></div>"""
        write(rel + "index.html", layout(f"{title} | DefiUp Research", dek, body, 2, active, og=f"assets/img/docs/{k}_thumb.jpg", url=rel))

def dcard(rel, k, tag, title, dek, date, read):
    return (rel, f"assets/img/docs/{k}_thumb.jpg", tag, title, dek, f"{date} · {read}")

REPORTS = [("reports/2026-w51/", "assets/img/w51_thumb.jpg", "Weekly Report · W51", "ETH climbed out of the storm. The fuel is partly borrowed.",
            "ETF money came back to ETH, but leverage rebuilt faster than US spot demand, and put skew is near its highest since late 2022.", "20 Dec 2026 · 12 min read")] + [dcard(*[d[i] for i in (0,1,2,3,4,5,7)]) for d in DOCS if d[0].startswith("reports")]
RESEARCH = [dcard(*[d[i] for i in (0,1,2,3,4,5,7)]) for d in DOCS if d[0].startswith("research")] + [("research/2026-12-15-eth-crash-insurance/", "assets/img/skew1215_thumb.jpg", "Research · ETH options", "ETH crash insurance is priced near its historical extreme",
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
        return f'<tr data-o="{"" if oc is None else oc}"><td class="c"><b>{hz}</b></td><td class="c">{st}<br><span class="disc">{fid} · logged {lg}</span></td><td class="v"><b>{int(round(pr*100))}%</b></td><td>{b}</td><td class="v">{br}</td></tr>'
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
<p class="disc" style="margin:18px 0 0">How to read it: the probability is how likely we said the event was. The Brier score is (probability − outcome)², averaged over scored forecasts: a call made at 20% that happens costs 0.64; a call at 93% that happens costs 0.005. Early numbers rest on few forecasts and will move. Forecasts about our own positions are kept private and are not listed. Last updated {today.strftime("%-d %b %Y")}.</p>
<script>document.querySelectorAll('.filt button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.filt button').forEach(x=>x.classList.remove('on'));b.classList.add('on');document.querySelectorAll('#scored tr[data-o]').forEach(r=>r.style.display=(!b.dataset.f||r.dataset.o===b.dataset.f)?'':'none')}})</script>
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
<p><b>Contact:</b> <a href="mailto:defiupmail@gmail.com">defiupmail@gmail.com</a> · <a href="https://x.com/DefiUpX">X</a> · <a href="https://t.me/defiupchannel">Telegram</a> · <a href="https://www.instagram.com/defiup/">Instagram</a> · <a href="https://www.tradingview.com/u/defiup/">TradingView</a> · <a href="https://coinmarketcap.com/community/profile/defiup/">CoinMarketCap</a> · <a href="https://github.com/defiup">GitHub</a></p>
</article></div></div>"""
    write("about/index.html", layout("About | DefiUp Research", "Mahdi Eskandari: crypto market research, ETH options, DeFi and on-chain analysis.", body, 1, "About", url="about/"))

def home(brier, nscored, hits):
    side = "".join(f'<a class="it" href="{c[0]}"><span class="tag dark">{c[2]}</span><b>{c[3]}</b><span>{c[5]}</span></a>' for c in DAILY_CARDS[:2] + RESEARCH[:2]) + \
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
<div class="sechead"><h2>Daily notes</h2><a href="daily/">All daily notes →</a></div>
<div class="cards">{"".join(card(c, "") for c in DAILY_CARDS[:6])}</div>
<div class="sechead"><h2>Research and weekly reports</h2><a href="research/">All research →</a></div>
<div class="cards">{"".join(card(c, "") for c in RESEARCH[:3] + REPORTS[1:2] + RESEARCH[3:4] + METHOD)}</div>
<div class="sechead"><h2>How the work is done</h2></div>
<div class="method">
<div class="card"><span class="n">01</span><h3>Sourced numbers</h3><p>Every figure names its source and time: exchange data, Farside Investors for ETF flows, CryptoQuant, Coin Metrics, Deribit, central-bank statements. If it cannot be checked, it is left out.</p></div>
<div class="card"><span class="n">02</span><h3>Outside claims, tested</h3><p>Analyses from Glassnode, CryptoQuant, Santiment and others are tested against independent data and graded, and open calls are re-judged every week.</p></div>
<div class="card"><span class="n">03</span><h3>Calls on the record</h3><p>Forecasts are logged with a probability before the outcome is known and scored afterwards. <a href="track-record/">See the track record</a>.</p></div>
</div>
<div class="join"><div><h3>Get the daily brief</h3><p>ETH and BTC every day: price, ETF flows, options, DeFi rates and macro, with sources.</p></div>
<div class="btns"><a class="btn" href="https://t.me/defiupchannel">Telegram</a><a class="btn ghost" href="https://www.instagram.com/defiup/">Instagram</a><a class="btn ghost" href="https://x.com/DefiUpX">X</a></div></div>
</div>"""
    write("index.html", layout("DefiUp Research | ETH options, DeFi and on-chain research",
        "Data-checked research on ETH options, DeFi and on-chain flows: weekly reports, research notes and a public track record.", body, 0, "Home"))

w51(); skew(); daily(); docs()
listing("daily/", "Daily notes", "Every day: ETH and BTC price, the news that moved the market, ETF flows, options and leverage, Ethereum DeFi rates and global macro, every number with its source.", DAILY_CARDS, "Daily Notes")
listing("reports/", "Weekly reports", "Every Sunday: the week in ETH and BTC, ETF flows, volatility and skew, leverage, on-chain and macro, with the levels and signals for the week ahead.", REPORTS, "Weekly Reports")
listing("research/", "Research", "Deeper studies of ETH options, volatility, DeFi lending and on-chain flows.", RESEARCH, "Research")
b, n, h = track(); about(); home(b, n, h)
print("built", round(b, 4), n, h)
