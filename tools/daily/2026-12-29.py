META = dict(title="US Strikes Cuba, ETH Holds $1,520",
 dek="ETH fell to $1,520 in 45 minutes, held the line, and closed the day higher than before the news. What it still lacks is a new buyer.",
 keys=["The US struck a shipyard in Havana on Monday. ETH went from $1,548 to $1,520.53 in 45 minutes and closed the day at $1,572.88.",
  "US funds bought $148M of Bitcoin that day and took $10M out of ETH.",
  "86% of ETH block trades bought puts, the most traded far ones for March, June and September 2027: cover for a large holding.",
  "A daily close below 1,520 opens 1,497, then 1,464 to 1,477; a daily close above 1,624 breaks upward."])
page(1, "01 The day in numbers", "ETH is higher than a day ago, one military strike later.",
     prices() + tbl(["29 December, 12:34 UTC", "Price", "24 hours", "7 days"], [["ETH", "$1,550", "+1.1%", "+5.9%"], ["BTC", "$48,371", "+0.2%", "+7.1%"], ["ETH/BTC", "0.03205", "+0.9%", "–"]]) +
     take("Both coins are up on the day and on the week."), "Coinbase.")
page(2, "02 What moved the market", "The strike, hour by hour, and what else happened.",
     tbl(["28 December, UTC", "ETH"], [["07:00, shortly before the strike is announced", "$1,548"], ["07:45, the low", "$1,520.53"], ["00:00, the daily close", "$1,572.88"], ["Tuesday 03:00, the high", "$1,585.50"]]) +
     "<p>BTC touched $47,646 in the same hour and closed at $48,965. Gold lost 1% in that hour. The way back was partly short sellers buying back: in 24 hours $28.0M of ETH shorts were liquidated against $14.5M of longs, and open interest fell 2.2% in coins on Monday.</p>" +
     tbl(["Also in the news", "What it means"], [["The US 10-year yield stands at 5.04%", "It would be the first year-end above 5% since 2001"], ["BitMine reports 6,117,059 ETH, 5% of the supply", "Its goal is reached, so one steady buyer may be missing"], ["An SEC proposal would let brokers hold crypto for customers", "Open for comments; nothing changes yet"], ["The Aave DAO approved up to $63M to settle the losses from the Kelp hack", "The debt of the hack can be closed"]], left=2) +
     take("The price survived the news. The rebound was not yet a wave of new buyers."), "Coinbase, CoinDesk, CryptoKeyhole, CryptoQuant, BitMine, Cointelegraph.")
page(3, "03 ETF flows", "US funds bought Bitcoin on the day of the strike and sold a little ETH.",
     tbl(["Trading day", "BTC ETFs, $M", "ETH ETFs, $M"], [["Monday 21 December", "−217", "+27"], ["Tuesday 22 December", "−77", "−33"], ["Wednesday 23 December", "+20", "−14"], ["Thursday 24 December", "+282", "+36"], ["Monday 28 December", "+148", "−10"], ["Five trading days", "+155", "+7"]]) +
     "<p>The average entry of ETH ETFs is $2,892, so the average holder is 46% under water. The Coinbase premium for ETH was −0.115 on Monday, worse than Sunday's −0.081.</p>" +
     take("For Bitcoin the dip found American buyers. For ETH it did not."), "Farside Investors (flows), CryptoETF (entry price), CryptoQuant (premium).")
