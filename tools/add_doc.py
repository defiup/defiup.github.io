# Add a weekly report or a research note (published as a slide PDF) to the site.
#   python3 tools/add_doc.py --spec spec.json --pdf <file.pdf> [--hero <cover image without text>]
# spec.json fields: rel (e.g. "reports/2026-w52/" or "research/2026-12-23-options-explained-2/"), key (short id, e.g. "w52"),
#   kind ("report" or "research"), iso ("2026-12-27"), tag, title, dek, date ("27 December 2026"), read ("10 min read"),
#   summary [paragraphs], points [bullets], sources ("A, B, C.").
# Weekly reports: tag "Weekly Report · W52"; the last Sunday of a month uses tag "Weekly Report · W52 (Monthly: December)".
import argparse, pathlib, shutil, json, subprocess, glob
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser(); ap.add_argument("--spec", required=True); ap.add_argument("--pdf", required=True); ap.add_argument("--hero")
a = ap.parse_args()
j = json.loads(pathlib.Path(a.spec).read_text(encoding="utf-8"))
if j.get("kind") == "report": raise SystemExit("Weekly reports are not added here. Write tools/weekly/<key>.py (copy the last week), draw the charts into assets/charts/<key>/, run tools/weekly_pdf.py <key>, then build_site.py.")
need = ["rel", "key", "kind", "iso", "tag", "title", "dek", "date", "read", "summary", "points", "sources"]
miss = [x for x in need if not j.get(x)]
if miss: raise SystemExit(f"spec is missing: {miss}")
folder = "reports" if j["kind"] == "report" else "research"
pdf = pathlib.Path(a.pdf); shutil.copyfile(pdf, ROOT / folder / pdf.name); j["pdf"] = pdf.name
out = ROOT / "assets/img/docs"; out.mkdir(parents=True, exist_ok=True)
for old in out.glob(f"{j['key']}_p-*.jpg"): old.unlink()
subprocess.run(["pdftoppm", "-r", "150", "-jpeg", "-jpegopt", "quality=80", str(pdf), str(out / f"{j['key']}_p")], check=True)
first = sorted(out.glob(f"{j['key']}_p-*.jpg"), key=lambda f: int(f.stem.split("-")[-1]))[0]
if a.hero:
    im = Image.open(a.hero).convert("RGB"); w, h = im.size; hh = int(w * 0.62); top = min(max(0, int(h * 0.55) - hh // 2), h - hh)
    band = im.crop((0, top, w, top + hh))
    band.resize((1400, int(1400 * hh / w))).save(out / f"{j['key']}_hero.jpg", quality=82)
    band.resize((640, int(640 * hh / w))).save(out / f"{j['key']}_thumb.jpg", quality=80)
else:
    im = Image.open(first); w, h = im.size
    im.crop((0, 0, w, int(w * 0.62))).resize((640, int(640 * 0.62))).save(out / f"{j['key']}_thumb.jpg", quality=80)
(ROOT / f"tools/docs/{j['key']}.json").write_text(json.dumps(j, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{j['kind']} {j['key']} added: {len(list(out.glob(j['key'] + '_p-*.jpg')))} pages")
