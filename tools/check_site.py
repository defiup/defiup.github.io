# Pre-publish check for the DefiUp site. Run from the repo root after the build:
#   python3 tools/check_site.py        (build_site.py runs it automatically; any FAIL stops the push)
import pathlib, re, json, hashlib, sys, datetime, html
ROOT = pathlib.Path(__file__).resolve().parent.parent
fails = []

# 1. Daily notes: the text on the site must be byte-identical to the gated post text it was copied from.
for j in sorted((ROOT / "tools/daily").glob("*.json")):
    meta = json.loads(j.read_text(encoding="utf-8"))
    txt = j.with_suffix(".txt")
    if not txt.exists():
        fails.append(f"daily {meta['date']}: text file missing"); continue
    if hashlib.sha256(txt.read_bytes()).hexdigest() != meta.get("source_sha256"):
        fails.append(f"daily {meta['date']}: text differs from the gated post (sha mismatch)")
    if not (ROOT / f"daily/{meta['date']}/index.html").exists() or not j.with_suffix('.py').exists():
        fails.append(f"daily {meta['date']}: page not built")

# 2. Privacy: nothing about the robot, paper robots, the fund, own engines or trades; no LinkedIn.
BAN = [r"\brobot", r"paper[- ]?(trad|robot|ledger)", r"sub-?account", r"\b(our|my|defiup) fund\b", r"linkedin",
       r"\bP14\b", r"zone_put", r"value_call", r"pilot_st", r"covered_call", r"api[ _-]?key", r"start live", r"\benzyme\b",
       r"our (position|trade|book)s?\b", r"my (position|trade)s?\b"]
for f in ROOT.rglob("*.html"):
    if ".git" in f.parts: continue
    t = f.read_text(encoding="utf-8")
    t = re.sub(r"<script.*?</script>", " ", t, flags=re.S)
    text = html.unescape(re.sub(r"<[^>]+>", " ", t))
    for b in BAN:
        for m in re.finditer(b, text, flags=re.I):
            ctx = text[max(0, m.start() - 50): m.end() + 50].replace("\n", " ")
            if "kept private" in ctx: continue   # the track-record privacy note is allowed
            fails.append(f"{f.relative_to(ROOT)}: banned term '{m.group(0)}' … {ctx.strip()}")

# 2b. No CV on the site (user, 2026-12-25): no file, no link.
if (ROOT / "cv").exists() or list(ROOT.rglob("*_CV*.pdf")): fails.append("a CV file is in the site; the user removed it on 2026-12-25")
for f in ROOT.rglob("*.html"):
    if ".git" not in f.parts and re.search(r'href="[^"]*(cv/|_CV)[^"]*"', f.read_text(encoding="utf-8")): fails.append(f"{f.relative_to(ROOT)}: link to a CV")

# 3. Every local link and image must exist.
for f in ROOT.rglob("*.html"):
    if ".git" in f.parts: continue
    for u in re.findall(r'(?:href|src)="([^"]+)"', f.read_text(encoding="utf-8")):
        if re.match(r"(https?:|mailto:|#|javascript:|data:)", u): continue
        path = u.split("#")[0].split("?")[0]
        if not path: continue
        tgt = (f.parent / path).resolve()
        if tgt.is_dir(): tgt = tgt / "index.html"
        if not tgt.exists():
            fails.append(f"{f.relative_to(ROOT)}: broken link {u}")

# 4. Forecasts: valid probabilities, outcomes only after the date has passed.
today = datetime.datetime.now(datetime.timezone.utc).date()
for rel, v in json.loads((ROOT / "tools/videos.json").read_text(encoding="utf-8")).items():   # report videos
    page = ROOT / rel / "index.html"
    if not page.exists(): fails.append(f"video: no page {rel}")
    elif v["url"] not in page.read_text(encoding="utf-8"): fails.append(f"video: link missing on {rel}")
    if not re.fullmatch(r"https://(youtu\.be/|www\.youtube\.com/watch\?v=)[\w-]{11}", v["url"]): fails.append(f"video: bad link {v['url']}")
    if not (ROOT / v["img"]).exists(): fails.append(f"video: no image {v['img']}")
