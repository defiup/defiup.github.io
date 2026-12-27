# PDF of a weekly report from its content file:  python3 tools/weekly_pdf.py w53 [out.pdf]
# Needs Chrome and playwright. Writes reports/<META pdf> unless an output path is given, and prints the free space of each page.
import sys, re, json, base64, pathlib, html as H
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from weekly_lib import load
m, S = load(sys.argv[1]); out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "reports" / m["pdf"]
b64 = lambda f: f"data:image/png;base64," + base64.b64encode(pathlib.Path(f).read_bytes()).decode()
CSS = (ROOT / "tools/weekly/pdf.css").read_text(encoding="utf-8"); T = f"Weekly Report · {m['week']}"; N = len(S) + 1
up = json.loads((ROOT / "tools/updates.json").read_text(encoding="utf-8")).get(f"reports/{m['iso'][:4]}-{m['key']}/") if m.get("note") else None
toc = "<br>".join(f"<b>{s[1][:2]}</b>{s[1][3:]}" for s in S)
P = [f"""<div class="page cover"><div class="chip"><img src="{b64(ROOT / 'tools/weekly/logo.png')}"></div><div class="cdate">{m['date']}</div>
<div class="kicker">DefiUp Research · {T}</div><div class="ctitle">{H.escape(m['title'])}</div><div class="csub">{H.escape(m['sub'])}</div>
<div class="rule"></div><div class="toc">{toc}</div>{f'<div class="corr"><b>Correction, {up["date"]}.</b> {H.escape(up["text"])}</div>' if up else ""}
<div class="cfoot"><span>Analysis, not trading advice</span><span class="sw">Swipe →</span></div></div>"""]
for i, (_, sec, h1, body, src) in enumerate(S, 2):
    body = re.sub(r"@CHARTS@/([^\"]+)", lambda x: b64(ROOT / "assets/charts" / x.group(1)), body)
    P.append(f"""<div class="page"><div class="hdr"><span><b>DEFIUP RESEARCH</b>&nbsp;&nbsp; {T}</span><span>{i} / {N}</span></div><div class="sec">{sec}</div><h1>{h1}</h1>{body}
<div class="foot"><div class="src">Sources: {src}</div><div class="row"><span>Analysis, not trading advice · {m['date']}</span><b>DefiUp</b></div></div></div>""")
doc = f"<!doctype html><html><head><meta charset='utf-8'><title>DefiUp {T}</title><style>{CSS}</style></head><body>{''.join(P)}</body></html>"
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"]); q = b.new_page(); q.set_content(doc); q.wait_for_timeout(500)
    r = q.evaluate("()=>[...document.querySelectorAll('.page')].map(d=>{const f=d.querySelector('.foot,.cfoot'),t=f.getBoundingClientRect().top;return Math.round(t-Math.max(...[...d.children].filter(c=>c!==f).map(c=>c.getBoundingClientRect().bottom)))})")
    print("free space per page:", r)
    if min(r) < 4: raise SystemExit("a page is too full: shorten its text")
    q.pdf(path=str(out), prefer_css_page_size=True, print_background=True); b.close()
print(out)
