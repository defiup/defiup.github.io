META = dict(title="Tech Stocks Slide, Crypto Holds Before PCE",
 dek="ETH is flat at $1,472 and BTC is up 0.9% on a day when the Nasdaq-100 was down 2.0% at midday. US PCE inflation comes tomorrow.",
 keys=["Crypto did not follow tech stocks down: ETH −0.1%, BTC +0.9%, Nasdaq-100 down 2.0% at midday.",
  "Ether ETFs had their third trading day of inflows in a row.",
  "Options price a small PCE reaction: implied volatility for 25 December fell to 62.8 from 76.3.",
  "Stablecoin supply shrank by $4.0B in 30 days: no fresh dollars yet."])
page(1, "01 The day in numbers", "ETH stands still while tech stocks fall.",
     prices() + tbl(["22 December, 19:08 UTC", "Price", "24 hours", "7 days"], [["ETH", "$1,472", "−0.1%", "+5.0%"], ["BTC", "$45,180", "+0.9%", "−0.3%"], ["ETH/BTC", "0.03257", "−1.0%", "–"]]) +
     "<p>In the last 24 hours ETH traded between $1,444 and $1,513.</p>" +
     take("Holding still on a bad day for tech stocks is a small sign of strength."), "Coinbase.")
page(2, "02 What moved the market", "Chips fell hard; crypto barely noticed.",
     news([["21 Dec, late", "The US House passed a chip export bill 331-0 and sent it to the president. By midday the chip index was down 5.8% (TheStreet)", "since 14:00: ETH +0.4%, BTC +0.2%"], ["21 Dec, 16:45", "Bitmine reached 5% of ETH supply and says it is done buying (CoinDesk)", "–"], ["22 Dec, 17:39", "S&amp;P cut Nvidia's credit rating to AA− with a negative outlook (Yahoo Finance)", "18:00 to 19:00: ETH +1.0%, BTC +0.6%"], ["22 Dec", "A tanker was hit at Iraq's Basra port and Brent oil topped $93 a barrel, up 3% (The National)", "–"]]) +
     take("The Bitmine news matters most for ETH: it loses a steady weekly buyer."), "TheStreet, CoinDesk, Yahoo Finance, The National; price moves from Coinbase.")
page(3, "03 ETF flows", "Ether funds buy for a third day; Bitcoin funds sell.",
     etf() + "<p>Bitcoin funds lost $217M on Monday. Ether funds took in $27M, their third trading day of inflows in a row.</p>" +
     take("US money prefers ETH to Bitcoin for now, in small amounts."), "Farside Investors.")
page(4, "04 Options and leverage", "The market expects a small PCE.",
     tbl(["Indicator", "Value"], [["ETH perp open interest, 4 exchanges", "5.97M ETH (−2.1% in 24h)"], ["1-year z-score of open interest (20 Dec)", "+3.0"], ["ETH DVOL (24 hours ago)", "71.0 (74.0)"], ["25 Dec at-the-money IV (yesterday)", "62.8 (76.3)"], ["Expected ETH move to Thursday 08:00 UTC", "about ±$61"], ["Put premium over calls, 25-delta, ETH | BTC", "6.8 | 10.9 points"]]) +
     "<p>The quarterly expiry on 25 December holds 46% of ETH options open interest. Its max pain, $1,770, is too far above the price to act as a magnet.</p>" +
     take("Crash protection costs more in Bitcoin than in ETH, and leverage eased only a little."), "Exchange data, Deribit, Laevitas.")
page(5, "05 DeFi on Ethereum", "Demand for dollars is rising on Aave.",
     tbl(["Rate, 06:15 UTC", "Borrow", "Supply"], [["Aave USDC (utilisation 85.5%, yesterday 83.0%)", "4.52%", "3.47%"], ["Aave WETH", "1.94%", "1.37%"]]) +
     "<p>stETH trades 0.24% below ETH, against 0.06% yesterday: a small, normal gap. The ETH share of the Uniswap USDC-WETH 0.3% pool rose from 62% to 65%.</p>" +
     take("Traders sold ETH into the pool again."), "DefiLlama, Uniswap.")
page(6, "06 On-chain check", "A big ETH outflow that may not be buying.",
     "<p>193K ETH left exchanges today (the day is not final), but 166K of it came from Bitfinex alone, while Binance took in 31K. It may be an internal or single-holder move, not broad buying.</p>" +
     tbl(["Indicator", "Value"], [["BTC short-term holder SOPR, 21 Dec", "0.94"], ["BTC MVRV Z-score", "−0.16"], ["Crypto Fear &amp; Greed", "12"], ["MVRV, ETH | BTC", "0.79 | 0.91"], ["USDT + USDC supply, 30 days", "−$4.0B"]]) +
     take("Recent buyers still sell at a loss and no fresh dollars are coming in: value, but no timing signal."), "CryptoQuant, LookIntoBitcoin, Coin Metrics, CoinGecko.")
page(7, "07 Global macro", "The US 10-year yield is above 5% on the eve of PCE.",
     tbl(["10-year yield, 21 Dec close", "Value"], [["United States", "5.02%"], ["Japan", "2.71%"], ["China", "1.52%"]]) +
     tbl(["Dollar and Fed", "Value"], [["Dollar index", "106.2"], ["USD/JPY", "161.65"], ["Odds of a Fed hike on 27 Jan (CME FedWatch)", "82.7%"], ["US bonds (AGG), time below their peak", "76 months"]]) +
     take("A 5% yield without risk is strong competition for every risk asset."), "Market closes, CME FedWatch.")
page(8, "08 Levels and what comes next", "Core PCE of 0.4% or more would be a negative surprise.",
     tbl(["Level", "Meaning"], [["ETH 1,488–1,502, then 1,538", "Levels above"], ["ETH 1,442–1,456, then 1,407–1,412", "Levels below"], ["BTC $41,000 to $51,000", "The range since the early-December crash"]], left=2) +
     tbl(["Time (UTC)", "Event"], [["Wed 23 Dec, 13:30", "US PCE inflation and Q3 GDP. Core forecast: 0.2% on the month, 3.3% on the year (Trading Economics)"], ["Fri 25 Dec, 08:00", "Deribit quarterly expiry; US markets closed"]], left=2) +
     closing("Bottom line: crypto did not follow stocks down today, and ETH funds keep taking in money. But leverage is high, stablecoin supply is shrinking and one day is not a trend. Short term cautious, long term constructive."), "DefiUp analysis; Trading Economics, Deribit.")
