# Weekly macro note, 18 December 2026. Text and numbers of the first version (slides), set in the common template on 27 December 2026.
META = dict(key="macro1218", iso="2026-12-18", series="Weekly Macro Note", week="Week 51 · 14–18 Dec", tag="Weekly Macro Note · W51", slug="2026-12-18-weekly-macro-note-w51",
 title="Central banks split, stocks rallied, ETH outran BTC",
 sub="Three of the four big central banks hiked within ten days. Stocks rallied anyway, and ETH beat BTC over the week.",
 short="Three of the four big central banks hiked within ten days. Stocks rallied anyway, and ETH beat BTC over the week.",
 date="18 December 2026", read="4 min read", pdf="DefiUp_Weekly_Macro_Note_W51_2026-12-18.pdf", art="bank", note="First published as slides; set in the common layout on 27 December 2026. The numbers are the ones first published.",
 keys=["The Fed, the ECB and the Bank of Japan hiked; the Bank of England held at 4.00% by 5 votes to 4.",
  "The yen barely moved after the Bank of Japan: no sign of a carry-trade unwind.",
  "10-year yields: 5.04% in the UK, 4.99% in the US and 1.49% in China, a record low.",
  "ETH gained 3.8% in 7 days while BTC lost 2.2%. Bitcoin ETFs lost $1.11B in 5 trading days (Farside Investors), but outflows were shrinking."])

page(1, "01 Central bank scoreboard", "Three of four big central banks hiked within ten days. The Bank of England blinked.",
     tbl(["Bank, decision day", "Background", "Decision"], [["Federal Reserve, 9 Dec", "Last week; the hiking cycle continues", "Hike"], ["ECB, 17 Dec", "Third hike of 2026 (June, September, December)", "+0.25 to 2.75%"], ["Bank of England, 17 Dec", "5–4 vote; four members wanted 4.25%", "Hold at 4.00%"], ["Bank of Japan, 18 Dec", "Third hike of 2026", "+0.25 to 1.50%"]], left=2) +
     "<p>Markets had expected the Bank of England to hike again. Four of nine members voted for it, so the door stays open for February. USD/JPY went from 161.0 to 161.3 after the Bank of Japan.</p>" +
     take("The yen barely moved after the BoJ hike. No sign of a carry-trade unwind, the main tail risk we had flagged for this week."),
     "Bank of England (17 Dec summary), ECB, FXStreet, Reuters, CNBC.")

page(2, "02 The global bond map", "Yields near 5% in the US and UK; China at a record low.",
     chart("macro1218/c_yields.svg") +
     tbl(["Bonds", "Value"], [["US 30-year yield", "5.38%"], ["US 10-year minus China 10-year", "3.50 pts"], ["US bonds (AGG, total return): time below their peak of 4 Aug 2020", "76 months, 2.8% below it"]]) +
     "<p>Tight money in the West, deflation pressure in China.</p>" +
     take("A 5% risk-free dollar rate is the bar every risk asset, crypto included, has to beat."),
     "Eastmoney, CNBC (10-year yields, 17 Dec); Yahoo Finance (AGG, DefiUp calculation).")

page(3, "03 Stocks and risk appetite", "Stocks shrugged off the hikes: three up days in a row.",
     tbl(["Thursday, 17 Dec", "Level", "Day change"], [["S&P 500", "7,196.60", "+3.2%"], ["Nasdaq Composite", "–", "+4.1%"], ["Semiconductors (SOX)", "–", "+8.7%"], ["VIX (fear gauge)", "20.4", "−3.4 points"], ["High-yield against Treasuries (HYG ÷ IEF)", "–", "+0.9%"]]) +
     "<p>Credit confirmed the move. Friday added a third up day, with all 11 S&amp;P sectors higher by midday. The exception: Micron fell about 8% after its results.</p>" +
     take("Risk appetite is strong despite tighter policy. When credit and chips rally together, crypto usually gets a tailwind. This week only ETH used it."),
     "Zacks, Quartz, Yahoo Finance.")

page(4, "04 Crypto in this backdrop", "ETH beat BTC this week, but BTC funds kept selling.",
     chart("macro1218/c_index.svg") +
     tbl(["Spot ETF flows, 11 to 17 Dec (5 trading days)", "What stands out", "Net, $M"], [["Bitcoin ETFs", "Outflows every day, but the smallest on 17 Dec (−89)", "−1,112"], ["Ether ETFs", "17 Dec: +49.2, the largest inflow since at least 23 Nov", "+1.7"]], left=2) +
     "<p>ETH is back near $1,500: +17% from the 5 December low, still 12% below the 1 December high.</p>" +
     take("Leverage is rising with price, so the next move can be sharp either way."),
     "Coinbase (hourly prices to 18 Dec 20:00 UTC), Farside Investors (ETF flows), Binance.")

page(5, "05 The week ahead", "One big data day, one big expiry, thin holiday markets.",
     tbl(["Date (UTC)", "Event"], [["Wed 23 Dec, 13:30", "US PCE and Q3 GDP: November inflation and the third GDP estimate"], ["Fri 25 Dec, 08:00", "Deribit quarterly options expiry; US markets closed"], ["All week", "Thin liquidity: moves can be larger than the news behind them"]], left=2) +
     tbl(["What I am watching", "Meaning"], [["ETH daily close above $1,510", "Breakout test"], ["US 10-year yield above 5%", "Headwind"], ["Bitcoin ETFs turning to inflows", "Confirmation"]]) +
     closing("Bottom line: tighter policy did not stop stocks. In crypto, only ETH joined them, and part of its move was leverage."),
     "Bureau of Economic Analysis calendar, Deribit; DefiUp analysis.")
