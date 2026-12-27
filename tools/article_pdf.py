# PDF of an article from its content file:  python3 tools/article_pdf.py weekly w53 [out.pdf]   (or: research evprem1223, daily 2026-12-14)
# Needs Chrome and playwright. Writes <folder>/<META pdf> unless an output path is given, and prints the free space of each page.
import sys, re, json, base64, pathlib, html as H
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from article import load
m, S = load(sys.argv[1], sys.argv[2]); out = pathlib.Path(sys.argv[3]) if len(sys.argv) > 3 else ROOT / m["folder"] / m["pdf"]
b64 = lambda f: f"data:image/png;base64," + base64.b64encode(pathlib.Path(f).read_bytes()).decode()
CSS = (ROOT / "tools/template/pdf.css").read_text(encoding="utf-8"); T = f"{m['series']} · {m['week']}"
up = json.loads((ROOT / "tools/updates.json").read_text(encoding="utf-8")).get(m["rel"]) if m.get("note") else None
toc = "<br>".join(f"<b>{s[1][:2]}</b>{s[1][3:]}" for s in S)
P = [f"""<div class="page cover"><div class="chip"><img src="{b64(ROOT / 'tools/template/logo.png')}"></div><div class="cdate">{m['date']}</div>
<div class="kicker">DefiUp Research · {T}</div><div class="ctitle">{H.escape(m['title'])}</div><div class="csub">{H.escape(m['sub'])}</div>
<div class="rule"></div><div class="toc">{toc}</div>{f'<div class="corr"><b>Correction, {up["date"]}.</b> {H.escape(up["text"])}</div>' if up else ""}
<div class="cfoot"><span>Analysis, not trading advice</span><span class="sw">Swipe →</span></div></div>"""]
emb = lambda b: re.sub(r"@CHARTS@/([^\"]+)", lambda x: b64(ROOT / "assets/charts" / x.group(1)), b)
PACK = m["kind"] != "weekly"     # short sections share a page; a weekly report keeps one section per page
B = [f'<div class="block"><div class="sec">{sec}</div><h1>{h1}</h1>{emb(body)}{f"""<div class="src2">Sources: {src}</div>""" if PACK else ""}</div>' for _, sec, h1, body, src in S]
def book(groups):
    N = len(groups) + 1; out = list(P)
    for i, g in enumerate(groups, 2):
        src = "" if PACK else f'<div class="src">Sources: {S[g[0]][4]}</div>'
        out.append(f"""<div class="page"><div class="hdr"><span><b>DEFIUP RESEARCH</b>&nbsp;&nbsp; {T}</span><span>{i} / {N}</span></div>{"".join(B[x] for x in g)}
<div class="foot">{src}<div class="row"><span>Analysis, not trading advice · {m['date']}</span><b>DefiUp</b></div></div></div>""")
    return f"<!doctype html><html><head><meta charset='utf-8'><title>DefiUp {T}</title><style>{CSS}</style></head><body>{''.join(out)}</body></html>"
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"]); q = b.new_page(); G = [[i] for i in range(len(S))]; q.set_content(book(G)); q.wait_for_timeout(500)
    if PACK:
        hs = q.evaluate("()=>[...document.querySelectorAll('.block')].map(b=>b.getBoundingClientRect().height)"); room = 864 - 40 - 24 - 50; G, used = [], 1e9
        for i, h in enumerate(hs):
            if used + h + 14 > room: G.append([i]); used = h
            else: G[-1].append(i); used += h + 14
        q.set_content(book(G)); q.wait_for_timeout(500)
    r = q.evaluate("()=>[...document.querySelectorAll('.page')].map(d=>{const f=d.querySelector('.foot,.cfoot'),t=f.getBoundingClientRect().top;return Math.round(t-Math.max(...[...d.children].filter(c=>c!==f).map(c=>c.getBoundingClientRect().bottom)))})")
    print("free space per page:", r)
    if min(r) < 4: raise SystemExit("a page is too full: shorten its text")
    q.pdf(path=str(out), prefer_css_page_size=True, print_background=True); b.close()
print(out)
