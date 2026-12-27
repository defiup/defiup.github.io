META = dict(title="ETH breaks out of its December box",
 dek="ETH reached $1,561 (+8.5% in 24h), above the $1,538 top of the range that had held since Dec 9, with stocks, the tokenisation story and ETF inflows behind it.",
 keys=["ETH rose 8.5% in 24 hours to $1,561, above the $1,538 range top that had held since 9 December.",
  "Three things stood behind it: stocks, the tokenisation story and ETF inflows.",
  "Ether ETFs took in $92M in two days; Bitcoin ETFs had their first inflow after six outflow days.",
  "Open interest is unusually high, so the move is still fragile."])
page(1, "01 The day in numbers", "ETH reaches $1,561, up 8.5% in 24 hours.",
     prices() + tbl(["19 December, 12:45 UTC", "Price", "24 hours", "7 days"], [["ETH", "$1,561", "+8.5%", "+6.9%"], ["BTC", "$47,103", "+5.9%", "−1.1%"], ["ETH/BTC", "0.03314", "+2.5%", "–"]]) +
     "<p>ETH started from a $1,425 low and is now above $1,538, the top of the range that had held since 9 December.</p>" +
     take("ETH leads the market on the day and on the week."), "CoinGecko, Coinbase.")
page(2, "02 What moved the market", "Tokenised shares and a third up day in stocks.",
     news([["18 Dec, 16:53", "Ethereum developers drop 20 upgrade proposals to put post-quantum security first (The Block)", "6 hours: ETH +2.1%"], ["17:40", "BTC back above $45K after Japan lifts rates to a 31-year high (Cointelegraph)", "the yen stayed weak"], ["19:09 to 22:09", "SEC staff lets Bullish and Equiniti turn shares into tokens (CoinDesk, The Block)", "6 hours after 20:42: ETH +4.2%, BTC +1.0%"], ["~21:40", "US stocks rise for a third day as confidence in the AI trade returns (Bloomberg, WSJ)", "VIX 17.4"]]) +
     take("Tokenised shares are an Ethereum story first, and the price reacted that way."), "The Block, Cointelegraph, CoinDesk, Bloomberg, WSJ.")
page(3, "03 ETF flows", "Two inflow days for Ether, and the first for Bitcoin after six outflows.",
     etf() + "<p>Ether funds took in $92M in two days. Bitcoin funds had a small inflow of $13M, the first after six outflow days.</p>" +
     take("Ether funds are confirming the move; Bitcoin funds have only stopped bleeding."), "Farside Investors.")
page(4, "04 Options and leverage", "Volatility did not jump with the price.",
     tbl(["Indicator", "Value"], [["ETH perp open interest, 4 exchanges", "6.12M ETH (+6.6% in 7 days)"], ["1-year z-score of open interest", "+3.1"], ["Binance ETH taker net buying, 18 Dec, share of volume", "+2.0%"], ["Funding, 7-day annualised (17 Dec), BTC", "+3.6%"], ["Funding, 7-day annualised (17 Dec), ETH", "+3.2%"], ["ETH DVOL (24 hours ago)", "72.1 (72.9)"], ["Premium for selling a 60-day 0.25-delta put", "86th percentile"]]) +
     "<p>Downside protection still ranks at the 85th percentile: the options market does not fully trust the breakout.</p>" +
     take("Part of this rally is new leverage."), "Exchange data, Deribit; DefiUp calculation.")
page(5, "05 DeFi on Ethereum", "The stress in staked ETH has eased.",
     tbl(["Rate, 05:58 UTC", "Borrow", "Supply"], [["Aave USDC (utilisation 82.1%, yesterday 81.0%)", "4.38%", "3.23%"], ["Aave WETH", "2.00%", "1.45%"]]) +
     "<p>stETH trades 0.06% below ETH, against 0.09% below it a week ago.</p>" +
     take("Lending markets are calm and staked ETH trades close to par again."), "DefiLlama.")
page(6, "06 On-chain check", "Three CryptoQuant calls from 12 December, one week later.",
     tbl(["The call", "Our verdict", "Why"], [["\"Biggest BTC long liquidations since 2021\"", "Still open", "BTC closed at $43,989 on 16 Dec and is back at $47,103"], ["\"Spot buyers took the lead\"", "Partly right", "The 5 Dec low held, but the Coinbase premium stayed negative all week"], ["\"Explosive rally likely\"", "Wrong so far", "BTC is up about 1% in a week"]], left=3) +
     tbl(["Valuation", "ETH", "BTC"], [["MVRV", "0.81", "0.92"]]) +
     take("After a week, none of the three calls was fully right. It is a value zone, but there is no timing signal."), "CryptoQuant, Coin Metrics; DefiUp check.")
page(7, "07 Global macro", "Two hikes and one hold, and stocks still rose.",
     tbl(["10-year yield, 18 Dec close", "Value"], [["United States", "4.98%"], ["Japan", "2.70%"], ["China", "1.51%"]]) +
     tbl(["This week", "Result"], [["Bank of Japan", "up to 1.50%"], ["ECB", "up to 2.75%"], ["Bank of England", "held at 4%"], ["Chip stocks (SOX), 5 days", "+11.2%"], ["Stock fear gauge (VIX)", "17.4"], ["Dollar index | USD/JPY", "106.3 | 161.8"], ["US bonds (AGG), time below their peak", "76 months"]]) +
     take("Risk appetite is back in stocks despite tighter money."), "Market closes; central bank statements.")
page(8, "08 Levels and what comes next", "The breakout needs a daily close above 1,538.",
     tbl(["ETH level", "Meaning"], [["1,600", "Next level above"], ["1,538", "Range top; a daily close above it is the first structural turn"], ["1,507", "Support below"]], left=2) +
     "<p>Next on the calendar: US PCE inflation and Q3 GDP on Wednesday 23 December, 13:30 UTC.</p>" +
     closing("Bottom line: ETH leads with stocks, the tokenisation story and ETF inflows. With leverage this high, the move is still fragile. Short term constructive, long term a value zone."), "DefiUp analysis; Bureau of Economic Analysis calendar.")
