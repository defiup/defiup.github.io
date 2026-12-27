META = dict(title="Extreme fear: ETH sits on its $1,350 support",
 dek="ETH held up better than BTC, which slipped below $44K. Crash insurance at the 99th percentile, China's 10-year yield at a record low.",
 note="First published in Persian on the DefiUp Telegram channel; this is the English version of the same note.",
 keys=["ETH is about 1% above its $1,350 support and beat BTC by 2.4% in 24 hours.",
  "Bitcoin ETFs have lost money four trading days in a row, about $778M.",
  "Crash insurance is very expensive: the 14-day put price is at the 99th percentile.",
  "China's 10-year yield is at a record low, and US bonds are in the longest drawdown on record."])
page(1, "01 The day in numbers", "ETH holds up better than Bitcoin.",
     prices() + tbl(["16 December, 10:55 UTC", "Price", "24 hours"], [["ETH", "$1,366", "−1.4%"], ["BTC", "$43,659", "−3.7%"], ["ETH/BTC", "0.03128", "+2.4%"], ["Implied volatility (DVOL), 06:00 UTC, ETH | BTC", "74.7 | 72.0", "–"]]) +
     take("Fear is everywhere, but ETH is the stronger of the two today."), "CoinGecko, Deribit.")
page(2, "02 What moved the market", "Many headlines, small moves.",
     news([["15 Dec, 12:03", "The ETH staking exit queue is above 4 to 1 (The Block)", "1 hour: ETH +1.1%, BTC +0.1%"], ["13:59", "China's 10-year yield at 1.501%, a record low", "1 hour: ETH −0.3%, BTC +1.2%"], ["14:55", "Strategy says it issued too much of its STRC preferred stock (CoinDesk)", "1 hour: ETH −0.6%, BTC −0.1%"], ["09:48", "A record $9.6B was hacked in 2026 (CertiK)", "1 hour: ETH +0.4%, BTC +1.0%"]]) +
     "<p>The Bank of Japan is likely to lift rates to a 31-year high on Friday, Reuters reports.</p>" +
     take("No single headline explains the fear. The market is waiting for the central banks."), "The Block, CoinDesk, CertiK, Reuters; price moves one hour after each time.")
page(3, "03 ETF flows", "Bitcoin funds: four outflow days in a row.",
     etf() + "<p>The four days add up to about $778M. Ether funds took in $14M on 15 December.</p>" +
     take("The pressure is on Bitcoin funds; Ether funds are close to flat."), "Farside Investors.")
page(4, "04 Options and leverage", "Crash insurance is very expensive.",
     tbl(["Indicator", "Value"], [["14-day put price, percentile of its history", "99th"], ["30-day 25-delta risk reversal", "−11.4"], ["ETH implied volatility, 09:29 UTC", "77.2"], ["ETH open interest, 7 days", "+3.5%"], ["ETH price, 7 days", "−1.7%"], ["Binance BTC funding, per 8 hours", "+0.0073%"]]) +
     "<p>Open interest rose while price fell, and funding is still positive. Traders are adding positions, not closing them.</p>" +
     take("Leverage has not been flushed, and hedgers pay close to a record price for puts."), "Deribit, Binance; DefiUp calculation.")
page(5, "05 DeFi on Ethereum", "Dollars are in demand on Aave.",
     tbl(["Rate, 06:02 UTC", "Borrow", "Supply"], [["Aave USDC (utilisation 87.5%)", "4.60%", "3.62%"], ["Aave WETH", "1.96%", "1.39%"]]) +
     tbl(["Staking and pools", "Value"], [["Staking yield, ether.fi | Rocket Pool", "2.41% | 2.26%"], ["ETH share, USDC-ETH pool, 0.05% | 0.3% fee", "84% | 70%"], ["ETH share, WBTC-ETH pool, 0.05% | 0.3% fee", "58% | 85%"]]) +
     take("The pools are full of ETH: traders have been swapping it for dollars and Bitcoin."), "DefiLlama, Uniswap.")
page(6, "06 On-chain check", "Recent Bitcoin buyers have not sold at such a loss since 2022.",
     tbl(["Valuation", "Value"], [["ETH below its realized price ($1,867)", "about 27%"], ["ETH MVRV", "0.74"], ["BTC supply at a loss", "60.7%"], ["BTC short-term holder SOPR, 7-day average", "0.972"]]) +
     "<p>SOPR below 1 means coins are sold at a loss; this is the lowest reading since December 2022. Three outside analyses agree with our data: Santiment (MVRV opportunity zone), CryptoQuant (Binance ETH buying at its lowest since August) and LookIntoBitcoin (credit stress).</p>" +
     take("Prices are in a historic value zone, and short-term holders are giving up."), "Coin Metrics, CryptoQuant, Santiment, LookIntoBitcoin.")
page(7, "07 Global macro", "US bonds are in their longest drawdown on record.",
     tbl(["10-year yield", "Value"], [["United States", "4.84%"], ["Japan", "2.57%"], ["China", "1.50%, a record low"]]) +
     tbl(["Dollar and credit", "Value"], [["US bonds (AGG, total return), time below their peak", "76 months"], ["Dollar index", "106"], ["USD/JPY", "161.8"], ["High-yield credit, percentile of the past year", "2nd"]]) +
     take("A strong dollar and weak credit are not the backdrop in which crypto usually recovers."), "Market closes; DefiUp calculation.")
page(8, "08 Levels and what comes next", "Everything hangs on $1,350.",
     tbl(["ETH level", "Meaning"], [["1,540", "Top of the recent range"], ["1,350", "Support, about 1% below the price"], ["1,313 and 1,242", "Next levels below"]], left=2) +
     tbl(["Day", "Event"], [["Today, 13:30 UTC", "US retail sales"], ["Thursday", "Bank of England and ECB"], ["Friday", "Bank of Japan and Deribit options expiry"]], left=2) +
     closing("Bottom line: ETH holds support and is stronger than BTC today. Short term cautious, long term constructive."), "DefiUp analysis; official calendars.")
