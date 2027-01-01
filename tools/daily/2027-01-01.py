META = dict(title="Bond Shock on New Year's Eve: Bitcoin Under $50,000",
 dek="The crypto jump lasted one night. The US bond market broke on the last day of the year, the buyers left, and Bitcoin is back under $50,000. ETH holds better.",
 keys=["The US 10-year yield went from 5.06% to 5.20% in one day. ETH and Bitcoin each lost about 3.5% between 14:00 and 18:00 UTC.",
  "The buyers left. Net spot buying of Bitcoin was +$273M the day before, and −$6.5M after.",
  "ETH closed the year at 1,597, under our line of 1,604. The break of the range failed.",
  "No direction between 1,566 and 1,645. The bond market decides first."])
page(1, "01 The day in numbers", "Bitcoin is the weaker coin, ETH holds its week.",
     prices() + tbl(["1 January, 15:39 UTC", "Price", "24 hours", "7 days"], [["ETH", "$1,612", "−0.6%", "+2.8%"], ["BTC", "$48,890", "−2.6%", "−0.8%"], ["ETH/BTC", "0.03297", "+2.0%", "–"]]) +
     "<p>The two charts show the same story: a jump in the night of 30 December, and a fall on the afternoon of 31 December that took it back. Bitcoin gave up the whole week. ETH did not.</p>" +
     take("After the shock ETH kept its gain of the week and Bitcoin lost it."), "Coinbase (prices).")
page(2, "02 What moved the market", "Government bonds, not crypto, ended the jump.",
     "<p>On 31 December the US 10-year yield went from 5.06% to 5.20% in one day. Between 14:00 and 18:00 UTC ETH and Bitcoin each lost about 3.5%. When a government bond pays more, money has less reason to take risk.</p>" +
     tbl(["Also in the news", "What it means"], [["Oil rose 7% on 31 December: reports said the US weighs new strikes on Iran. Overnight the US president said nothing is imminent", "ETH gained 0.4% in that hour. The risk is smaller, not gone"], ["Relay stopped its bridge on all chains after a suspected $10.9M theft", "The company says user funds are safe"], ["An Ethereum Foundation researcher asks users to leave Tornado Cash, RAILGUN and Privacy Pools, about $500M", "It is his own view, and no proof is public"]], left=2) +
     take("This fall came from the bond market. Crypto had no bad news of its own of that size."), "Yahoo Finance, Coinbase, Reuters, Bloomberg, Cointelegraph.")
page(3, "03 ETF flows", "US funds did not follow the jump.",
     '<div class="cp">' + chart("daily/2027-01-01/c_etf_eth.svg") + chart("daily/2027-01-01/c_etf_btc.svg") + "</div>" +
     tbl(["Trading day", "BTC ETFs, $M", "ETH ETFs, $M"], [["Monday 28 December", "+148", "−10"], ["Tuesday 29 December", "−13", "−20"], ["Wednesday 30 December", "+53", "+22"], ["Thursday 31 December", "−32", "−19"], ["Four trading days", "+156", "−27"]]) +
     "<p>Money left both groups on the last day of the year. For US Bitcoin ETFs the whole year 2026 ends at −$7.3B. It is the first year with net outflows.</p>" +
     take("Bitcoin funds still took in money this week. Ether funds lost some."), "Farside Investors; the yearly sum is from Cointelegraph, from Farside data.")
page(4, "04 Why did the jump fail?", "It needed real buyers, and they left.",
     tbl(["Bitcoin", "The jump", "The fall"], [["Net spot buying in one day", "+$273M", "−$6.5M"], ["Price gap between Coinbase and other exchanges", "−0.02%", "−0.16%"]]) +
     "<p>The price gap shows who leads. When Bitcoin is cheaper on Coinbase than elsewhere, US sellers are in front. That gap became much wider on 31 December.</p>"
     "<p>There is good news too. The borrowed part of the rise is gone: ETH futures fell 4.4% in coins, and the leverage ratio went from 0.729 to 0.699. Yesterday's note said that a rise on borrowed money needs real buyers to hold.</p>" +
     take("The market is lighter than before the jump. A new rise needs US buyers back."), "Cryptometer (spot flows), CryptoQuant (price gap, futures, leverage ratio).")