for fc in json.loads((ROOT / "tools/forecasts.json").read_text(encoding="utf-8")):
    d, mth = fc["date"].split()
    when = datetime.date(2027 if mth == "Jan" else 2026, {"Dec": 12, "Jan": 1}[mth], int(d))
    ld, lm = fc["logged"].split()
    if datetime.date(2027 if lm == "Jan" else 2026, {"Dec": 12, "Jan": 1}[lm], int(ld)) > when: fails.append(f"forecast {fc['id']}: logged after its own date")
    if not 0 < fc["p"] < 1: fails.append(f"forecast {fc['id']}: probability {fc['p']} out of range")
    if fc["outcome"] not in (0, 1, None): fails.append(f"forecast {fc['id']}: bad outcome")
    if fc["outcome"] is not None and when > today: fails.append(f"forecast {fc['id']}: scored before its date")
    if fc["outcome"] is not None and not fc.get("evidence"):
        fails.append(f"forecast {fc['id']}: scored without an evidence note (source and value)")

# 5. One structure for every article (user, 2026-12-27): weekly, research, daily. No slide or page pictures inside an article, only a PDF button.
sys.path.insert(0, str(ROOT / "tools")); from article import all_of
MIN = {"weekly": 8, "research": 5, "daily": 8}
for kind in MIN:
    A = all_of(kind); folder = A[0][0]["folder"]; lst = (ROOT / folder / "index.html").read_text(encoding="utf-8")
    for d in (ROOT / folder).iterdir():
        if d.is_dir() and f"{folder}/{d.name}/" not in {m["rel"] for m, _ in A}: fails.append(f"{folder}/{d.name}: page without a content file")
    for m, S in A:
        t = (ROOT / m["rel"] / "index.html").read_text(encoding="utf-8"); a = t.find('<article class="std-article">'); art = t[a:t.find("</article>")]
        if a < 0: fails.append(f"{m['rel']}: not built from the common template"); continue
        if m["rel"] not in lst: fails.append(f"{m['rel']}: missing from its list page")
        if art.count("<div") != art.count("</div>"): fails.append(f"{m['rel']}: unbalanced blocks, the layout breaks")
        n = art.count("<section id=")
        if n < MIN[kind] or art.count('class="srcs"') != n or "Key takeaways" not in art or 'class="dlbox"' not in art: fails.append(f"{m['rel']}: structure differs from the common one")
        for u in re.findall(r'<img src="([^"]+)"', art):
            if "assets/charts/" not in u and 'class="vimg"' not in art: fails.append(f"{m['rel']}: picture that is not a chart: {u}")
# 6. Daily notes: every number on the page stands in the gated post text, with the same sign.
num = re.compile(r"([+−]?)[$]?(\d[\d,]*(?:\.\d+)?)")
for m, S in all_of("daily"):
    txt = (ROOT / f"tools/daily/{m['key']}.txt").read_text(encoding="utf-8"); have = {}
    for g, v in num.findall(txt): have.setdefault(v.strip(","), set()).add(g)
    page = " | ".join(m["keys"] + [m["title"], m["dek"]] + [s[2] + " | " + re.sub(r"<svg.*?</svg>", " ", s[3], flags=re.S) + " | " + s[4] for s in S])
    page = html.unescape(re.sub(r"<[^>]+>", " | ", page))
    for x in num.finditer(page):
        g, v = x.group(1), x.group(2).strip(",")
        if v not in have: fails.append(f"daily {m['key']}: number {g}{v} is not in the post text … {page[max(0, x.start() - 40):x.end() + 20]}")
        elif g and g not in have[v] and "" not in have[v]: fails.append(f"daily {m['key']}: sign of {g}{v} differs from the post text")

build = (ROOT / "version.txt").read_text().strip()
for f in ROOT.rglob("index.html"):
    if f'data-build="{build}"' not in f.read_text(encoding="utf-8"): fails.append(f"{f.relative_to(ROOT)}: not from this build")

if fails:
    print("SITE CHECK FAILED:"); [print(" -", x) for x in fails]; sys.exit(1)
print("site check passed")
