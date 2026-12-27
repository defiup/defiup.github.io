META = dict(title="Bitcoin ends a 9-week losing streak; Hormuz casts a shadow",
 dek="BTC closed the week up about 3%, ETH gained on BTC, and Circle minted a net $1.2B of USDC: the first sign of returning liquidity in a year.",
 note="First published in Persian on the DefiUp Telegram channel; this is the English version of the same note.",
 keys=["Bitcoin closed the week about 3% higher and ended a 9-week losing streak.",
  "ETH was flat at $1,470 while BTC slipped 1.3%, so ETH gained on BTC.",
  "US Bitcoin ETFs took in $571M over the week, but the last two days were outflows.",
  "Tension in the Strait of Hormuz hangs over the market."])
page(1, "01 The day in numbers", "ETH stood still at $1,470 while Bitcoin slipped.",
     prices() + tbl(["14 December, 05:00 UTC", "Price", "24 hours"], [["ETH", "$1,470", "0.0%"], ["BTC", "$47,327", "−1.3%"], ["ETH/BTC", "0.03106", "+1.3%"], ["Implied volatility (DVOL), ETH | BTC", "70.7 | 65.9", "–"]]) +
     "<p>Bitcoin finished the week about 3% higher, its first weekly gain after nine losing weeks. Over the last 24 hours the lead moved to ETH.</p>" +
     take("A better week for Bitcoin, with ETH holding its ground on the last day."), "Coinbase, Deribit.")
page(2, "02 What moved the market", "Hormuz headlines hit Bitcoin harder than ETH.",
     news([["~01:30", "Iran says mines hit five tankers in the Strait of Hormuz; the US denied it. The IRGC said it struck a US drone centre in Kuwait", "–"], ["02:25", "$30B of BTC left quantum-vulnerable addresses in one week", "Next hour: ETH +1.6%, BTC −1.2%"], ["04:38", "Trump talks of more military action against Iran", "Next hour: ETH +0.1%, BTC −0.7%"]]) +
     "<p>There was one quiet positive: Circle minted a net $1.2B of USDC this week, the first sign of returning liquidity in a year.</p>" +
     take("New dollars are arriving on-chain, but the Middle East can still set the tone for the day."), "News as of the stated hours; price moves from Coinbase.")
page(3, "03 ETF flows", "A strong week that ended with two weak days for Bitcoin funds.",
     etf() + "<p>Bitcoin funds took in $571M over the week. All of it came from Monday to Wednesday; Thursday and Friday were outflows. Ether funds lost $22M.</p>" +
     take("The weekly total looks good; the direction at the end of the week does not."), "Farside Investors.")
page(4, "04 Options and leverage", "Leverage has not been flushed, and far puts are expensive.",
     tbl(["Indicator", "Value"], [["Binance ETH open interest", "2.67M ETH (+0.7%)"], ["Coinbase premium", "−0.085"]]) +
     "<p>A negative Coinbase premium means US buyers are not back yet. In options, far puts are expensive and calls are cheap: the 60-day ETH call is at the cheapest level in our data.</p>" +
     take("The market pays for protection and gives the upside away cheaply."), "Binance, Coinbase, Deribit; DefiUp calculation.")
page(5, "05 DeFi on Ethereum", "Borrowing dollars still costs more than staking pays.",
     tbl(["Rate", "Value"], [["Aave USDC, borrow | supply", "4.40% | 3.27%"], ["Aave WETH, borrow", "1.93%"], ["Staking yield, ether.fi | Rocket Pool", "2.80% | 2.53%"]]) +
     take("Borrowing USDC to buy and stake ETH costs more than it earns; only a rising price makes that trade work."), "DefiLlama.")
page(6, "06 On-chain check", "ETH has spent 36 days below its realized price.",
     "<p>The realized price is the average price at which all coins last moved, a rough cost basis of the whole market. For ETH it stands at $1,886, far above the market price. BTC is also still far below $54K.</p>" +
     take("The average holder is at a loss. That says something about value and nothing about timing."), "On-chain realized-price data; DefiUp reading.")
page(7, "07 Global macro", "Gold rises as the Middle East heats up.",
     "<p>Gold gained 1.3% to $3,730, the classic reaction to geopolitical stress.</p>" +
     take("Money looked for safety in gold, not in Bitcoin."), "Gold market price, 14 December.")
page(8, "08 What comes next", "A week full of central banks.",
     tbl(["Day", "Event"], [["Tuesday", "US producer prices (PPI)"], ["Wednesday", "US retail sales"], ["Thursday", "Bank of England and ECB"], ["Friday", "Bank of Japan and Deribit options expiry"]], left=2) +
     closing("Bottom line: Bitcoin broke its losing streak and ETH is stronger on the day, but leverage is still in place and US buyers are not back yet."), "Official calendars, Deribit.")
