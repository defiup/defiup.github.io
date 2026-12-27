# Files of one day's note: gated text (byte for byte, with its hash), hero, thumb, PDF of the day's slides, and the two charts.
#   python3 tools/add_daily.py --day-dir <staged C:\Users\Digikey\Pictures\DefiUp\YYYY-MM-DD> --date YYYY-MM-DD --asof "YYYY-MM-DD HH:00" --feed <aligned hourly feed.csv>
# The folder must hold text_telegram.txt (already passed verify_post.py), the cover without text (cover_src_chatgpt.png) and the slides 00_ to 10_.
# The slides go only into the PDF, never into the page (user, 2026-12-27). Then write tools/daily/<date>.py in the common structure (WORKFLOW.md) and build.
import argparse, pathlib, shutil, hashlib, json, subprocess, sys
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent
def slides_pdf(day_dir, date):
    F = sorted(f for f in pathlib.Path(day_dir).glob("[01][0-9]_*.jpg")); assert len(F) >= 8, f"only {len(F)} slides"
    im = [Image.open(f).convert("RGB") for f in F]
    im[0].save(ROOT / f"daily/DefiUp_Daily_{date}.pdf", save_all=True, append_images=im[1:], quality=84, resolution=144, title=f"DefiUp Daily {date}")
    return len(im)
if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for x in ("--day-dir", "--date", "--asof", "--feed"): ap.add_argument(x, required=True)
    a = ap.parse_args(); src = pathlib.Path(a.day_dir); k = a.date[5:7] + a.date[8:10]
    dst = ROOT / f"tools/daily/{a.date}.txt"; shutil.copyfile(src / "text_telegram.txt", dst)
    cover = src / "cover_src_chatgpt.png"; crop = None
    if not cover.exists(): cover = src / "00_cover.jpg"; crop = (0, 230, 1080, 1180)   # cut the branded title and footer away
    im = Image.open(cover).convert("RGB")
    if crop: im = im.crop(crop)
    w, h = im.size; hh = int(w * 0.62); top = min(max(0, int(h * (0.5 if crop else 0.55)) - hh // 2), h - hh); band = im.crop((0, top, w, top + hh))
    out = ROOT / "assets/img/daily"
    band.resize((1400, int(1400 * hh / w))).save(out / f"{k}_hero.jpg", quality=82); band.resize((640, int(640 * hh / w))).save(out / f"{k}_thumb.jpg", quality=80)
    n = slides_pdf(src, a.date)
    (ROOT / f"tools/daily/{a.date}.json").write_text(json.dumps({"date": a.date, "source_sha256": hashlib.sha256(dst.read_bytes()).hexdigest()}, indent=1), encoding="utf-8")
    subprocess.run([sys.executable, str(ROOT / "tools/daily_charts.py"), a.date, a.asof, a.feed], check=True)
    print(f"daily {a.date}: text, hero, PDF of {n} slides, charts. Next: write tools/daily/{a.date}.py, then tools/build_site.py")
