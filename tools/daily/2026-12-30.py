META = dict(title="Bittensor Halted, $37M Stolen",
 dek="A blockchain was stopped after a theft of about $37M and ETH did not react. What weighs on crypto is slower: US yields above 5%, and the Fed minutes tonight.",
 keys=["About 229,000 TAO, some $37M, left five Bittensor wallets and the team paused the chain. The cause is not confirmed.",
  "2026 is the record year for crypto theft: $9.04B until mid-December. Most of it was lost to keys, access and process, not to broken contract code.",
  "In 46 releases of the Fed minutes since 2021 the typical ETH move in that hour was 0.45%, against 0.37% on other Wednesdays.",
  "ETH stays neutral between 1,520 and 1,624. The first wall is 1,613, where the Fibonacci 0.618 line meets the 50-day average."])
page(1, "01 The day in numbers", "ETH is up on the day while Bitcoin stands still.",
     prices() + tbl(["30 December, 10:08 UTC", "Price", "24 hours", "7 days"], [["ETH", "$1,575", "+1.1%", "+3.7%"], ["BTC", "$48,677", "+0.1%", "+3.3%"], ["ETH/BTC", "0.03235", "+1.0%", "–"]]) +
     "<p>Most of the ETH gain came in one hour: 2.1% between 05:00 and 06:00 UTC, with no news. Short sellers were squeezed and open interest did not grow.</p>" +
     take("The jump was short sellers buying back, not a wave of new buyers."), "Coinbase (prices), CryptoQuant (open interest).")
page(2, "02 What moved the market", "The hack is the headline. The yield is the weight.",
     "<p>This morning about 229,000 TAO left five wallets of Bittensor and the team paused the whole chain. One analyst points to a new quantum-safe key feature. The cause is not confirmed. ETH and BTC did not react.</p>"
     "<p>It closes a record year for crypto theft: $9.04B until mid-December, more than three times 2025. Binance alone is about 70% of it. Most of the money was not lost to broken contract code but to keys, access and process.</p>" +
     tbl(["Also in the news", "What it means"], [["Bonds, gold and Bitcoin fell together on Tuesday; the US 10-year yield touched 5.10%", "The fear is now a long conflict with Cuba"], ["Seven firms want a US stablecoin licence, among them Fidelity, SoFi and Paxos", "The issuers of USDT and USDC are not on the list so far; the law starts on 18 January"], ["From 7 January Ethereum pauses the automatic penalty for double votes by validators", "Holders have nothing to do"]], left=2) +
     take("Before any deposit, ask two questions: who can change the code, and how many days of notice do you get?"), "Bloomingbit, PANews, DefiLlama data via The Block, CoinDesk, OCC, Cointelegraph.")
page(3, "03 ETF flows", "Bitcoin's inflow run ended and ETH funds lost money again.",
     tbl(["Trading day", "BTC ETFs, $M", "ETH ETFs, $M"], [["Tuesday 22 December", "−77", "−33"], ["Wednesday 23 December", "+20", "−14"], ["Thursday 24 December", "+282", "+36"], ["Monday 28 December", "+148", "−10"], ["Tuesday 29 December", "−13", "−20"], ["Five trading days", "+359", "−40"]]) +
     "<p>We correct ourselves here. On Tuesday we called the negative Coinbase premium for ETH weak US demand. Most of it is USDT trading a little under $1. The raw value is −0.118, the corrected one −0.017: about neutral.</p>" +
     take("US funds still prefer Bitcoin. The Coinbase premium is no proof of weak US demand."), "Farside Investors (flows), CryptoQuant and own arithmetic (premium).")
