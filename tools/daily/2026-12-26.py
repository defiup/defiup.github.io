META = dict(title="ETH Turned Back at $1,600 Again",
 dek="For the second day in a row ETH traded above $1,600 and closed below it, while three dates in four days wait at the end of January.",
 keys=["For the second day in a row ETH traded above $1,600 and closed below it.",
  "Two hack stories hit a thin holiday market, and Bitcoin gave back $50,000.",
  "Three January dates fall within four days: the Glamsterdam upgrade, the Fed meeting and the monthly options expiry.",
  "A daily close above 1,624 breaks upward; a daily close below 1,520 breaks the short trend."])
page(1, "01 The day in numbers", "ETH fails at $1,600 for the second day.",
     prices() + tbl(["26 December, 10:55 UTC", "Price", "24 hours", "7 days"], [["ETH", "$1,573", "−2.3%", "+0.3%"], ["BTC", "$49,337", "−2.1%", "+4.7%"], ["ETH/BTC", "0.03189", "−0.2%", "–"]]) +
     take("Sellers are waiting above $1,600, and holiday volume is not enough to clear them."), "Coinbase.")
page(2, "02 What moved the market", "Two hack stories in a thin holiday market.",
     news([["25 Dec, 10:00 to 11:00", "BTC tops out at $50,681; on 26 December it traded as low as $48,620", "–"], ["25 Dec", "Coinbase confirms a theft of company funds. Analysts put it at $80M to $86M; Coinbase gave no figure and says customer funds are safe", "13:00 to 16:00: ETH from $1,607 to $1,563"], ["26 Dec, 02:23", "A second North Korean group had breached the computers of at least five Binance employees before the $6B theft in October (WSJ)", "ETH from $1,589 to $1,551 before 05:00"], ["25 Dec", "China's central bank warns about \"irrational trading\" in its bond market (Bloomberg)", "–"], ["25 Dec", "A militia in Iraq claims an attack on a US base in Kuwait (Reuters); not verified, and oil markets are closed until Sunday night", "–"]]) +
     take("Both dips came around hack news, but the cause of the first one is not proven."), "Coinbase, WSJ, Bloomberg, Reuters.")
page(3, "03 ETF flows", "A good last day, a bad month.",
     tbl(["Period", "BTC ETFs, $M", "ETH ETFs, $M"], [["Thursday 24 December", "+282", "+36"], ["Last 5 trading days", "+20", "+60"], ["December, to the 24th", "−1,699", "−191"], ["November", "−6,204", "−1,488"]]) +
     "<p>November was the worst month for Bitcoin ETFs since launch, with outflows on 18 of 20 trading days. ETH ETFs hold 5.03M ETH at an average entry of $2,892, so the average holder is 46% under water.</p>" +
     take("The selling has slowed a lot since November. It has not turned into steady buying."), "Farside Investors (flows), CryptoETF (holdings and entry price).")
page(4, "04 January's calendar", "Three dates in four days.",
     tbl(["Date (UTC)", "Event"], [["Tue 26 Jan, 14:40", "Ethereum's Glamsterdam upgrade; core developers confirmed the date on 17 December, and it can still slip"], ["Wed 27 Jan", "Fed meeting, 85.0% odds of a hike (CME FedWatch)"], ["Fri 29 Jan, 08:00", "Monthly options expiry"]], left=2) +
     tbl(["ETH implied vol by expiry, 10:43 UTC", "Value"], [["Sunday", "47.4"], ["1 January", "57.7"], ["29 January", "62.9"]]) +
     "<p>The biggest ETH position on Deribit sits right there: 28.3K puts at 1,400 for 29 January.</p>" +
     take("Options are calm for the weekend and price the risk at the end of January."), "Ethereum core developers, CME FedWatch, Deribit.")
page(5, "05 Options and leverage", "A large trade bets on a limited fall, not on a crash.",
     tbl(["The biggest ETH block of the day, 29 Jan puts", "Size", "Strikes"], [["Bought", "1,500 each", "1,400 and 1,000"], ["Sold", "1,500 each", "1,300 and 1,200"]]) +
     "<p>It pays most if ETH ends between 1,200 and 1,300 and starts to lose below about 1,100.</p>" +
     tbl(["Indicator", "Value"], [["Put/call ratio, ETH | BTC", "0.77 | 0.78"], ["Max pain for 29 Jan, ETH | BTC", "1,700 | 52,000"], ["DVOL, ETH | BTC", "66.7 | 61.4"], ["ETH open interest in coins, 1 day | 1 week", "−1.1% | −3.4%"], ["Liquidation cluster above", "1,618 to 1,626"], ["Liquidation cluster below", "1,501 to 1,516"]]) +
     take("Leverage is easing a little, and large traders plan for a slow decline rather than a collapse."), "Deribit, Coinalyze (05:50 UTC), CoinGlass.")
page(6, "06 On-chain and DeFi", "Yesterday's good sign moved back.",
     tbl(["Indicator", "24 Dec", "25 Dec"], [["Coinbase premium, ETH", "−0.058", "−0.074"], ["Korea premium, BTC", "0.68", "1.15"]]) +
     "<p>Yesterday we wrote that the US buyer was coming back. One day later the balance moved back.</p>"
     "<p>Bitcoin closed at $49,873 on 25 December, its first close above the average holder cost ($49,514) in three weeks, and is already back below it. Of 8 earlier returns like this, 5 failed within 30 days.</p>"
     "<p>288K ETH left exchanges on 25 December, 240K of it from Bitfinex alone. It looks like an internal move, not a wave of buying; that is not proven.</p>" +
     tbl(["Mood and DeFi", "Value"], [["Crypto Fear &amp; Greed", "15"], ["Aave borrow rate, USDC | WETH, 06:27 UTC", "4.56% | 1.91%"]]) +
     take("No new money came in, and none ran away."), "CryptoQuant, LookIntoBitcoin, DefiLlama; DefiUp test.")
page(7, "07 Global macro", "Yields rose everywhere this week.",
     tbl(["10-year yield", "Close", "5 sessions"], [["United States", "5.04%", "+0.05"], ["Germany", "3.26%", "+0.08"], ["Japan", "2.72%", "+0.03"], ["China", "1.55%", "+0.04"]]) +
     tbl(["Dollar and risk", "Value"], [["Dollar index | USD/JPY", "106.4 | 161.92"], ["Stock fear gauge (VIX)", "14.8"], ["US bonds (AGG), time below their peak", "76 months"]]) +
     "<p>China's 10-year yield closed at a record low of 1.49% on 15 December; it is 1.55% now.</p>" +
     take("The next macro date is the Fed minutes on Wednesday 30 December, 19:00 UTC."), "Market closes: US 24 December; Japan, China and Germany 25 December.")
page(8, "08 Levels and what comes next", "Neutral between 1,520 and 1,624.",
     tbl(["ETH level", "Meaning"], [["1,663", "50-day average, the first stop after a break"], ["1,624", "Yesterday's high; a daily close above it breaks upward"], ["1,520", "A daily close below it breaks the short trend"], ["1,457 to 1,477", "Weak support, the busiest price of the last 30 days, with the 20-day average at 1,476"], ["1,241", "December low; a drop below ends this rebound"]], left=2) +
     closing("Bottom line: no new money came in, and none ran away. Short term neutral while ETH stays between 1,520 and 1,624. Long term constructive. Monday shows whether US funds buy again."), "Coinbase daily candles; DefiUp analysis.")