page(4, "04 Options and leverage", "Someone buys insurance for 2027 while the near fear fades.",
     "<p>86% of ETH block trades bought puts. A put pays when the price falls. The most traded far puts were 1,000 for March and June 2027 and 1,300 for September 2027. That is cover for a large holding, not a bet on this week.</p>" +
     tbl(["Indicator", "Value"], [["DVOL, ETH", "67.8 (−1.9 points in a day)"], ["DVOL, BTC", "61.0 (−4.3)"], ["Extra price of puts for 1 January, Monday", "7.7 points"], ["Extra price of puts for 1 January, now", "4.6 points"], ["Volatility priced for this week", "63%"], ["Real ETH volatility since Monday", "about 42%"]]) +
     tbl(["ETH liquidation clusters", "Price"], [["Above", "1,588 to 1,604"], ["Below", "1,508 to 1,521"]]) +
     "<p>On Friday 1 January, 08:00 UTC, 87,174 ETH contracts expire. Max pain is $1,530.</p>" +
     take("The market is calmer about Friday and careful about the rest of 2027."), "Deribit (11:31 UTC), CoinGlass, CoinAnk; real volatility from Coinbase prices.")
page(5, "05 DeFi on Ethereum", "Fewer ETH wait to leave staking, and borrowing dollars is still expensive.",
     tbl(["ETH staking line", "24 December", "28 December"], [["Waiting to leave", "1.33M", "1.17M"]]) +
     tbl(["DeFi, 06:42 UTC", "Value"], [["Aave borrow rate, USDC", "4.54%"], ["Aave borrow rate, WETH", "1.90%"], ["Lido staking yield", "2.29%"]]) +
     take("Borrowing dollars costs about twice what staking pays, so leverage loops lose money."), "validatorqueue.com, DefiLlama.")
page(6, "06 On-chain check", "A scary number that was a coin toss before.",
     "<p>On Monday 223,571 ETH flowed into Binance, the most since 10 May. The usual reading is that coins go to an exchange to be sold. We looked at 18 earlier cases since 2023: one week later ETH was higher in 10 of them.</p>" +
     tbl(["Bitcoin", "Price"], [["Average holder cost", "$49,388"], ["Long-term holders' cost, the next on-chain level", "$46,294"]]) +
     "<p>BTC closed below its average holder cost for the third day.</p>" +
     take("A large inflow at one exchange is not a warning on its own."), "CryptoQuant, LookIntoBitcoin; own check.")
page(7, "07 Global macro", "Stocks digested the strike in a day. The Fed comes next.",
     tbl(["10-year yield", "Close"], [["United States", "5.04%"], ["Germany", "3.25%"], ["Japan", "2.72%"], ["China", "1.55%"]]) +
     tbl(["Stocks", "Change"], [["S&amp;P 500, Monday", "−0.2%"], ["Nasdaq, Monday", "−0.4%"], ["Nikkei, Tuesday", "+1.4%"], ["Kospi, Tuesday", "+1.9%"]]) +
     tbl(["Dollar and risk", "Value"], [["Dollar index | USD/JPY", "106.4 | 162.75"], ["Expected bond swings (MOVE)", "88.7, up 6.0 in a day"], ["Stock fear gauge (VIX)", "15.4"], ["US bonds (AGG), time below their peak", "76 months"]]) +
     take("The Fed minutes on Wednesday 30 December, 19:00 UTC, now matter more for ETH than Havana."), "Eastmoney, CNBC, Yahoo Finance. Closes of 28 December; Nikkei and Kospi of 29 December.")
page(8, "08 Levels and what comes next", "Neutral between 1,520 and 1,624.",
     tbl(["ETH level", "Meaning"], [["1,624", "High of 25 December, now with the 50-day average on it (1,625); a daily close above both breaks upward"], ["1,520", "Low of 24 and 28 December; it held on Monday at $1,520.53; a daily close below it is a break"], ["1,497", "20-day average"], ["1,464 to 1,477", "Weak support, the busiest price of the last 30 days"], ["1,241", "December low; a drop below ends this rebound"]], left=2) +
     closing("Bottom line: short term neutral while ETH closes between 1,520 and 1,624. A close below opens 1,497, then 1,464 to 1,477. Long term constructive. The line survived a real test; now Wednesday's Fed minutes matter more than Havana."), "Coinbase daily candles; DefiUp analysis.")
