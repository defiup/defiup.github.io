# One template for every article on the site: weekly report, research note, daily note (user, 2026-12-27: one structure, no slide pictures).
# One article = one content file: tools/weekly/w53.py, tools/research/<key>.py, tools/daily/<YYYY-MM-DD>.py.
# The same file makes the web page (build_site.py) and the PDF (article_pdf.py); a daily note's PDF is that day's slides instead (add_daily.py).
# Content file: META = dict(...); then page(n, "01 Section name", "One-sentence finding.", body, "Sources") per section.
# Body = chart("w52/x.svg") + tbl(...) + "<p>..</p>" + two(...) + take("..."), in that order; the last section may end with closing("...").
# Daily files also have etf(), news(rows) and prices(); their numbers must all stand in the gated post text (check_site.py proves it).
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
NEED = ["key", "iso", "week", "tag", "title", "sub", "short", "date", "read", "keys", "pdf", "hero", "thumb"]
def cls(c):
    c = c.strip()
    return "pos" if c.startswith("+") else "neg" if c.startswith(("−", "-")) else ""
SIGN = re.compile(r"(?<![\w.])([+−]\$?\d[\d,.]*(?:%|M|B|K)?)")
def sgn(t):
    """colour every signed number inside a mixed text by its sign"""
    return SIGN.sub(lambda m: f'<span class="{"pos" if m.group(1)[0] == "+" else "neg"}">{m.group(1)}</span>', t)
def cell(c): return c if cls(c) and len(SIGN.findall(c)) < 2 else sgn(c)
def tbl(head, rows, left=1):
    out = '<div class="tw"><table><tr>' + "".join(f'<th class="{"v" if i >= left else ""}">{c}</th>' for i, c in enumerate(head)) + "</tr>"
    for r in rows:
        out += "<tr>" + "".join(f'<td class="{("v " + (cls(c) if cell(c) == c else "")).strip() if i >= left else ""}">{cell(c) if i >= left else c}</td>' for i, c in enumerate(r)) + "</tr>"
    return out + "</table></div>"
def take(t): return f'<div class="take"><div class="t">TAKEAWAY</div><div class="b">{t}</div></div>'
def two(a, x, b, y):
    li = lambda v: "".join(f"<li>{i}</li>" for i in v)
    return f'<div class="two"><div><h3>{a}</h3><ul>{li(x)}</ul></div><div><h3>{b}</h3><ul>{li(y)}</ul></div></div>'
def closing(t): return f'<div class="q">{t}</div>'
def chart(name):
    f = ROOT / "assets/charts" / name
    if f.suffix != ".svg": return f'<figure><img src="@CHARTS@/{name}" alt=""></figure>'
    s = f.read_text(encoding="utf-8").split("?>", 1)[-1]
    s = re.sub(r"<!DOCTYPE[^>]*>|<metadata>.*?</metadata>", "", s, flags=re.S).strip()
    s = re.sub(r'width="[\d.]+pt" height="[\d.]+pt"', 'width="100%"', s, count=1)
    k = re.sub(r"\W", "", name)     # ids of two charts on one page must not collide
    s = re.sub(r'\bid="([^"]+)"', rf'id="{k}-\1"', s); s = re.sub(r"url\(#", f"url(#{k}-", s); s = re.sub(r'href="#', f'href="#{k}-', s)
    return f"<figure>{s}</figure>"
NEED = {"weekly": NEED, "research": ["key", "iso", "series", "week", "tag", "slug", "title", "sub", "short", "date", "read", "keys", "pdf"], "daily": ["title", "dek", "keys"]}
def etf_rows(date):
    """the ETF rows of a day's gated text: [(label, btc, eth, note)]"""
    out = []
    for x in (ROOT / f"tools/daily/{date}.txt").read_text(encoding="utf-8").split("\n"):
        m = re.match(r"^(Dec \d+|Week|\d+ days):\s*([+−][\d,]+) \| ([+−][\d,]+)\s*(\(.*\))?$", x.strip())
        if m: out.append(m.groups()); continue
        m = re.match(r"^(?:Mon|Tue|Wed|Thu|Fri) (\d+) (Dec|Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov):\s*([+−][\d,]+) \| ([+−][\d,]+)$", x.strip())   # the posts write the weekday since 29 Dec 2026
        if m: out.append((f"{m[2]} {m[1]}", m[3], m[4], None))
    return out
def load(kind, key):
    S = []
    def page(n, sec, h1, body, src): S.append((re.sub(r"[^a-z0-9]+", "-", sec.lower()).strip("-"), sec, h1, body, src))
    def pair(n): return '<div class="cp">' + chart(f"daily/{key}/c_{n}_eth.svg") + chart(f"daily/{key}/c_{n}_btc.svg") + "</div>"   # side by side, stacked on a phone
    def etf():
        rows = [[(f"{a[4:]} Dec" if a.startswith("Dec") else "Week" if a == "Week" else f"Last {a}") + (f" {n}" if n else ""), b, c] for a, b, c, n in etf_rows(key)]
        return pair("etf") + tbl(["Trading day", "BTC ETFs, $M", "ETH ETFs, $M"], rows)
    def news(rows): return tbl(["Time (UTC)", "What happened", "Move after it"], rows, left=2)
    def prices(): return pair("price")
    g = dict(tbl=tbl, take=take, two=two, closing=closing, chart=chart, page=page, etf=etf, news=news, prices=prices)
    exec(compile((ROOT / f"tools/{kind}/{key}.py").read_text(encoding="utf-8"), f"{kind}/{key}.py", "exec"), g)
    m = g["META"]; miss = [x for x in NEED[kind] if not m.get(x)]
    if miss: raise SystemExit(f"{key}: META is missing {miss}")
    if kind == "weekly": m.update(rel=f"reports/{m['iso'][:4]}-{key}/", series="Weekly Report", folder="reports")
    if kind == "research": m.update(rel=f"research/{m['slug']}/", hero=f"assets/img/research/{key}_hero.jpg", thumb=f"assets/img/research/{key}_thumb.jpg", folder="research")
    if kind == "daily":
        import datetime
        d = datetime.date.fromisoformat(key); k = key[5:7] + key[8:10]
        m.update(key=key, iso=key, rel=f"daily/{key}/", series="Daily Note", week=d.strftime("%A, %-d %B %Y"), tag=f"Daily note · {d.strftime('%A, %-d %B %Y')}", sub=m["dek"], short=m["dek"], date=d.strftime("%-d %B %Y"),
                 hero=f"assets/img/daily/{k}_hero.jpg", thumb=f"assets/img/daily/{k}_thumb.jpg", pdf=f"DefiUp_Daily_{key}.pdf", folder="daily")
        m.setdefault("read", "5 min read")
    m["kind"] = kind
    for i, s in enumerate(S, 1):
        if not s[1].startswith(f"{i:02d} "): raise SystemExit(f"{key}: section {i} must start with '{i:02d} '")
        if 'class="take"' not in s[3] and 'class="q"' not in s[3]: raise SystemExit(f"{key}: section '{s[1]}' has no takeaway")
        if s[3].count("<div") != s[3].count("</div>"): raise SystemExit(f"{key}: section '{s[1]}' has unbalanced blocks")
    return m, S
def all_of(kind): return sorted((load(kind, f.stem) for f in (ROOT / "tools" / kind).glob("*.py")), key=lambda x: x[0]["iso"], reverse=True)
