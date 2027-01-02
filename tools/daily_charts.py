# Charts of a daily note in the house style:  python3 tools/daily_charts.py 2026-12-28 "2026-12-28 11:00" <aligned hourly feed.csv>
# c_etf_*.svg come from the ETF rows of the gated text, or from a 4th argument "Dec 30;+53;+22|Dec 31;−32;−19" when the days stand only on the gated slides; c_price_*.svg = ETH and BTC, hourly Coinbase closes, 7 days up to the post's time.
import csv, sys, pathlib, datetime as dt
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.dates as md
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); from article import etf_rows, ROOT
plt.rcParams.update({"font.family": "Inter", "font.size": 9, "svg.fonttype": "none", "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#B8C0CC", "axes.labelcolor": "#5A6478",
    "xtick.color": "#5A6478", "ytick.color": "#5A6478", "axes.grid": True, "grid.color": "#E7EAEF", "grid.linewidth": .7, "axes.axisbelow": True})
ETH, BTC, RED, INK = "#1F8A5B", "#3B5BA9", "#C0392B", "#14203C"
date, asof, feed = sys.argv[1:4]; out = ROOT / f"assets/charts/daily/{date}"; out.mkdir(parents=True, exist_ok=True)
R = [tuple(x.split(";")) for x in sys.argv[4].split("|")] if len(sys.argv) > 4 else [r for r in etf_rows(date) if r[0].startswith("Dec") or r[0][:3].isalpha() and r[0] != "Week" and "days" not in r[0]]; num = lambda t: float(t.replace("−", "-").replace(",", "").replace("+", ""))
for k, j, n, c in (("btc", 1, "BTC spot ETFs, $M", BTC), ("eth", 2, "ETH spot ETFs, $M", ETH)) if R else ():
    fig, a = plt.subplots(figsize=(3.6, 2.4))
    v = [num(r[j]) for r in R]; x = [f"{r[0][4:]} {r[0][:3]}" for r in R]; a.bar(x, v, color=[c if q >= 0 else RED for q in v], width=.6); a.axhline(0, color="#9AA3B2", lw=.8); a.set_title(n, fontsize=9.5, color=INK, loc="left", fontweight="bold")
    for p, q in zip(x, v): a.annotate(f"{q:+.0f}".replace("-", "−"), (p, q), xytext=(0, 3 if q >= 0 else -10), textcoords="offset points", ha="center", fontsize=8, color=ETH if q > 0 else RED)
    s = max(v + [0]) - min(v + [0]); a.set_ylim(min(v + [0]) - .2 * s, max(v + [0]) + .2 * s); a.tick_params(axis="x", labelsize=7.5)
    fig.tight_layout(); fig.savefig(out / f"c_etf_{k}.svg"); plt.close(fig)
end = dt.datetime.fromisoformat(asof); P = [(dt.datetime.fromisoformat(r["close_utc"]), float(r["eth_cb"]), float(r["btc_cb"])) for r in csv.DictReader(open(feed)) if r["eth_cb"] and r["btc_cb"]]
P = [q for q in P if end - dt.timedelta(days=7) <= q[0] <= end]; assert len(P) > 160, f"only {len(P)} hours of prices"
for k, j, n, c in (("eth", 1, "ETH, $, last 7 days", ETH), ("btc", 2, "BTC, $ thousand, last 7 days", BTC)):
    fig, a = plt.subplots(figsize=(3.6, 2.4))
    y = [q[j] / (1000 if j == 2 else 1) for q in P]; x = [q[0] for q in P]; a.plot(x, y, color=c, lw=1.7); a.plot(x[-1:], y[-1:], "o", color=c, ms=5); a.set_title(n, fontsize=9.5, color=INK, loc="left", fontweight="bold")
    a.xaxis.set_major_formatter(md.DateFormatter("%-d %b")); a.xaxis.set_major_locator(md.DayLocator(interval=2)); a.yaxis.set_major_formatter(lambda v, _: f"{v:,.0f}"); a.tick_params(axis="x", labelsize=7.5)
    d = max(y) - min(y); a.set_ylim(min(y) - .1 * d, max(y) + .1 * d)
    fig.tight_layout(); fig.savefig(out / f"c_price_{k}.svg"); plt.close(fig)
print(date, len(R), "ETF days,", len(P), "hours")
