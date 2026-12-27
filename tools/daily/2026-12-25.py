META = dict(title="Bitcoin Touches $50,000 as ETF Money Returns",
 dek="Bitcoin touched $50,185 on Christmas morning, its first time above $50,000 in two weeks. The day before, US spot ETFs took in $282M.",
 keys=["Bitcoin touched $50,185, its first time above $50,000 in two weeks.",
  "US Bitcoin ETFs took in $282M on 24 December, the best day since 8 December.",
  "The $11 billion expiry passed and max pain pulled nothing: ETH settled at 1,572, 7.5% below it.",
  "ETH follows with less money and more puts; it needs a daily close above 1,602."])
page(1, "01 The day in numbers", "Bitcoin leads for once.",
     prices() + tbl(["25 December, 09:18 UTC", "Price", "24 hours", "7 days"], [["ETH", "$1,591", "+1.5%", "+11.3%"], ["BTC", "$49,981", "+3.9%", "+12.1%"], ["ETH/BTC", "0.03184", "−2.3%", "–"]]) +
     take("Both coins gained more than 11% in a week, and the last day belongs to Bitcoin."), "Coinbase.")
page(2, "02 What moved the market", "A quiet Christmas morning with one round number.",
     news([["24 Dec, evening", "Trump says he will sign the bill on AI chip exports to China; Beijing warns of countermeasures (Reuters)", "ETH from $1,581 to $1,525, then recovered"], ["24 Dec, 23:30", "Tokyo core inflation reaches 3.1%, the first reading above 3% since June 2025", "–"], ["25 Dec, 07:00 to 08:00", "BTC trades above $50,000", "high $50,185"]]) +
     "<p>The cause of ETH's evening dip is not proven. Tokyo's inflation keeps more Bank of Japan hikes on the table. US stocks closed higher before Christmas, with the S&amp;P 500 up 0.7%.</p>" +
     take("The round number itself was the news of the morning."), "Reuters, Coinbase.")
page(3, "03 ETF flows", "The best Bitcoin day since 8 December.",
     etf() + "<p>Ether funds took in $36M on the same day. US funds are closed today and return on Monday.</p>" +
     take("One strong day is not a trend; Monday will tell."), "Farside Investors.")
page(4, "04 The expiry", "Max pain pulled nothing.",
     tbl(["Deribit, 25 Dec, 08:00 UTC", "BTC", "ETH"], [["Settlement", "49,697", "1,572"], ["Max pain before the expiry", "60,000", "1,700"], ["Settlement below max pain", "17.2%", "7.5%"], ["Real value two hours before", "$542M", "$76M"]]) +
     "<p>ETH's put/call ratio went from 0.58 to 0.76; yesterday we expected about 0.75. It is not new fear: 619K calls and only 251K puts left the book.</p>" +
     take("The biggest expiry of the quarter moved the statistics, not the price."), "Deribit; DefiUp calculation.")
page(5, "05 Options and leverage", "Two coins, two opinions.",
     two("Most traded in Bitcoin", ["60,000 calls for 26 March", "60,000 calls for 29 January"], "Most traded in ETH", ["1,200 puts for 1 January", "1,300 puts for 26 February"]) +
     tbl(["Indicator", "Value"], [["DVOL, ETH | BTC", "68.9 | 61.0"], ["ETH implied vol, 27 Dec | 8 Jan", "49.3 | 61.8"], ["Expected ETH move to Sunday 08:00 UTC", "about ±$57"], ["Put premium over calls, 25-delta, ETH | BTC", "5.1 | 10.3 points"], ["ETH open interest, 1-year z-score (23 Dec)", "2.6, still high"], ["Liquidation cluster above", "1,595 to 1,606"], ["Liquidation cluster below", "1,503 to 1,522"]]) +
     take("Bitcoin traders buy upside, ETH traders buy protection. Both expect a calm weekend."), "Deribit, Laevitas, Coinalyze, CoinGlass (05:44 UTC).")
page(6, "06 On-chain and DeFi", "The US buyer is coming back.",
     tbl(["Indicator", "23 Dec", "24 Dec"], [["Coinbase premium, ETH", "−0.126", "−0.058"], ["Korea premium, BTC", "1.19", "0.68"]]) +
     tbl(["Valuation and DeFi", "Value"], [["Crypto Fear &amp; Greed (yesterday)", "15 (13)"], ["Average cost of BTC holders", "$49,517"], ["BTC short-term holder SOPR, 24 Dec", "1.002"], ["MVRV, ETH | BTC", "0.82 | 0.99"], ["Aave borrow rate, USDC | WETH", "4.53% | 1.91%"], ["stETH against ETH, 07:08 UTC", "−0.23%"]]) +
     take("Bitcoin is back at the average cost of its holders, and recent buyers stopped selling at a loss."), "CryptoQuant, LookIntoBitcoin, Coin Metrics, DefiLlama.")
page(7, "07 Global macro", "Stock fear is low, yields keep climbing.",
     tbl(["24 Dec closes", "Value"], [["10-year yield, United States", "5.04%"], ["10-year yield, Japan", "2.73%"], ["10-year yield, China", "1.54%"], ["S&amp;P 500", "+0.7%"], ["Nasdaq", "+0.6%"], ["Stock fear gauge (VIX)", "14.8"], ["Dollar index | USD/JPY", "106.1 | 161.94"], ["Odds of a Fed hike on 27 Jan (CME FedWatch)", "85.0%"], ["US bonds (AGG), time below their peak", "76 months"]]) +
     take("The next macro date is the Fed minutes on Wednesday 30 December, 19:00 UTC."), "Market closes, CME FedWatch.")
page(8, "08 Levels and what comes next", "The short trend points up, the big trend is still down.",
     tbl(["ETH level", "Meaning"], [["2,036", "200-day average, far above"], ["1,676", "50-day average, the first stop after a break"], ["1,602", "Yesterday's high; a daily close above it breaks upward"], ["1,454 to 1,477", "Weak support, the busiest price of the last 30 days"], ["1,463", "20-day average; price above it means a short-term recovery"], ["1,242", "December low; a drop below ends this rebound"]], left=2) +
     closing("Bottom line: Bitcoin has a real buyer again, Ethereum is following with less money and more puts. Short term cautiously positive for BTC, neutral for ETH below 1,602. Long term constructive."), "Coinbase daily candles; DefiUp analysis.")
