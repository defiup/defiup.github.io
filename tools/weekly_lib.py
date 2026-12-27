# One template for every weekly report (user, 2026-12-27). A week = one content file, tools/weekly/<key>.py.
# The same file makes the web article (build_site.py) and the PDF (weekly_pdf.py), so all weeks look alike.
# Content file: META = {...}; then page(n, "01 Section name", "One-sentence finding.", body, "Sources") per section.
# Body = chart("w52/x.svg") + tbl(...) + "<p>..</p>" + two(...) + take("..."), in that order.
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
NEED = ["key", "iso", "week", "tag", "title", "sub", "short", "date", "read", "keys", "pdf", "hero", "thumb"]
def cls(c):
    c = c.strip()
    return "pos" if c.startswith("+") else "neg" if c.startswith(("−", "-")) else ""
def tbl(head, rows, left=1):
    out = "<table><tr>" + "".join(f'<th class="{"v" if i >= left else ""}">{c}</th>' for i, c in enumerate(head)) + "</tr>"
    for r in rows:
        out += "<tr>" + "".join(f'<td class="{("v " + cls(c)).strip() if i >= left else ""}">{c}</td>' for i, c in enumerate(r)) + "</tr>"
    return out + "</table>"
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
def load(key):
    S = []
    def page(n, sec, h1, body, src): S.append((re.sub(r"[^a-z0-9]+", "-", sec.lower()).strip("-"), sec, h1, body, src))
    g = dict(tbl=tbl, take=take, two=two, closing=closing, chart=chart, page=page)
    exec(compile((ROOT / f"tools/weekly/{key}.py").read_text(encoding="utf-8"), f"{key}.py", "exec"), g)
    m = g["META"]; miss = [x for x in NEED if not m.get(x)]
    if miss: raise SystemExit(f"{key}: META is missing {miss}")
    for i, s in enumerate(S, 1):
        if not s[1].startswith(f"{i:02d} "): raise SystemExit(f"{key}: section {i} must start with '{i:02d} '")
        if 'class="take"' not in s[3] and 'class="q"' not in s[3]: raise SystemExit(f"{key}: section '{s[1]}' has no takeaway")
        if s[3].count("<div") != s[3].count("</div>"): raise SystemExit(f"{key}: section '{s[1]}' has unbalanced blocks")
    return m, S
def weeks(): return sorted((load(f.stem) for f in (ROOT / "tools/weekly").glob("w*.py")), key=lambda x: x[0]["iso"], reverse=True)
