META = dict(title="$11B in Crypto Options Expire on Christmas",
 dek="The headline is $11 billion, the real value about $0.64 billion. ETH touched $1,602 on a short squeeze and slipped back under its range top.",
 keys=["Options worth $11 billion on paper expire on Christmas morning; their real value is about $0.64 billion.",
  "ETH touched $1,602 on a short squeeze: 89% of the positions closed in that hour were shorts.",
  "Max pain is too far away to pull the price in one day.",
  "Leverage is leading and spot buyers have not confirmed the rise yet."])
page(1, "01 The day in numbers", "ETH and Bitcoin gain more than 6% in a day.",
     prices() + tbl(["24 December, 15:38 UTC", "Price", "24 hours", "From Wednesday's low", "7 days"], [["ETH", "$1,579", "+6.2%", "+6.6%", "+8.1%"], ["BTC", "$49,270", "+6.5%", "+6.9%", "+8.7%"], ["ETH/BTC", "0.03205", "−0.3%", "–", "–"]]) +
     take("Both coins rise together; ETH does not lead this time."), "Coinbase.")
page(2, "02 What moved the market", "A squeeze lifted ETH to $1,602 in half an hour.",
     news([["23 Dec, evening", "The US and China extended their trade truce by six months, to July 10, 2027 (AP); China confirmed it on 24 December", "–"], ["24 Dec, 14:45 to 15:15", "A squeeze: $102M of leveraged positions closed in one hour, 89% of them shorts (CoinGlass)", "ETH to $1,602, BTC to $49,874"], ["24 Dec, early US trading", "S&amp;P 500 +0.6% after +0.8% yesterday (Yahoo Finance); early close at 18:00", "–"]]) +
     "<p>WTI oil is near $81 after a 3.6% drop yesterday, as Trump says he has no immediate plans to attack Iran. No single cause of the squeeze is proven.</p>" +
     take("Better news on trade and oil helped, but closing shorts did the lifting."), "AP, CoinGlass, Yahoo Finance; prices from Coinbase.")
page(3, "03 ETF flows", "A quiet day before Christmas.",
     etf() + "<p>Bitcoin funds took in $20M on 23 December, and Ether funds lost $14M.</p>" +
     take("ETF money is not behind this rise yet."), "Farside Investors.")
page(4, "04 The expiry", "$11 billion on paper, $0.64 billion in reality.",
     tbl(["Friday 25 Dec, 08:00 UTC, Deribit", "BTC", "ETH"], [["Size on paper", "$9.63B", "$1.37B"], ["What the contracts are worth now", "$567M", "$76M"], ["Calls far above the market", "84% at 60,000 or higher", "78% at 2,000 or higher"], ["Puts in the money", "50%", "44%"], ["Max pain", "60,000", "1,770"], ["Distance from the price", "21.8%", "12.1%"]]) +
     "<p>About 40% of all open BTC and ETH options expire at once. Their real value is about 6 cents per dollar of the headline, and 95% of it sits in puts. The calls are old hopes with an end date.</p>"
     "<p>Saturday's trap: ETH's put/call ratio will jump from about 0.58 to 0.75. That is not new fear; old calls simply leave the book.</p>" +
     take("Max pain is too far away to pull the price in one day. Do not read the new put/call ratio as fear."), "Deribit; DefiUp calculation.")
page(5, "05 Options and leverage", "New positions are being opened, and options expect a calm weekend.",
     tbl(["Indicator", "Value"], [["ETH open interest today, in ETH", "+5.2%"], ["Liquidated in 24h (share of shorts)", "$303M (86%)"], ["DVOL, ETH | BTC", "70.8 | 63.8"], ["ETH at-the-money IV, 25 Dec | 27 Dec", "59.8 | 52.0"], ["Expected ETH move to Friday 08:00 UTC", "about ±$41"], ["Put premium over calls, 25-delta, ETH | BTC", "5.0 | 9.3 points"]]) +
     take("Shorts were hit, but fresh leverage is taking their place."), "CryptoQuant, CoinGlass, Deribit, Laevitas.")
page(6, "06 On-chain and DeFi", "US spot buyers have not confirmed the rise.",
     tbl(["Indicator", "Value"], [["Coinbase premium index, ETH, 23 Dec", "−0.126"], ["ETH moved onto exchanges on 23 Dec, net", "56K ETH"], ["BTC short-term holder SOPR, 23 Dec", "0.944"], ["MVRV, ETH | BTC", "0.80 | 0.95"], ["Crypto Fear &amp; Greed (yesterday)", "13 (10)"]]) +
     tbl(["DeFi, 06:24 UTC", "Value"], [["Aave borrow rate, USDC", "4.56%"], ["Aave borrow rate, WETH", "1.91%"], ["stETH against ETH", "−0.07%"]]) +
     take("Recent buyers were still selling at a loss on 23 December, and coins moved onto exchanges."), "CryptoQuant, Coin Metrics, LookIntoBitcoin, DefiLlama.")
page(7, "07 Global macro", "Stocks are calm, yields are high.",
     tbl(["23 Dec closes", "Value"], [["10-year yield, United States", "5.03%"], ["10-year yield, Japan", "2.73%"], ["10-year yield, China", "1.52%"], ["S&amp;P 500", "+0.8%"], ["Nasdaq", "+1.1%"], ["Stock fear gauge (VIX)", "15.7"], ["Dollar index | USD/JPY", "106.4 | 161.83"], ["Odds of a Fed hike on 27 Jan (CME FedWatch)", "85.0%"], ["US bonds (AGG), time below their peak", "76 months"]]) +
     take("The stock market is relaxed into the holiday; US markets are closed on Friday."), "Market closes, CME FedWatch.")
page(8, "08 Levels and what comes next", "A daily close above 1,589 would change the picture.",
     tbl(["ETH level", "Meaning"], [["1,618–1,630", "Third zone above"], ["1,602–1,609", "Today's high and just above it"], ["1,589", "Range top"], ["1,552, then 1,490", "Levels below"]], left=2) +
     closing("Bottom line: the move is real, but leverage is leading and spot is not confirming yet. From Saturday, watch where new money goes in January, not the put/call ratio. Short term cautiously positive, long term constructive."), "DefiUp analysis.")