page(5, "05 Options", "Fear came for one night. The cover for January stays.",
     tbl(["ETH options on Deribit", "Value"], [["New puts for 29 January in one day", "23,509"], ["All puts for 29 January", "229K"], ["Share of all ETH puts at 1,000, 1,200, 1,300 and 1,400", "42%"], ["Volatility index DVOL, peak and now", "68 and 63"], ["Range priced until 29 January, about 2 chances in 3", "1,343 to 1,881"], ["Gamma line", "1,578"]]) +
     "<p>A put pays when the price falls, so it works like insurance. The new puts for 29 January are the most in one day since 21 December. Part of it is probably a spread, a structure with a limited gain and a limited loss, and not a plain bet on a crash.</p>"
     "<p>Under the gamma line the hedging of dealers can speed a fall up. This rests on the usual assumption about dealers.</p>" +
     take("The price of cover fell again, but the cover that was bought is still open."), "Deribit.")
page(6, "06 On-chain and DeFi", "Bitcoin is back under the average cost of its holders.",
     "<p>Bitcoin closed the year almost exactly on the average cost of its holders, $49,278. Now it is below. Recent buyers no longer sell at a loss on average.</p>" +
     tbl(["ETH staking line", "ETH"], [["Waiting to leave", "1.13M"], ["Waiting to enter", "5.8K"]]) +
     tbl(["Dollars and DeFi", "Value"], [["Stablecoins on Binance", "$34.5B"], ["Change in one day", "−$0.2B"], ["Aave borrow rate, USDC", "4.54%"], ["Aave borrow rate, WETH", "1.88%"], ["Lido staking yield", "2.53%"]]) +
     take("Almost nobody waits to start staking. The line to leave is long, but it can only leave slowly."), "BGeometrics, CryptoQuant, validatorqueue.com, DefiLlama.")
page(7, "07 Global macro", "The gap between US and Chinese yields is the widest in our data.",
     tbl(["10-year yield", "Close"], [["United States", "5.20%"], ["Germany", "3.29%"], ["Japan", "2.79%"], ["China", "1.56%"]]) +
     tbl(["Stocks, Thursday", "Change"], [["S&amp;P 500", "−0.9%"], ["Nasdaq", "−1.0%"]]) +
     tbl(["Dollar and bonds", "Value"], [["Dollar index", "107.4"], ["USD/JPY", "162.6"], ["US bonds (AGG), time below their peak", "77 months"], ["Priced chance of a January hike", "90%"]]) +
     "<p>Our data on US and Chinese yields starts in 2002, and the gap was never wider. Dollars earn more at home, and that pulls money away from risk.</p>"
     "<p>What happened after earlier jumps of this kind? We found 59 since 2021. A week later ETH was 1.5% lower on average, against +0.7% in an average week.</p>" +
     take("A jump in yields is a weak headwind for ETH, not a rule."), "Yahoo Finance, Eastmoney, CNBC, CME FedWatch; own test. Closes of 31 December.")
page(8, "08 Levels and what comes next", "Two lines decide: 1,645 and 1,566.",
     tbl(["ETH level", "Meaning"], [["1,715", "The next line after 1,672"], ["1,659 to 1,672", "The area that opens after a daily close above 1,645"], ["1,645", "The 30-day breakout line; only a daily close above it counts"], ["1,613", "Fibonacci 0.618 of the last fall; the price is on it now"], ["1,560 to 1,570", "The busiest price of 30 days, the last shelf before 1,520; a daily close below 1,566 clears the way"], ["1,520", "A close below it ends the idea"], ["1,303", "Below it the pattern of higher highs and higher lows since 5 December is broken"]], left=2) +
     "<p>Yesterday we said that a close under 1,604 means the break failed and opens 1,520. ETH closed the year at 1,597. The rise still has three legs, A, B and C, not five. These tools do not predict.</p>"
     "<p>Next on the calendar is Friday 8 January: 56K ETH options expire at 08:00 UTC, and the US jobs report comes at 13:30 UTC.</p>" +
     closing("Bottom line: no direction between 1,566 and 1,645. The bond market decides first. Bitcoin is the weaker coin: under 48,600, today's low, the next large group of longs sits near 47,500. Long term constructive."), "Coinbase daily candles; DefiUp analysis.")
