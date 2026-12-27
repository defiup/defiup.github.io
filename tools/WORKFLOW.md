# DefiUp Research site: publishing workflow

Site: https://defiup.github.io (repo `defiup/defiup.github.io`, GitHub Pages, branch `main`).
Claude publishes on its own, without asking, as the last step of each job below. The user approved this on 2026-12-21.

## Setup in a new session
1. Attach the repo with push access (add_repo owner `defiup`, repo `defiup.github.io`, access `push`) and clone it.
2. `git config user.name DefiUp` and `git config user.email defiupmail@gmail.com`.
3. Push with `git -c push.negotiate=true push origin main`.
4. GitHub Pages usually goes live in 1–2 minutes. It once took about 20 minutes because of GitHub's own queue.
5. Check the live page in the built-in browser. Add `?v=<n>` to the URL to skip the cache.

## Hard rules (every publish)
- Only content that already passed `C:\Users\Digikey\Pictures\DefiUp\_tools\verify_post.py` (the post gate) goes on the site. Nothing new is written for the site that the gate did not check.
- Never anything about the robot, paper robots, the fund, own engines, own positions or trades. No LinkedIn.
- Every number keeps its source and time. ETF numbers always name Farside Investors and the day.
- Run `python3 tools/build_site.py`. It runs `tools/check_site.py` automatically. If the check fails, fix the problem; never push around it. The check covers:
  - the daily text is byte-identical to the gated text;
  - privacy terms;
  - broken links and images;
  - forecast sanity;
  - an evidence note on every scored forecast.
- After pushing, open the new page live and look at it before telling the user it is done.
- Published notes are never rewritten. Corrections go in a dated update box at the top.

