META = dict(title="$660M liquidated, but leverage was not flushed",
 dek="ETH fell 5.6% to $1,385. Open interest in coin terms rose through the drop, and core PPI came in at twice the forecast.",
 note="First published in Persian on the DefiUp Telegram channel; this is the English version of the same note.",
 keys=["ETH fell 5.6% to $1,385 and BTC 4.4% to $45,023; more than $660M of leverage was liquidated in 24 hours.",
  "Open interest in coins did not fall with the price: leverage has not been flushed.",
  "US core producer prices rose 0.4% on the month, twice the forecast.",
  "Below $1,476 dealer hedging may push price moves further; above it the market should calm down."])
page(1, "01 The day in numbers", "ETH lost 5.6% and Bitcoin 4.4%.",
     prices() + tbl(["15 December, 15:26 UTC", "Price", "24 hours"], [["ETH", "$1,385", "−5.6%"], ["BTC", "$45,023", "−4.4%"], ["ETH/BTC", "0.03076", "−1.2%"]]) +
     tbl(["Against", "ETH", "BTC"], [["20-day average price", "−9.9%", "−12.7%"], ["Implied volatility (DVOL), 05:00 UTC", "73.5", "70.2"]]) +
     take("Both coins sit well below their 20-day averages, Bitcoin even more than ETH."), "CoinGecko, Deribit.")
page(2, "02 What moved the market", "Forced selling, weak tech stocks and hot producer prices came together.",
     "<p>More than $660M of leveraged positions were liquidated in 24 hours, $118M of them ETH longs. BTC dipped to about $43,680 and the Fear &amp; Greed index hit 5.</p>"
     "<p>Selling in tech stocks, driven by worries about AI funding, spread to Asia. The chip index is 39% below its 1-year high.</p>" +
     tbl(["US producer prices, 13:30 UTC", "Actual", "Forecast"], [["Headline, on the month", "−0.1%", "−0.2%"], ["Core, on the month", "+0.4%", "half of that"]]) +
     "<p>ETH slipped from about $1,401 to $1,380 after the release. The Fed sits at 4.00–4.25% and is still on a hiking path.</p>" +
     take("Hot core prices keep the Fed hiking, and a leveraged market pays for it first."), "CoinGlass, US Bureau of Labor Statistics, CoinGecko.")
page(3, "03 ETF flows", "Bitcoin funds lost $289M on Monday, the third outflow day in a row.",
     etf() + "<p>Monday erased most of the earlier inflows: over five days Bitcoin funds are up only $68M, and Ether funds are down $35M.</p>" +
     take("The buyers of early December have stepped back."), "Farside Investors.")
page(4, "04 Options and leverage", "The price fell, the number of contracts did not.",
     tbl(["Indicator", "Value"], [["ETH perp open interest", "5.92M ETH (+6.5% since 2 Dec)"], ["Futures volume against spot", "13.4×"], ["Estimated dealer gamma flip", "$1,476"]]) +
     tbl(["Odds priced by options", "By 29 Jan", "By 26 Mar"], [["ETH below $1,242", "32%", "39%"]]) +
     "<p>These odds are risk-neutral: they show the price of insurance, not a forecast. Below the gamma flip, dealers who hedge tend to push price further in the direction it already moves.</p>" +
     take("A drop that does not clear leverage can repeat itself."), "Exchange data, Deribit; DefiUp calculation.")
page(5, "05 DeFi on Ethereum", "Sellers poured ETH into the Uniswap pools.",
     tbl(["Rate, 06:00 UTC", "Value"], [["Aave USDC, borrow | supply", "4.33% | 3.15%"], ["Aave WETH, borrow", "1.93%"], ["Staking yield, ether.fi | Rocket Pool", "2.52% | 2.45%"], ["ETH share of the USDC-ETH pool (0.3% fee)", "73% (66% on 12 Dec)"]]) +
     "<p>When the ETH share of a pool rises, traders are swapping ETH for dollars.</p>" +
     take("On-chain traders sold into this drop too."), "DefiLlama, Uniswap.")
page(6, "06 On-chain check", "ETH trades 26% below its realized price.",
     tbl(["Valuation", "ETH", "BTC"], [["MVRV (market price over average cost)", "0.74", "0.90"]]) +
     "<p>ETH's realized price is $1,877. Glassnode sees a Bitcoin buy wall at $38K–41K, but no bottom signal yet.</p>" +
     take("A value zone, but no timing signal."), "On-chain data, Glassnode.")
page(7, "07 Global macro", "The dollar is close to an important line.",
     "<p>The dollar index is at 105.9, close to the 107 line. A stronger dollar usually weighs on crypto.</p>" +
     take("A break above 107 would be one more headwind."), "Dollar index market price, 15 December.")
page(8, "08 Levels and what comes next", "Cautious below $1,476.",
     tbl(["ETH level", "Meaning"], [["1,476", "Above it the market calms down"], ["1,365", "Today's line"], ["1,314 and 1,242", "Next levels below"]], left=2) +
     tbl(["Day", "Event"], [["Wednesday", "US retail sales"], ["Thursday", "Bank of England and ECB"], ["Friday", "Bank of Japan and Deribit options expiry"]], left=2) +
     closing("Bottom line: short term cautious, long term constructive."), "DefiUp analysis; official calendars.")
