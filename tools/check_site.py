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
    if not (ROOT / f"daily/{meta['date']}/index.html").exists():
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

# 5. Weekly reports: every week has the same structure and is on the list page (user, 2026-12-27).
lst = (ROOT / "reports/index.html").read_text(encoding="utf-8")
for d in sorted((ROOT / "reports").glob("20*-w*")):
    t = (d / "index.html").read_text(encoding="utf-8"); art = t[t.find('<article class="weekly">'):t.find("</article>")]
    if '<article class="weekly">' not in t: fails.append(f"reports/{d.name}: not built from the weekly template"); continue
    if f"reports/{d.name}/" not in lst: fails.append(f"reports/{d.name}: missing from the list page")
    if art.count("<div") != art.count("</div>"): fails.append(f"reports/{d.name}: unbalanced blocks, the layout breaks")
    n = art.count("<section id=")
    if n < 8 or art.count('class="srcs"') != n or "Key takeaways" not in art or "Page 1 of" in art: fails.append(f"reports/{d.name}: structure differs from the other weeks")

build = (ROOT / "version.txt").read_text().strip()
for f in ROOT.rglob("index.html"):
    if f'data-build="{build}"' not in f.read_text(encoding="utf-8"): fails.append(f"{f.relative_to(ROOT)}: not from this build")
for j in (ROOT / "tools/docs").glob("*.json"):
    d = json.loads(j.read_text(encoding="utf-8")); lst = ROOT / ("reports" if d["kind"] == "report" else "research") / "index.html"
    if d["rel"] not in lst.read_text(encoding="utf-8"): fails.append(f"{d['key']}: missing from its list page")

if fails:
    print("SITE CHECK FAILED:"); [print(" -", x) for x in fails]; sys.exit(1)
print("site check passed")
