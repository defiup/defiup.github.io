META = dict(title="Crypto Fades as Core Inflation Hits 3.4%",
 dek="A short squeeze took ETH to $1,583 overnight; 91% of that jump was gone soon after the US open, with core PCE inflation at its highest since 2023.",
 keys=["US core PCE inflation rose to 3.4% on the year, the highest since 2023 (forecast 3.3%).",
  "A short squeeze took ETH to $1,583 overnight; 91% of that jump is already gone.",
  "ETFs, US spot buyers and stablecoins did not confirm the jump.",
  "Holiday trading is thin, so moves can be bigger in both directions."])
page(1, "01 The day in numbers", "ETH gave back most of its overnight jump.",
     prices() + tbl(["23 December, 14:44 UTC", "Price", "24 hours", "7 days"], [["ETH", "$1,490", "+1.3%", "+10.8%"], ["BTC", "$46,439", "+2.6%", "+6.6%"], ["ETH/BTC", "0.03208", "−1.3%", "–"]]) +
     "<p>In the last 24 hours ETH traded between $1,455 and $1,583.</p>" +
     take("The week is strong; the last day is a round trip."), "Coinbase.")
page(2, "02 What moved the market", "A squeeze at night, hot inflation in the afternoon.",
     news([["22 Dec, 20:00 to 23:00", "A short squeeze; $603M of leveraged positions closed in 24h (CoinGlass)", "ETH +5.6%, BTC +7.3%"], ["23 Dec, 13:30", "US core PCE inflation at 3.4% on the year, forecast 3.3%. The month was in line at 0.2%", "1 hour: ETH −1.1%, BTC −1.2%"], ["23 Dec, 14:32", "US stocks opened little changed, chip index −1.2% (TheStreet). Trump questions the chip export bill", "14:30 to 14:44: ETH −0.7%, BTC −0.5%"], ["23 Dec, before the US open", "WTI oil fell about 3% to $82 (Yahoo Finance) after Trump said there are no immediate plans to strike Iran", "–"]]) +
     "<p>Many outlets link the overnight jump to quantum-security research. No cause is proven.</p>" +
     take("Shorts lifted the price; inflation took it back."), "CoinGlass, Bureau of Economic Analysis, TheStreet, Yahoo Finance; price moves from Coinbase.")
page(3, "03 ETF flows", "Both ETF groups sold on the day of the jump.",
     etf() + "<p>On 22 December Bitcoin funds lost $77M and Ether funds $33M.</p>" +
     take("ETF buyers did not drive the jump."), "Farside Investors.")
page(4, "04 Options and leverage", "Shorts were closing; no new money came in.",
     tbl(["22 December", "Change"], [["ETH price", "+4.0%"], ["ETH open interest, in ETH", "−3.9%"]]) +
     "<p>When price rises and open interest falls, old positions are being closed. That is what a squeeze looks like.</p>" +
     tbl(["Indicator", "Value"], [["1-year z-score of ETH open interest", "2.7, still high"], ["DVOL, ETH | BTC", "72.9 | 67.5"], ["25 Dec at-the-money IV (this morning)", "61.4 (64.5)"], ["Expected ETH move to Friday 08:00 UTC", "about ±$63"], ["Put premium over calls, 25-delta, ETH | BTC", "6.1 | 10.0 points"]]) +
     "<p>The quarterly expiry holds 46% of ETH options open interest. Max pain at $1,770 is too far above the price to act as a magnet; 1,500 is the biggest put strike.</p>" +
     take("The event premium is leaving the options market now that PCE is out."), "CryptoQuant, Deribit, Laevitas.")
page(5, "05 DeFi on Ethereum", "Traders bought ETH from the pools.",
     tbl(["Aave borrow rate, 06:32 UTC", "Value"], [["USDC (utilisation 87.0%, yesterday 85.5%)", "4.58%"], ["USDT", "4.20%"], ["WETH", "1.92%"]]) +
     "<p>These numbers were taken before the PCE report. The stETH gap is back to normal at 0.04%, from 0.24% yesterday. The ETH share of the Uniswap USDC-WETH 0.3% pool fell from 65% to 60%.</p>" +
     take("On-chain traders joined the jump and bought ETH from the pool."), "DefiLlama, Uniswap.")
page(6, "06 On-chain check", "US spot buyers did not lead the jump.",
     tbl(["Indicator", "Value"], [["Coinbase premium index, ETH", "−0.124"], ["USDT + USDC supply since yesterday", "−$0.6B"], ["BTC short-term holder SOPR, 22 Dec", "0.995"], ["MVRV, ETH | BTC", "0.82 | 0.97"], ["Crypto Fear &amp; Greed", "10"]]) +
     "<p>The final figure for the 22 December ETH outflow is 208K ETH, of which 165K from Bitfinex alone. It may be an internal or single-holder move.</p>" +
     take("Recent Bitcoin buyers are almost back at cost, but new money is missing."), "CryptoQuant, CoinGecko, Coin Metrics, LookIntoBitcoin.")
page(7, "07 Global macro", "Core inflation is the highest since 2023, and the Fed odds did not move.",
     tbl(["US PCE inflation, November", "On the month", "On the year"], [["Headline", "0.1%", "3.8%"], ["Core", "0.2%", "3.4%"]]) +
     tbl(["Yields, dollar, stocks (22 Dec closes)", "Value"], [["10-year yield, United States", "5.02%"], ["10-year yield, Japan", "2.72%"], ["10-year yield, China", "1.52%"], ["Odds of a Fed hike on 27 Jan (CME FedWatch)", "85.0%"], ["Dollar index | USD/JPY", "106.2 | 161.67"], ["S&amp;P 500", "−0.4%"], ["Nasdaq", "−1.1%"], ["US bonds (AGG), time below their peak", "76 months"]]) +
     take("The hike odds were the same before and after the report: the market had this inflation in its price."), "Bureau of Economic Analysis, CME FedWatch, market closes.")
page(8, "08 Levels and what comes next", "Thin markets until Friday's expiry.",
     tbl(["ETH level", "Meaning"], [["1,535–1,544, 1,567–1,579 and 1,589", "Levels above"], ["1,461–1,467 and 1,447–1,452", "Levels below"]], left=2) +
     tbl(["Time (UTC)", "Event"], [["Thu 24 Dec, 18:00", "US stocks close early"], ["Fri 25 Dec, 08:00", "Deribit quarterly expiry; US markets closed"]], left=2) +
     closing("Bottom line: the jump came from shorts closing, and most of it is gone. ETFs, US spot buyers and stablecoins have not confirmed it. Short term cautious, long term constructive."), "DefiUp analysis; Deribit.")
