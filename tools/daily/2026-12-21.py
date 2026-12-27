META = dict(title="ETH Slips Under $1,500 in Extreme Fear",
 dek="The Dec 19 breakout failed: ETH sits on a cluster of leveraged longs at 1,470-1,479 while BTC ETFs lost $902M last week and Fed hike odds for January reach 82.7%.",
 keys=["The breakout of 19 December failed: ETH is at $1,477, 7.0% below Saturday's $1,589 high.",
  "It sits on a cluster of leveraged longs at 1,470–1,479, so a break lower could be fast.",
  "Bitcoin ETFs lost $902M last week; Ether ETFs gained $48M.",
  "Markets price 82.7% odds of a Fed hike on 27 January."])
page(1, "01 The day in numbers", "ETH is back under $1,500.",
     prices() + tbl(["21 December, 15:47 UTC", "Price", "24 hours", "7 days"], [["ETH", "$1,477", "−3.6%", "+1.3%"], ["BTC", "$45,130", "−2.6%", "−3.9%"], ["ETH/BTC", "0.03273", "−1.0%", "–"]]) +
     tbl(["Weekly close", "Price"], [["ETH", "$1,540.26"], ["BTC", "$46,403"]]) +
     take("The breakout lasted a weekend. Over seven days ETH is still ahead of Bitcoin."), "Coinbase.")
page(2, "02 What moved the market", "The sharpest hour had no crypto headline behind it.",
     news([["20 Dec, 14:00 to 15:00", "The sharpest hour of the weekend, with no crypto headline behind it", "ETH −2.5%, BTC −1.9%"], ["20 Dec, ~13:26", "Iran-backed Houthis strike a gas company in Jeddah (CNBC)", "no sell-off followed"], ["20 Dec, 19:04", "Microsoft pulls its post-quantum deadline forward two years, to the end of 2027 (Cointelegraph)", "1 hour: ETH +0.2%"], ["21 Dec, 05:12", "Spot BTC ETFs lost $902M last week (Wu Blockchain; matches Farside)", "6 hours: ETH −1.2%, BTC −1.2%"]]) +
     take("When price falls without news, leverage is the usual suspect, and there is plenty of it."), "Coinbase, CNBC, Cointelegraph, Wu Blockchain.")
page(3, "03 ETF flows", "Bitcoin funds lost $902M in a week.",
     etf() + "<p>These are the five trading days to Friday; Monday's flows come tomorrow. Ether funds ended the week with a gain of $48M.</p>" +
     take("Bitcoin funds need more than one small inflow day to turn."), "Farside Investors.")
page(4, "04 Options and leverage", "Leverage is still high into the drop.",
     tbl(["Indicator", "Value"], [["ETH perp open interest, 4 exchanges", "6.10M ETH (+5.5% in 7 days)"], ["1-year z-score of open interest", "+3.2"], ["Binance ETH taker buy/sell ratio, today", "0.91, sellers in control"], ["ETH DVOL (24 hours ago)", "74.1 (74.9)"], ["1-day at-the-money puts", "90th percentile"]]) +
     "<p>The quarterly expiry on 25 December holds 47% of all ETH options open interest on Deribit. Its max pain, $1,770, is 16.5% above the price.</p>" +
     take("Protection is expensive because many traders sit on the same side."), "Exchange data, Deribit; DefiUp calculation.")
page(5, "05 DeFi on Ethereum", "Staked ETH is calm; traders sold ETH into the pools.",
     tbl(["Rate, 06:11 UTC", "Borrow", "Supply"], [["Aave USDC (utilisation 83.0%, Saturday 82.1%)", "4.41%", "3.30%"], ["Aave WETH", "1.96%", "1.40%"]]) +
     "<p>stETH trades 0.06% below ETH, against 0.25% below it a week ago. The ETH share of the Uniswap USDC-WETH 0.3% pool rose from 57% on Saturday to 62%.</p>" +
     take("No stress in staking or lending: this is selling, not a DeFi problem."), "DefiLlama, Uniswap.")
page(6, "06 On-chain check", "Short-term holders still sell at a loss.",
     tbl(["Indicator", "Value"], [["BTC short-term holder SOPR, 20 Dec (7-day average)", "0.98 (0.94)"], ["BTC MVRV Z-score", "−0.13"], ["BTC against its 200-week average, $68,708", "34% below"], ["Crypto Fear &amp; Greed", "13, extreme fear"], ["MVRV, ETH | BTC", "0.82 | 0.93"]]) +
     take("Losses and fear point to a bottoming process, not to a confirmed bottom."), "CryptoQuant, LookIntoBitcoin, Coin Metrics.")
page(7, "07 Global macro", "The dollar is half a percent from its line.",
     tbl(["10-year yield, 18 Dec close", "Value"], [["United States", "4.98%"], ["Japan", "2.70%"], ["China", "1.51%"]]) +
     tbl(["Dollar, Fed and risk", "Value"], [["Dollar index, Monday", "106.4, 0.5% from 107"], ["USD/JPY", "161.8"], ["Odds of a Fed hike on 27 Jan (CME FedWatch)", "82.7%"], ["Stock fear gauge (VIX), Friday", "17.4"], ["US bonds (AGG), time below their peak", "76 months"]]) +
     take("Most traders expect another hike; Wednesday's inflation data can still change that."), "Market closes, CME FedWatch.")
page(8, "08 Levels and what comes next", "A break below 1,470 could be fast.",
     tbl(["Level", "Meaning"], [["ETH 1,538", "First level above"], ["ETH 1,470", "Cluster of leveraged longs"], ["ETH 1,410", "Next level below"], ["BTC $44,000, then $43,018", "Levels below"]], left=2) +
     tbl(["Time (UTC)", "Event"], [["Wed 23 Dec, 13:30", "US PCE inflation and Q3 GDP"], ["Fri 25 Dec, 08:00", "Deribit quarterly expiry"]], left=2) +
     closing("Bottom line: the breakout failed and leverage is still high, so a break below 1,470 could be fast. Short term cautious, long term constructive."), "DefiUp analysis; Bureau of Economic Analysis calendar, Deribit.")