page(4, "04 Options", "The big puts sit far below the price.",
     tbl(["ETH options on Deribit", "Value"], [["Puts between 1,000 and 1,400, four strikes", "188K contracts"], ["Largest call wall", "2,000"], ["Range priced until 29 January, about 2 chances in 3", "1,293 to 1,856"], ["Expiry of Friday 1 January, 08:00 UTC", "about 91,000 contracts"], ["Max pain of that expiry", "$1,530"]]) +
     tbl(["One-month implied volatility", "Value"], [["Monday", "65.6"], ["Tuesday", "64.0"], ["Now", "62.3"]]) +
     "<p>The four strikes hold over a third of all ETH puts. In Bitcoin half of the large trades bought puts; in Ether this is not seen.</p>" +
     take("Volatility has been falling since Monday. Nobody rushes for cover."), "Deribit.")
page(5, "05 On-chain and DeFi", "Bitcoin is under its average cost, and staked ETH is coming back.",
     tbl(["Bitcoin", "Price"], [["Average holder cost", "$49,366"], ["Long-term holders' cost, the next on-chain level", "$46,293"]]) +
     "<p>BTC closed below its average holder cost for the fourth day.</p>" +
     tbl(["ETH staking line", "24 December", "29 December"], [["Waiting to leave", "1.33M", "1.15M"]]) +
     tbl(["DeFi, 06:22 UTC", "Value"], [["Aave borrow rate, USDC", "4.52%"], ["Aave borrow rate, WETH", "1.88%"], ["Lido staking yield", "2.42%"]]) +
     "<p>Staked ETH rose by 39,534 in one day. The coins of the operator that moved are coming back.</p>" +
     take("The drop in staked ETH was one operator moving coins, not a run."), "LookIntoBitcoin, BGeometrics, validatorqueue.com, DefiLlama.")
page(6, "06 Tonight: the Fed minutes", "The loudest document is usually a quiet hour for ETH.",
     tbl(["ETH in the hour of the minutes", "Value"], [["Releases checked since 2021", "46"], ["Typical move", "0.45%"], ["Same hour on other Wednesdays", "0.37%"], ["Hours that stayed under 1%", "83%"], ["Largest exception, May 2021", "5.9%"]]) +
     "<p>The minutes come out today at 19:00 UTC. The market prices a rate hike in January with 85%.</p>" +
     take("A quiet hour is the normal case. The one large exception is why it is not a promise."), "Hourly ETH prices from Binance, own test; CME FedWatch.")
page(7, "07 Global macro", "Yields, the dollar and the yen all press the same way.",
     tbl(["10-year yield", "Close"], [["United States", "5.07%"], ["Germany", "3.28%"], ["Japan", "2.78%"], ["China", "1.53%"]]) +
     tbl(["Stocks, Tuesday", "Change"], [["S&amp;P 500", "−0.3%"], ["Nasdaq", "−0.6%"]]) +
     tbl(["Dollar and bonds", "Value"], [["Dollar index, a 22-month high", "106.8"], ["USD/JPY", "162.8"], ["US bonds (AGG), time below their peak", "76 months"]]) +
     take("With the US 10-year above 5%, waiting in dollars pays well. That is the slow weight on crypto."), "Eastmoney, CNBC, Yahoo Finance. Closes of 29 December.")
page(8, "08 Levels and what comes next", "Neutral between 1,520 and 1,624.",
     tbl(["ETH level", "Meaning"], [["1,664", "The first target after a daily close above 1,624"], ["1,624", "High of 25 December; a daily close above it breaks upward"], ["1,613", "The wall: the Fibonacci 0.618 line of the last fall and the 50-day average meet here"], ["1,520", "The floor: the lows of 24, 28 and 29 December stopped here; a daily close below it is a break"], ["1,498", "The first level under the floor"], ["1,467 to 1,480", "Weak support, the busiest price of the last 30 days"], ["1,303", "Below it the pattern of higher highs and higher lows since 5 December is broken"]], left=2) +
     "<p>The rise has three legs, A, B and C, not five. That reads as a rebound until 1,624 breaks. These tools show what many traders look at. They do not predict.</p>" +
     closing("Bottom line: short term neutral while ETH closes between 1,520 and 1,624. A close above opens 1,664. A close below opens 1,498, then 1,467 to 1,480. Long term constructive."), "Coinbase daily candles; DefiUp analysis.")
