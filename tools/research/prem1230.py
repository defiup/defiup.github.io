# On-chain check, 30 December 2026: is the 98-day negative Coinbase premium weak US demand or the USDT discount? Data and scripts: reports\research_notes\prem1230 on the laptop.
META = dict(key="prem1230", iso="2026-12-30", series="On-chain check", week="The Coinbase premium", tag="On-chain check · Coinbase premium", slug="2026-12-30-coinbase-premium",
 title="98 red days: are US buyers gone, or is it USDT?",
 sub="The Coinbase premium has been negative for a record 98 days. We rebuilt it from public prices for all of 2026 and took the stablecoin out.",
 short="The Coinbase premium has been negative for a record 98 days. We rebuilt it for all of 2026 and took the stablecoin out: almost nothing is left.",
 date="30 December 2026", read="6 min read", pdf="DefiUp_On-chain_Check_Coinbase_Premium_2026-12-30.pdf", art="microscope", note="",
 keys=["The streak is real: in our own data Bitcoin was cheaper on Coinbase than on Binance on all 98 days, by 0.106% on average.",
  "Almost all of it is USDT, which traded 0.100% under one dollar. Without that discount 0.005% is left.",
  "In 363 days of 2026 the premium and the USDT price moved together almost perfectly (correlation 0.99).",
  "Only three days stand out after the correction: 30 October to 1 November, right after the Binance hack.",
  "So the famous chart shows the price of a stablecoin. It does not show that US buyers left."])

page(1, "01 The claim", "A record that is easy to misread.",
     "<p>This morning many outlets reported that the Coinbase Bitcoin Premium Index has been negative for 98 days in a row, longer than the 97 days of last summer (CoinGlass data). The usual reading: US investors are selling, or at least not buying.</p>"
     "<p>Look at how the index is built. It compares two prices of the same coin:</p>" +
     tbl(["Side", "Market", "Paid with"], [["Coinbase", "BTC/USD", "US dollars"], ["Binance", "BTC/USDT", "USDT, a stablecoin"]], left=3) +
     "<p>The comparison treats one USDT as one dollar. If USDT trades at $0.999, Bitcoin costs 0.1% more USDT on Binance, and the index turns red. No American has to sell anything.</p>" +
     take("Before you read demand into the number, check the ruler. One side is measured in USDT."),
     "CoinGlass data as reported by TokenPost and Bloomingbit, 30 December 2026.")

page(2, "02 The test", "Take USDT at its real price, and the discount disappears.",
     chart("prem1230/c_year.svg") +
     "<p>We took the hourly prices of Bitcoin on both exchanges and the hourly price of USDT in dollars on Coinbase, and computed the premium twice: once as published, once with USDT at its real price of that hour. The chart shows 7-day averages.</p>" +
     tbl(["Bitcoin, 23 September to 29 December", "As published", "Corrected"], [["Days below zero", "98 of 98", "68 of 98"], ["Average premium", "−0.106%", "−0.005%"], ["Days below −0.05%", "82 of 98", "3 of 98"]]) +
     "<p>Over the same 98 days USDT traded 0.100% under one dollar on average. Ether shows the same picture: −0.103% as published, −0.002% corrected.</p>" +
     take("About 95% of the discount of these 98 days was the price of USDT."),
     "Coinbase Exchange (BTC-USD, ETH-USD, USDT-USD) and Binance (BTCUSDT, ETHUSDT), hourly closes; DefiUp calculation.")

page(3, "03 The whole year", "The premium chart is a USDT chart.",
     chart("prem1230/c_month.svg") +
     "<p>One streak could be chance, so we tested every day of 2026 up to 29 December. The two bars of each month are nearly twins. The correlation of the daily values is 0.99.</p>" +
     tbl(["Bitcoin, 363 days of 2026", "Value"], [["Average premium as published", "−0.072%"], ["Average premium, corrected", "−0.002%"], ["Days within 0.025% of zero after the correction", "358 of 363"]]) +
     "<p>The spring shows the other direction. From 8 to 27 April the index was positive every day. Read literally, that is American buying. In those weeks USDT traded slightly above one dollar.</p>" +
     take("A red premium says that USDT is under one dollar. A green one says that it is above."),
     "Coinbase Exchange and Binance hourly closes, 1 January to 29 December 2026; DefiUp calculation.")