## One structure for every article (user, 2026-12-27)
Weekly reports, research notes and daily notes share one template, `tools/article.py`. One article = one content file. Order on every page: hero, correction box (if any), video (weekly), Key takeaways, numbered sections (chart, tables, paragraphs, takeaway, sources), Download PDF box, share.
Never put a picture of a slide or of a PDF page inside an article. Readers who want the slides download the PDF. `check_site.py` fails on a picture that is not a chart, a missing takeaway or source line, a missing PDF button, or a page without a content file.
A correction goes into `tools/updates.json` (key = the page's path); it shows in a box at the top.

## Daily note: Monday to Saturday, right after the Telegram/Instagram post is delivered
1. Stage the day folder (`text_telegram.txt`, `cover_src_chatgpt.png`, slides `00_` to `10_`) and the corrected hourly feed (`tvhub_1h_aligned.csv`; the raw `tvhub_1h.csv` is one hour late).
2. `python3 tools/add_daily.py --day-dir <folder> --date YYYY-MM-DD --asof "YYYY-MM-DD HH:00" --feed <feed>` copies the text with its hash, makes the hero, the thumb, the PDF of the slides and the charts.
3. Write `tools/daily/YYYY-MM-DD.py` from the gated text: copy the last day's file and rewrite it. Eight sections: 01 The day in numbers, 02 What moved the market, 03 ETF flows, 04 Options and leverage, 05 DeFi on Ethereum, 06 On-chain check, 07 Global macro, 08 Levels and what comes next. A special topic (an expiry, a calendar) gets its own section; then DeFi joins the on-chain section. Each heading is the finding in one sentence. Write full, plain sentences, not the post's bullets.
4. `python3 tools/build_site.py`. The check proves that every number on the page stands in the gated text with the same sign. Fix the page, never the check.
5. Commit `Daily note YYYY-MM-DD`, push, open the page and the list live.

## Forecast scoring: every day, during the daily report
Edit `tools/forecasts.json`. Set `outcome` to 1 (happened) or 0 (did not happen) only after the date has passed. Add `evidence`: the value, its source and the time, for example `"ETH daily close 21 Dec 00:00 UTC (Coinbase) $1,491.20: below $1,538"`. Then rebuild and push, together with the daily note.

## Weekly report: every Sunday, after the weekly report and the weekly post
One template for every week (user, 2026-12-27: W50, W51 and W52 had three different styles). Never build a page or PDF by hand.
1. Copy the last week's `tools/weekly/<key>.py` to the new key. Fill META and the sections. Order inside a section: chart, tables, paragraphs, takeaway, sources. The first four sections are always The week in numbers, What moved prices, ETF flows, Implied volatility; the last one is Week ahead with "Constructive if / Cautious if" and the bottom line.
2. Draw the charts (Inter font, same colours and sizes as last week) into `assets/charts/<key>/`. Put `<key>_hero.jpg` and `<key>_thumb.jpg` (cover art without text) in `assets/img/docs/`.
3. `python3 tools/article_pdf.py weekly <key>` makes the PDF from the same file. It stops if a page is too full.
4. Pass the post gate on the PDF text, add the week's new forecasts to `tools/forecasts.json` (`outcome` null, `logged` = the day it was written).
5. `python3 tools/build_site.py`, push, then open live: the report page, the previous week's page beside it, the Weekly Reports list and the home page.
The check fails if a week does not have the common structure, has unbalanced blocks or is missing from the list. A correction goes into `tools/updates.json`; it shows in a box at the top.

Week numbers follow ISO weeks:
- 2026 has 53 weeks. W52 is 21–27 Dec and W53 is 28 Dec – 3 Jan.
- 2027 starts at W1 on 4–10 Jan.

Last Sunday of the month: the tag becomes `"Weekly Report · WNN (Monthly: <Month>)"`. The report adds:
- the month section;
- the month's forecast scorecard (count right and wrong, Brier score for the month, and a calibration chart).

## Research note: every Wednesday, rotating series, plus extra notes when a result is strong
- Week A: Options Risk, Explained (No. 2, 3, …).
- Week B: On-chain check (an outside claim from Deep Search, tested against a second source).
- Week C: Macro note.

The order runs A, B, C. No. 1 was Options Risk, Explained (19 Dec). The schedule starts Wed 23 Dec 2026 with Options Risk, Explained No. 2.

Steps:
1. Write `tools/research/<key>.py` (copy the last note; META has `slug` = "YYYY-MM-DD-<slug>"). At least five sections; the last one ends with `closing("...")`.
2. Charts in the house style into `assets/charts/<key>/`. Hero and thumb without text into `assets/img/research/<key>_hero.jpg` (1600x900, object on the right) and `_thumb.jpg` (960x595): one 3D object from the video kit that fits the topic.
3. `python3 tools/article_pdf.py research <key>`, then the post gate on the PDF text.
4. Build, push, look at the page, the Research list and the home page live. Strong extra results go out the same way on any day.

## Report videos (standing rule, user 2026-12-23)
After each weekly video is public on YouTube, the same day:
1. Copy the video's cover (1280x720) to `assets/img/video/<week>.jpg` (for example `2026-w52.jpg`).
2. Add one entry to `tools/videos.json`: key = the report's path (`reports/2026-wNN/`), with `url` (https://youtu.be/<id>), `img`, `title` ("Watch this report as a video"), `note` (length and one line) and `date`.
3. `python3 tools/build_site.py` (the check verifies the link, the image and the page), push, and look at the live page.
The page then shows a video box at the top of the report, a "Watch the video" button under Download PDF, and "▶ video" on the report's card. Works for every report and research page.

## About page (user, 2026-12-25)
- It is the company page: what DefiUp does, its standards and its schedule. The founder appears only at the very end: small photo, name, "Founder & Head of Research". No biography.
- No CV on the site, neither a file nor a link; `check_site.py` fails the build if one comes back. CVs go only as attachments to applications.
- The forecast counts on the page are filled in by the build, so they never go stale.

## Contact blocks (user, 2026-12-25)
Icons only, no names, everywhere a contact appears (footer, About, home). One list, `SOCIAL` in `build_site.py`; the paths are in `tools/icons.json` (simple-icons, CC0). The name stays as a tooltip and for screen readers. A new account = one line in `SOCIAL`.
