META = dict(title="ETH pushes to the top of its range while BTC lags",
 dek="A 6.1% climb from $1,413 to $1,499, most of it at the US stock open. The Bank of Japan hiked without a yen shock; leverage is rising with price.",
 keys=["ETH climbed 6.1% from its $1,413 low to $1,499, most of it with the US stock open.",
  "The Bank of Japan hiked to 1.50% and the yen barely moved: no carry-trade shock.",
  "Ether ETFs took in $49M on 17 December; Bitcoin funds lost $89M, the smallest outflow of the week.",
  "Part of the rally is leverage: Binance ETH open interest rose 5.1% in a day."])
page(1, "01 The day in numbers", "ETH leads, Bitcoin lags.",
     prices() + tbl(["18 December, 20:08 UTC", "Price", "24 hours", "7 days"], [["ETH", "$1,499", "+0.8%", "+3.8%"], ["BTC", "$45,657", "−0.4%", "−2.2%"], ["ETH/BTC", "0.03284", "+1.2%", "–"]]) +
     "<p>Most of ETH's climb came with the US stock open: +4.9% from 14:00 to 16:00 UTC.</p>" +
     take("ETH is moving with stocks; Bitcoin is not."), "Deribit index, Coinbase.")
page(2, "02 What moved the market", "Stocks lifted ETH; Japan's hike passed without a shock.",
     news([["17 Dec, 20:22", "JPMorgan says quantum fears turn BTC traders \"extremely bearish\" (The Block)", "6 hours: ETH −2.7%, BTC −2.1%"], ["18 Dec, 00:18", "Block agrees to a $964M penalty over Cash App AML failures (Cointelegraph)", "1 hour: ETH −1.4%, BTC −2.5%"], ["18 Dec, ~03:00", "The Bank of Japan hikes to 1.50%, its third hike this year (FXStreet)", "the yen barely moved"]]) +
     "<p>US stocks rallied for a third day with all 11 S&amp;P sectors up, after Thursday's S&amp;P +3.2% and Nasdaq +4.1% (Yahoo Finance, Quartz).</p>" +
     take("The feared carry-trade shock did not come, and the stock rally did the rest."), "The Block, Cointelegraph, FXStreet, Yahoo Finance, Quartz.")
page(3, "03 ETF flows", "Ether funds turn positive; Bitcoin's outflow shrinks.",
     etf() + "<p>Bitcoin funds have now lost money six days in a row, but the last day was the smallest. Ether funds took in $49M on 17 December.</p>" +
     take("Money is still leaving Bitcoin funds, but the pressure eased on the last day."), "Farside Investors.")
page(4, "04 Options and leverage", "Part of this rally is leverage.",
     tbl(["Indicator", "Value"], [["Binance ETH perp open interest", "2.84M ETH (+5.1% since 17 Dec)"], ["1-year z-score of open interest", "+3.1"], ["Funding, 7-day annualised, BTC", "+3.2%"], ["Funding, 7-day annualised, ETH", "+1.7%"], ["ETH DVOL (24 hours ago)", "70.2 (70.4)"], ["1-month at-the-money calls, percentile of the past year", "2nd"], ["Premium for selling 90-day 0.25-delta puts", "86th percentile"]]) +
     "<p>Funding is low, so longs are not crowded yet. Calls are cheap and puts are still well paid.</p>" +
     take("With open interest this high, a rejection at the top of the range could be sharp."), "Binance, Deribit; DefiUp calculation.")
page(5, "05 DeFi on Ethereum", "Some holders are leaving staked ETH.",
     tbl(["Rate, 06:03 UTC", "Borrow", "Supply"], [["Aave USDC (utilisation 81.0%, yesterday 83.2%)", "4.33%", "3.17%"], ["Aave WETH", "1.95%", "1.39%"]]) +
     "<p>stETH trades 0.24% below ETH, against 0.03% above it a week ago.</p>" +
     take("The gap is small, but it shows holders who want ETH now rather than in the exit queue."), "DefiLlama.")
page(6, "06 On-chain check", "A bottoming process, not a confirmed bottom.",
     tbl(["Valuation", "ETH", "BTC"], [["MVRV", "0.77", "0.90"]]) +
     "<p>CryptoQuant reports the largest 30-day realised loss for Bitcoin since 2011. Our data agrees on the direction: the BTC MVRV z-score is −2.5 and short-term holder SOPR 0.92.</p>"
     "<p>Stablecoins on Binance stand at $33.2B, so buying power is still there.</p>" +
     take("Holders are taking heavy losses, which is what bottoms are made of, but leverage has not been flushed."), "CryptoQuant, Coin Metrics.")
page(7, "07 Global macro", "The US 10-year yield is knocking on 5%.",
     tbl(["10-year yield", "Value"], [["United States", "4.99%"], ["Japan", "2.66%"], ["China", "1.49%, a record low"]]) +
     tbl(["Dollar and credit", "Value"], [["US bonds (AGG), time below their peak", "76 months"], ["Dollar index", "106.0"], ["USD/JPY", "161.5"], ["Junk-bond strength, percentile of the past year", "20th and rising"]]) +
     take("Credit is recovering with stocks, even though yields are high."), "Market closes; DefiUp calculation.")
page(8, "08 Levels and what comes next", "A daily close above 1,507 would break the range.",
     tbl(["ETH level", "Meaning"], [["1,507", "A daily close above it breaks the range"], ["1,425–1,433", "First support"], ["1,303", "Range floor"]], left=2) +
     "<p>Next on the calendar: US PCE inflation and Q3 GDP on Wednesday 23 December, 13:30 UTC.</p>" +
     closing("Bottom line: ETH leads, BTC lags. A daily close above 1,507 would break the range; with leverage rising, a rejection could be sharp. Short term cautious, long term constructive."), "DefiUp analysis; Bureau of Economic Analysis calendar.")
