# Add one day's gated DefiUp post to the site as a daily note.
#   python3 tools/add_daily.py --day-dir <staged folder of C:\Users\Digikey\Pictures\DefiUp\YYYY-MM-DD> --date YYYY-MM-DD \
#       --title "<headline>" --dek "<one-sentence summary>" [--lang en]
# The folder must hold text_telegram.txt (already passed verify_post.py), cover_src_chatgpt.png (or 00_cover.jpg)
# and the slides 01_…jpg to 09_…jpg. The text is copied byte for byte and its hash recorded, so check_site.py
# can prove the site shows exactly the gated text.
import argparse, pathlib, shutil, hashlib, json
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser()
ap.add_argument("--day-dir", required=True); ap.add_argument("--date", required=True)
ap.add_argument("--title", required=True); ap.add_argument("--dek", required=True); ap.add_argument("--lang", default="en")
a = ap.parse_args()
src = pathlib.Path(a.day_dir); k = a.date[5:7] + a.date[8:10]
txt = src / "text_telegram.txt"
dst = ROOT / f"tools/daily/{a.date}.txt"
shutil.copyfile(txt, dst)
cover = src / "cover_src_chatgpt.png"
crop = None
if not cover.exists():
    cover = src / "00_cover.jpg"; crop = (0, 230, 1080, 1180)   # cut the branded title and footer away
im = Image.open(cover).convert("RGB")
if crop: im = im.crop(crop)
w, h = im.size; hh = int(w * 0.62); top = min(max(0, int(h * (0.5 if crop else 0.55)) - hh // 2), h - hh)
band = im.crop((0, top, w, top + hh))
out = ROOT / "assets/img/daily"; out.mkdir(parents=True, exist_ok=True)
band.resize((1400, int(1400 * hh / w))).save(out / f"{k}_hero.jpg", quality=82)
band.resize((640, int(640 * hh / w))).save(out / f"{k}_thumb.jpg", quality=80)
n = 0
if a.lang == "en":
    for f in sorted(src.glob("0[1-9]_*.jpg")):
        Image.open(f).convert("RGB").save(out / f"{k}_s{f.name[:2]}.jpg", quality=80); n += 1
meta = {"date": a.date, "title": a.title, "dek": a.dek, "lang": a.lang, "source_sha256": hashlib.sha256(dst.read_bytes()).hexdigest()}
(ROOT / f"tools/daily/{a.date}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"daily {a.date} added: text + hero + {n} slides")