page(4, "04 What was real", "Three days, and they followed a hack.",
     tbl(["Bitcoin, corrected premium", "Value"], [["30 October", "−0.069%"], ["31 October", "−0.094%"], ["1 November", "−0.058%"]]) +
     "<p>These are the only days of the year below −0.05% after the correction. Binance was hacked on 29 October and stopped withdrawals until 1 November. For three days Bitcoin was really more expensive there than on Coinbase. The Block Research found the same gap against two other exchanges, OKX and Bybit, and explains it with arbitrage that could not run while withdrawals were closed. That is a story about one exchange under stress, not about buyers in the United States.</p>"
     "<p>Why is the rest so small? Trading firms buy on the cheaper side and sell on the dearer one until only their costs are left. A lasting gap of 0.1% between two of the largest exchanges would be free money.</p>" +
     take("A corrected gap that lasts for days is rare. When it comes, look first at the exchange, then at the country."),
     "Coinbase Exchange and Binance hourly closes, DefiUp calculation; The Block Research on the Binance incident.")

page(5, "05 A correction of our own", "Two ways to correct the index do not agree.",
     chart("prem1230/c_dec.svg") +
     "<p>CryptoQuant publishes a corrected index too. On average it agrees with the direction: −0.031% over the last 30 days against −0.098% as published. But day by day it jumps. It shows seven days below −0.05%: 4, 5, 7, 13, 15, 18 and 19 December. In our calculation there is none; the lowest day is 3 December at −0.025%.</p>"
     "<p>We do not know which USDT price goes into that index. If the prices are not from the same moment, false gaps appear on fast days. The two largest are 4 and 5 December, in the middle of the crash.</p>"
     "<p>This morning we quoted those seven days in a post as days with a clear discount. The hourly prices do not confirm them. On Tuesday we had also called the negative premium of Ether weak US demand. That was wrong as well.</p>" +
     take("With a gap this small, the time stamp matters more than the formula. Use three prices of the same hour."),
     "CryptoQuant (Coinbase premium index and its corrected version for Bitcoin, 30 November to 29 December); Coinbase Exchange and Binance; DefiUp calculation.")

page(6, "06 What the numbers can still tell", "Something, but not what the headline says.",
     "<p><b>The corrected premium and the US funds.</b> On 25 trading days since 23 November we compared it with the flows of the US Bitcoin ETFs. On the 8 days with inflows the corrected premium averaged +0.003%, on the 17 days with outflows −0.007%. The correlation is 0.77, and 0.68 without the crash of 3 and 4 December. The direction makes sense. The size is less than a hundredth of a percent, and 25 days are few.</p>"
     "<p><b>The published premium and the next week.</b> A cheap USDT often comes with a nervous market:</p>" +
     tbl(["Published premium that day", "Days", "Median BTC move, next 7 days", "Weeks up"], [["Below −0.10%", "126", "−2.6%", "31%"], ["−0.10% to 0", "187", "−0.5%", "45%"], ["Zero or higher", "43", "+1.2%", "63%"]]) +
     "<p>This is not a trading signal. The 7-day windows overlap, so the real number of cases is far smaller, and Bitcoin lost almost half of its value in 2026. The index also looks backwards: its link with the week before (correlation 0.48) is stronger than with the week after (0.25).</p>" +
     take("Read the published index as a thermometer of the stablecoin market, not as a count of American buyers."),
     "Farside Investors (ETF flows), Coinbase Exchange, Binance; DefiUp calculation.")

page(7, "07 How to read it from now on", "Three quick checks before you share the chart.",
     "<ol><li><b>Look at USDT first.</b> If USDT/USD is at 0.999, a premium of −0.10% is exactly zero demand information.</li>"
     "<li><b>Correct it.</b> Published premium minus the distance of USDT from one dollar, both from the same hour.</li>"
     "<li><b>Ask for a second witness.</b> US demand shows in the ETF flows. On 29 December they were −$13M for Bitcoin and −$20M for Ether.</li></ol>"
     "<p>Limits of this note: one exchange pair, hourly closing prices, one year. A demand that comes and goes within minutes would not show here. And a neutral premium is not a bullish sign. It only removes one bearish argument.</p>" +
     closing("What would change our view: a corrected premium beyond ±0.05% for several days without trouble at one of the exchanges."),
     "Farside Investors, 29 December; Coinbase Exchange, Binance; DefiUp analysis.")
