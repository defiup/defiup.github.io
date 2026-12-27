META = dict(title="ETH −6.6%, then a full rebound",
 dek="ETH fell to $1,310.85, held its range floor and climbed back to $1,407.70. BTC ETFs bled for a fifth day while crash insurance stayed expensive.",
 keys=["ETH fell 6.6% to $1,310.85, held its range floor at 1,303 and climbed back to $1,407.70.",
  "Bitcoin ETFs lost $1,059M in 5 trading days.",
  "Leverage is rebuilding: open interest is up 4.6% in 7 days while price fell.",
  "1.19M ETH moved onto exchanges in 30 days: more supply that can be sold."])
page(1, "01 The day in numbers", "A round trip: down 6.6%, then all the way back.",
     prices() + tbl(["17 December, 07:50 UTC", "Low", "Price", "24 hours"], [["ETH", "$1,310.85", "$1,407.70", "+0.9%"], ["BTC", "$42,641", "$45,211", "+1.7%"], ["ETH/BTC", "–", "0.03114", "−0.7%"]]) +
     tbl(["7 days to 06:00 UTC", "ETH", "BTC"], [["Change", "−5.7%", "−7.8%"]]) +
     "<p>ETH made its low on 16 December at 17:00 UTC, just above the range floor at 1,303, and the floor held.</p>" +
     take("The range survived its test. The week is still red for both coins."), "CoinGecko, Coinbase.")
page(2, "02 What moved the market", "The dollar pushed Bitcoin to $43K; the rebound started within the hour.",
     news([["16 Dec, 15:15", "ETF outflows keep BTC under $44K (The Block)", "–"], ["17:45", "BTC slumps to $43K as the dollar surges (CoinDesk)", "–"], ["18:22", "BTC falls more than altcoins for the first time in 3 years (CoinDesk)", "the rebound started here"], ["18:54", "Gemini seeks a $50M loan and may sell BTC (Cointelegraph)", "–"], ["17 Dec, 00:44", "SEC staff say some DeFi lending needs no registration (Cointelegraph)", "–"]]) +
     "<p>A number to read with care: the \"$780M outflow\" headline equals the Farside total for 10 to 15 December (−$778M). It is not a single day.</p>" +
     take("The dollar and ETF selling did the damage, not a crypto story."), "The Block, CoinDesk, Cointelegraph.")
page(3, "03 ETF flows", "Bitcoin funds lost more than a billion dollars in five days.",
     etf() + "<p>Every one of the last five days was negative for Bitcoin funds. Ether funds lost $28M in total, small by comparison.</p>" +
     take("US funds are still sellers of Bitcoin."), "Farside Investors.")
page(4, "04 Options and leverage", "Leverage is rebuilding, and crash insurance stays expensive.",
     tbl(["Indicator", "Value"], [["ETH perp open interest, 7 days", "+4.6%"], ["Funding, annualised, BTC", "+5.0%"], ["Funding, annualised, ETH", "+5.5%"], ["ETH DVOL (peak on 16 Dec)", "74.2 (80.5)"], ["Premium for selling 14-day 0.25-delta puts", "95th percentile"]]) +
     take("There has been no flush yet, so another fast move is possible."), "Exchange data, Deribit; DefiUp calculation.")
page(5, "05 DeFi on Ethereum", "On-chain dollars now pay less than the Fed.",
     tbl(["Rate, 06:03 UTC", "Borrow", "Supply"], [["Aave USDC (utilisation 83.2%)", "4.42%", "3.31%"], ["Aave WETH", "1.96%", "1.40%"]]) +
     tbl(["Staking yield", "Value"], [["ether.fi", "2.30%"], ["Rocket Pool", "2.17%"]]) +
     "<p>Lending USDC on Aave pays less than the Fed's 4.15% reserve rate.</p>" +
     take("There is little reason to move dollars on-chain for yield alone."), "DefiLlama.")
page(6, "06 On-chain check", "More ETH on exchanges, fewer dollars to buy it.",
     tbl(["Checked against our data", "Value"], [["ETH on exchanges", "15.59M"], ["Net inflow in 30 days", "+1.19M ETH"], ["Stablecoins on exchanges", "$50.4B, 20% below 3 months ago"], ["Binance ETH taker buys, 7-day average", "$2.85B, far below $4.5B"]]) +
     tbl(["Valuation", "ETH", "BTC"], [["MVRV", "0.73", "0.87"]]) +
     "<p>61.4% of Bitcoin's supply is at a loss.</p>" +
     take("Supply is ready to sell and dip-buyers are not back. It is a historic value zone, but there is no timing signal."), "CryptoQuant, Coin Metrics.")
page(7, "07 Global macro", "Weak credit and a strong dollar.",
     tbl(["10-year yield", "Value"], [["United States", "4.90%"], ["Japan", "2.56%"], ["China", "1.50%, near its record low"]]) +
     tbl(["Dollar and credit", "Value"], [["US bonds (AGG), time below their peak", "76 months"], ["Dollar index", "106.6"], ["USD/JPY", "162.2"], ["Junk-bond strength, percentile of the past year", "5th"]]) +
     take("Credit markets are nervous too, not only crypto."), "Market closes; DefiUp calculation.")
page(8, "08 Levels and what comes next", "The dollar and the Bank of Japan decide the next move.",
     tbl(["ETH level", "Meaning"], [["1,540", "Second level above"], ["1,443", "First level above"], ["1,303", "Range floor"], ["1,242", "Next level below"]], left=2) +
     tbl(["Time (UTC)", "Event"], [["Today, 12:00", "Bank of England"], ["Today, 13:15", "ECB"], ["Friday, ~03:00", "Bank of Japan, expected to hike to 1.50%"]], left=2) +
     closing("Bottom line: short term cautious, long term constructive. The dollar and the Bank of Japan decide the next move."), "DefiUp analysis; central bank calendars.")
