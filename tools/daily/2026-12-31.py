META = dict(title="Bitcoin Back Above $50,000, ETH Follows on Leverage",
 dek="Short sellers were wiped out overnight and ETH reached $1,659. But Bitcoin rose on real spot buying, Ether mostly on borrowed money. Tonight's close decides.",
 keys=["Bitcoin is back above $50,000 and ETH reached $1,659, its highest price since 3 December. $515M of short bets were closed by force.",
  "The two coins did not rise the same way: $273M of net spot buying in Bitcoin, $2.8M in Ether. The leverage ratio of Ether is the highest of the month.",
  "Options do not show fear. Cover against a fall got cheaper while the price rose.",
  "A daily close above 1,624 confirms the break of ETH. A close below 1,604 means it failed."])
page(1, "01 The day in numbers", "Bitcoin leads, and ETH leaves its old range.",
     prices() + tbl(["31 December, 09:40 UTC", "Price", "24 hours", "7 days"], [["ETH", "$1,632", "+3.8%", "+4.0%"], ["BTC", "$50,861", "+4.5%", "+5.5%"], ["ETH/BTC", "0.03209", "−0.7%", "–"]]) +
     "<p>The jump came in the night. ETH reached $1,659, its highest price since 3 December, and then gave a part of it back.</p>" +
     take("Bitcoin did better than Ether, on the day and over the week."), "Coinbase (prices).")
page(2, "02 What moved the market", "A quantum agreement, a quiet Fed hour and a jump in oil.",
     "<p>Two groups of Bitcoin developers moved closer on the quantum upgrade. No coins are frozen and there is no date yet. It is the best fitting reason for the night, not a proven one.</p>"
     "<p>The Fed minutes were hawkish: almost all see more hikes. ETH moved 0.1% in that hour. Yesterday's note said that it is usually a quiet one.</p>" +
     tbl(["Also in the news", "What it means"], [["Oil is up 5% on reports that the US weighs new strikes on Iran", "More inflation pressure, a headwind for crypto"], ["Copper is up 12% before a 15% US tariff", "The same pressure from another side"], ["The co-founder of Bittensor promises to repay users after the $39M hack", "A promise, not yet a payment"]], left=2) +
     take("The good news was Bitcoin's own. The bad news, oil and the tariff, came from outside and has not hit crypto yet."), "CoinDesk, Bloomberg, Reuters, FT, Cointelegraph, Coinbase.")
page(3, "03 ETF flows", "Both turned positive before the jump, not after it.",
     '<div class="cp">' + chart("daily/2026-12-31/c_etf_eth.svg") + chart("daily/2026-12-31/c_etf_btc.svg") + "</div>" +
     tbl(["Trading day", "BTC ETFs, $M", "ETH ETFs, $M"], [["Wednesday 23 December", "+20", "−14"], ["Thursday 24 December", "+282", "+36"], ["Monday 28 December", "+148", "−10"], ["Tuesday 29 December", "−13", "−20"], ["Wednesday 30 December", "+53", "+22"], ["Five trading days", "+490", "+15"]]) +
     "<p>These flows are from Wednesday, before the price moved in the night. The number of today shows if US funds follow the price.</p>" +
     take("US funds still prefer Bitcoin, by a wide margin."), "Farside Investors.")
page(4, "04 Who bought the jump?", "Bitcoin paid in cash. Ether bought on credit.",
     tbl(["One day", "Bitcoin", "Ether"], [["Net spot buying", "+$273M", "+$2.8M"], ["Open interest without the price effect", "fell 0.4%", "rose 2.4%"], ["What it says", "Shorts left, real buyers came", "Mostly new leverage"]]) +
     "<p>Open interest is the number of futures contracts that are still open. When the price rises and it falls, short sellers are leaving. When both rise, new bets come in, often with borrowed money. The leverage ratio of Ether, 0.729, is the highest of the month.</p>"
     "<p>One number looks better than it is. 162K ETH left the exchanges on 30 December, but nearly all of it left Kraken. That is one place, not a crowd.</p>" +
     take("A rise on borrowed money can go on, but it needs real buyers to hold."), "Cryptometer (spot flows), CryptoKeyhole (open interest), CryptoQuant (leverage ratio, exchange flows).")
page(5, "05 Options", "The price rose and the insurance got cheaper.",
     tbl(["ETH options on Deribit", "Value"], [["One-month gap between puts and calls (skew), yesterday", "5.2"], ["The same gap this morning", "3.7"], ["Puts per call, 24 hours", "1.73"], ["Range priced until 29 January, about 2 chances in 3", "1,348 to 1,917"], ["Expiry of Friday, 08:00 UTC", "about 98,000 contracts"], ["Max pain of that expiry", "$1,540"]]) +
     "<p>1.73 puts per call sounds like fear, but it is not: two large trades made about half of the puts. Small traders bought calls and large trades sold them.</p>" +
     take("Traders pay less for protection than yesterday. Small and large money do not agree on the jump."), "Deribit, Laevitas (skew).")
page(6, "06 On-chain and DeFi", "Bitcoin is above its average cost again, for one day.",
     "<p>BTC closed above its average holder cost, $49,347, for the first time since 25 December. One close is a try. We call it reclaimed after three closes in a row.</p>" +
     tbl(["ETH staking line", "29 December", "Now"], [["Waiting to leave", "1.15M", "1.12M"]]) +
     tbl(["Dollars and DeFi", "Value"], [["Stablecoins on Binance", "$34.7B"], ["Change in one day", "+$0.8B"], ["Aave borrow rate, USDC", "4.11%"], ["Aave borrow rate, WETH", "1.87%"], ["Lido staking yield", "2.31%"]]) +
     take("More dollars wait on the exchange. They can buy, but they do not have to."), "LookIntoBitcoin, validatorqueue.com, CryptoQuant, DefiLlama.")
page(7, "07 Global macro", "Crypto rose against the wind.",
     tbl(["10-year yield", "Close"], [["United States", "5.06%"], ["Germany", "3.29%"], ["Japan", "2.78%"], ["China", "1.56%"]]) +
     tbl(["Stocks, Wednesday", "Change"], [["S&amp;P 500", "−0.8%"], ["Nasdaq", "−0.8%"]]) +
     tbl(["Dollar and bonds", "Value"], [["Dollar index", "107.0"], ["USD/JPY", "162.4"], ["US bonds (AGG), time below their peak", "76 months"], ["Priced chance of a January hike", "85%"]]) +
     take("Oil, copper and the dollar rise together. That keeps inflation and rates high, and it is the main risk for the jump."), "Eastmoney, CNBC, Yahoo Finance, CME FedWatch. Closes of 30 December.")
page(8, "08 Levels and what comes next", "Tonight's close at 1,624 decides.",
     tbl(["ETH level", "Meaning"], [["1,715", "The next line above 1,672"], ["1,659 to 1,672", "Last night's high and the next group of short liquidations"], ["1,624", "High of 25 December; the close at 00:00 UTC decides if this is a break"], ["1,604 to 1,613", "The 50-day average and the Fibonacci 0.618 line; a daily close below 1,604 means the break failed"], ["1,520", "The floor of the old range"], ["1,303", "Below it the pattern of higher highs and higher lows since 5 December is broken"]], left=2) +
     "<p>The rise still has three legs, A, B and C, with a new high in C, not five. These tools show what many traders look at. They do not predict.</p>" +
     closing("Bottom line: a daily close above 1,624 confirms the break. A close below 1,604 means it failed and opens 1,520. Oil and the dollar are the headwind. Long term constructive."), "Coinbase daily candles; DefiUp analysis.")
