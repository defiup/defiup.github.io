META = dict(title="ETH Is Back on the $1,520 Line",
 dek="Sunday's rise to $1,615 was built on futures, and on Monday morning the market took it back. Tonight's daily close decides whether the line holds.",
 keys=["ETH rose to $1,615 on Sunday with more futures and no extra spot volume, then fell back to $1,520.53 on Monday morning.",
  "$187.7M of long positions were liquidated in 24 hours across the whole market, $57.6M of them in ETH.",
  "Mt. Gox moved 34,358 BTC to new addresses. That is not a sale; coins arriving at an exchange would be the warning sign.",
  "A daily close below 1,520 opens 1,462 to 1,477; a daily close above 1,624 breaks upward."])
page(1, "01 The day in numbers", "ETH gives back the holiday rise.",
     prices() + tbl(["28 December, 08:45 UTC", "Price", "24 hours", "7 days"], [["ETH", "$1,534", "−4.0%", "+3.1%"], ["BTC", "$48,159", "−3.2%", "+6.4%"], ["ETH/BTC", "0.03186", "−0.8%", "–"]]) +
     take("Both coins are still higher than a week ago, but ETH is testing the line that matters."), "Coinbase.")
page(2, "02 What moved the market", "A chip law, an attack on the Fed, and very old coins.",
     news([["00:07", "Trump will not sign a bill that limits chip exports to China, but lets it become law. He called it \"bad and dangerous\". Asian stocks fell, and ETH slid until 03:00", "ETH $1,578 to $1,558"], ["02:36", "Trump calls the Federal Reserve \"the most dangerous enemy\"; the Fed's rate is 4.00% to 4.25%", "–"], ["04:27", "Mt. Gox moves 34,358 BTC ($1.66B) to new addresses, its first move since 2 June; the owner of the new addresses is not known. The story spread between 07:00 and 08:00", "ETH hit $1,520"], ["Christmas weekend", "13 crypto projects were hacked in three days, for more than $8M, on top of the Coinbase theft of about $86M", "–"]]) +
     take("The steepest hour came as the Mt. Gox story spread. That is timing, not proof of a cause."), "CoinDesk, The Block, Cointelegraph; prices from Coinbase.")
page(3, "03 ETF flows", "One good Thursday saved Christmas week.",
     tbl(["Trading day", "BTC ETFs, $M", "ETH ETFs, $M"], [["Monday 21 December", "−217", "+27"], ["Tuesday 22 December", "−77", "−33"], ["Wednesday 23 December", "+20", "−14"], ["Thursday 24 December", "+282", "+36"], ["Christmas week", "+8", "+17"]]) +
     "<p>ETH ETFs hold 5.03M ETH at an average entry of $2,892, so the average holder is 47% under water. The Coinbase premium for ETH was −0.081 on Sunday, which means US buyers were in no hurry.</p>" +
     take("US funds trade today at 14:30 UTC for the first time in four days. That is the first real test of demand after the fall."), "Farside Investors (flows), CryptoETF (holdings and entry price), CryptoQuant (premium).")
page(4, "04 A rise built on futures", "Price and leverage went up on Sunday. Spot volume did not.",
     tbl(["Sunday 27 December, ETH", "Change in a day"], [["Open interest, in coins", "+1.6%"], ["Futures volume on Binance", "+25%"], ["Spot volume on Binance", "−0.1%"]]) +
     "<p>For every $1 of futures only $0.06 traded in spot. When price and open interest rise and spot volume stands still, borrowed money made the move, and borrowed money leaves quickly.</p>" +
     tbl(["Monday 28 December, last 24 hours", "Longs liquidated"], [["ETH", "$57.6M"], ["Whole market", "$187.7M"]]) +
     "<p>So far today more ETH left exchanges than arrived. This was a futures clean-out, not a rush to sell coins.</p>" +
     take("Before trusting a rise, check whether spot volume rises with it."), "CryptoQuant, Binance, CryptoKeyhole.")
page(5, "05 Options and leverage", "The market pays for a move, not for a crash.",
     tbl(["Indicator", "ETH", "BTC"], [["Options volume against Sunday", "3.6x", "6.8x"], ["DVOL", "69.1", "64.5"], ["DVOL, change in points", "+2.2", "+3.1"], ["Put/call ratio", "0.77", "0.79"]]) +
     "<p>Bitcoin traders bought 45,000 and 40,000 puts for 1 January. ETH traders still bought 1,620 calls for tomorrow and Wednesday. Puts gained only a little on calls.</p>" +
     tbl(["ETH liquidation clusters", "Price"], [["Above", "1,619 to 1,632"], ["Below", "1,513 to 1,521"]]) +
     take("Movement became more expensive. Fear of a crash did not."), "Deribit (08:01 UTC), CoinGlass (07:59 UTC).")
page(6, "06 On-chain and DeFi", "Bitcoin is below its average cost again, and fewer ETH wait to leave staking.",
     tbl(["Bitcoin", "Price"], [["Average holder cost", "$49,505"], ["Long-term holders' cost, the next on-chain level", "$46,427"]]) +
     "<p>BTC closed below its average holder cost for the second day.</p>" +
     tbl(["ETH staking line", "24 December", "28 December"], [["Waiting to leave", "1.33M", "1.15M"], ["Waiting to join", "–", "97.8K"]]) +
     tbl(["DeFi, 06:43 UTC", "Value"], [["Aave borrow rate, USDC", "4.54%"], ["Aave borrow rate, WETH", "1.90%"], ["Lido staking yield", "2.18%"]]) +
     take("Borrowing dollars still costs about twice what staking pays, so leverage loops lose money."), "LookIntoBitcoin, validatorqueue.com, DefiLlama.")
page(7, "07 Global macro", "Money moved from chip stocks into US bonds.",
     tbl(["10-year yield", "Close"], [["United States", "5.04%"], ["Germany", "3.26%"], ["Japan", "2.72%"], ["China", "1.55%"]]) +
     tbl(["Monday morning", "Change"], [["Asian stocks", "−0.5%"], ["Korea", "−1.0%"], ["S&amp;P futures", "−0.3%"], ["Nasdaq futures", "−0.6%"]]) +
     tbl(["Dollar and risk", "Value"], [["Dollar index | USD/JPY", "106.4 | 161.92"], ["Stock fear gauge (VIX)", "14.8"], ["US bonds (AGG), time below their peak", "76 months"]]) +
     take("The next macro date is the Fed minutes on Wednesday 30 December, 19:00 UTC."), "Eastmoney, CNBC, Yahoo Finance, CoinDesk. Closes: US 24 December; Japan, China and Germany 25 December.")
page(8, "08 Levels and what comes next", "Neutral between 1,520 and 1,624.",
     tbl(["ETH level", "Meaning"], [["1,624", "Christmas Day high; a daily close above it breaks upward"], ["1,520", "Christmas Eve low, tested this morning at $1,520.53; a daily close below it is a break"], ["1,490", "20-day average"], ["1,462 to 1,477", "Weak support, the busiest price of the last 30 days"], ["1,241", "December low; a drop below ends this rebound"]], left=2) +
     "<p>A touch is not a break. Only the close at 00:00 UTC counts.</p>" +
     closing("Bottom line: short term neutral while ETH closes between 1,520 and 1,624. A close below opens 1,462 to 1,477. Long term constructive. The first real test is today at 14:30 UTC, when US stocks and funds trade for the first time in four days."), "Coinbase daily candles; DefiUp analysis.")
