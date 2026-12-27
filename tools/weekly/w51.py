# Content of Weekly Report W51/2026, same text and numbers as the gated PDF (built 2026-12-20).
META = dict(key="w51", iso="2026-12-20", week="Week 51/2026", tag="Weekly Report · W51",
 title="ETH climbed out of the storm. The fuel is partly borrowed.",
 sub="Ether gained 5.9% while Bitcoin lost 1.4%, after a panic low on 16 December. ETF money came back to ETH, but leverage rebuilt faster than US spot demand, and option buyers are paying up for downside protection.",
 short="ETF money came back to ETH, but leverage rebuilt faster than US spot demand, and put skew is near its highest since late 2022.",
 date="20 December 2026", read="12 min read", pdf="DefiUp_Weekly_Report_W51_2026.pdf", hero="assets/img/w51_hero.jpg", thumb="assets/img/w51_thumb.jpg",
 keys=['ETH/BTC rose 7.5%, from 0.03083 to 0.03313 (Coinbase, Monday to Saturday close).', 'ETH spot ETFs took in $47.7M, their first weekly inflow in 12 weeks; BTC ETFs lost $902.4M (Farside Investors).', 'ETH perp open interest rose 7.8% in 7 days to 6.19M ETH, a 1-year z-score of +3.3: part of the rebound was built on borrowed money.', 'Put skew is near its highest since late 2022, in our 7-year rebuild of ETH implied volatility from 16.8 million Deribit trades.'])
page(2, "01 The week in numbers", "ETH beat Bitcoin by 7.5 points in a week that began in panic.",
     chart("w51/c_index.svg") +
     tbl(["Monday 14 Dec 00:00 UTC to Saturday close (20 Dec 00:00 UTC)", "Value"], [
         ["ETH (Coinbase)", "$1,473.83 to $1,561.45, +5.9%"],
         ["BTC (Coinbase)", "$47,813.8 to $47,133.0, −1.4%"],
         ["ETH/BTC", "0.03083 to 0.03313, +7.5%"],
         ["ETH week low (16 Dec, 18:00 UTC) and high (19 Dec, 09:00 UTC)", "$1,311 and $1,575"],
         ["ETH share of total crypto market cap", "10.5% to 11.1%"]]) +
     take("A 20% swing from low to high inside one week. The relative move matters more than the absolute one: ETH led while BTC still sold off."),
     "Coinbase ETH-USD and BTC-USD hourly, TradingView CRYPTOCAP:ETH.D (TradingView feed, to 20 Dec 00:00 UTC); DefiUp calculation.")

page(3, "02 What moved prices", "Macro stopped being the threat. Ethereum-specific news did the lifting.",
     tbl(["Time (UTC)", "Event", "Reaction"], [
         ["16 Dec, 18:00", "Fear peaks; ETH low $1,311 and BTC low $42,641 an hour later", "ETH DVOL 80.5"],
         ["17 Dec", "ECB raises deposit rate to 2.75%, its third hike this year; BoE holds at 4%", "–"],
         ["18 Dec", "Bank of Japan hikes to 1.50%, a 31-year high; USD/JPY closes at 161.8", "no yen shock"],
         ["18 Dec, 16:53", "Ethereum developers put post-quantum security first (The Block)", "ETH +2.1% in 6h"],
         ["18 Dec, 20:42", "SEC staff lets Bullish and Equiniti turn shares into tokens", "ETH +4.2%, BTC +1.0% in 6h"]], left=2) +
     "<p>The week's central-bank decisions passed without stress. The yen stayed weak after the Bank of Japan, so the feared carry-trade unwind did not come.</p>"
     "<p>What moved ETH more than BTC was specific to Ethereum: a clear roadmap answer to the quantum-risk story that weighed on Bitcoin, and a regulatory step for tokenised shares, a story the market ties closely to Ethereum.</p>" +
     take("When macro risk fades, crypto trades its own stories again. This week those stories favoured Ethereum."),
     "Deribit, Coinbase (TradingView feed), ECB, Bank of Japan, Bank of England, CNBC, The Block, CoinDesk; reactions measured by DefiUp on Coinbase hourly prices.")

page(4, "03 ETF flows", "ETH spot ETFs had their first weekly inflow in 12 weeks. BTC ETFs lost $902M.",
     chart("w51/c_etf.svg") +
     tbl(["Trading day, $ million", "BTC", "ETH"], [
         ["Mon 14 Dec (revised)", "−293.2", "−46.5"], ["Tue 15 Dec", "−250.8", "+14.0"], ["Wed 16 Dec", "−281.6", "−12.0"],
         ["Thu 17 Dec", "−89.4", "+49.2"], ["Fri 18 Dec", "+12.6", "+43.0"], ["Week", "−902.4", "+47.7"]]) +
     "<p>ETH funds took in money on three of five days, with the two largest inflows at the end of the week. BTC outflows faded late in the week and turned into a small inflow on Friday.</p>" +
     take("Institutional flow turned before price confirmed. A second positive week for ETH ETFs would make this more than a pause."),
     "Farside Investors, by trading day (Monday 14 Dec revised from −289.0 to −293.2 for BTC).")

page(5, "04 Implied volatility", "Volatility spiked with the panic and then settled back where it started.",
     chart("w51/c_dvol.svg") +
     tbl(["Deribit DVOL", "Monday", "Peak (16 Dec, 18:00)", "Saturday close"], [
         ["ETH", "71.9", "80.5", "73.3"], ["BTC", "66.7", "82.0", "66.9"]]) +
     "<p>BTC volatility jumped more than ETH volatility at the low, then fell back faster. Both ended the week close to their Monday levels: the rebound calmed the options market instead of creating a new spike in fear.</p>" +
     take("Options are not pricing a crash. They are pricing a wide range, with ETH still carrying more expected movement than BTC."),
     "Deribit DVOL (TradingView feed), hourly, 14 Dec 00:00 to 20 Dec 00:00 UTC.")

page(6, "05 Skew: seven years of put demand", "Traders are paying more for ETH downside protection than at almost any time since late 2022.",
     chart("iv_chart_rr25_30.png") +
     tbl(["Quarterly expiry, 25 Dec 2026 (Deribit)", "Value"], [
         ["Max pain", "$1,770"], ["Open interest: calls | puts", "614K | 247K ETH"]]) +
     "<p>The chart shows the 30-day, 25-delta risk reversal (put implied vol minus call implied vol), as a weekly mean. Above zero, puts cost more than calls. The weekly reading is now near its highest level since late 2022, the last time ETH was working through a deep bear-market low.</p>"
     "<p>The open interest for Friday's quarterly expiry is the other side of the same picture: most open contracts are calls, yet new money keeps paying up for puts. Positioning hopes for upside; pricing insures against the downside.</p>" +
     take("Expensive puts during a rally usually mean the market does not trust it yet. For option sellers, that is where the premium is."),
     "DefiUp 7-year ETH implied-volatility history built from Deribit option trades (weekly mean, to 19 Dec); Deribit public API, 20 Dec 14:00 UTC.")

page(7, "06 Method", "We rebuilt seven years of ETH implied volatility from 16.8 million trades.",
     chart("iv_chart_atm30_dvol.png") +
     tbl(["Check against Deribit DVOL, Mar 2021 to Dec 2026", "Result", "Pass mark"], [
         ["Correlation of levels", "0.989", "≥ 0.95"], ["Correlation of daily changes", "0.922", "≥ 0.50"],
         ["Lowest single-year correlation", "0.965", "≥ 0.85"], ["Coverage of days", "97.4%", "≥ 90%"]]) +
     "<p>Almost every Deribit ETH option trade since 2019 carries its own implied volatility. We fitted a smile for each day from those trades: a forward price interpolated between expiries, four-hour fits with a daily median to handle crash days, and flags for points outside the traded delta range. The rules and pass marks were written and hashed before the first run.</p>"
     "<p>2019 and 2020 have no DVOL to check against, so they are labelled unverified. From 2021 the rebuilt series tracks DVOL closely, and it adds what DVOL cannot show: skew and term structure, every day, for seven years.</p>" +
     take("An index tells you the level of fear. The full smile tells you where the fear sits."),
     "Deribit ETH option trades 2019 to 2026, Deribit DVOL; DefiUp calculation with pre-registered pass marks.")

page(8, "07 Leverage and US spot demand", "Part of the rebound was built on borrowed money.",
     tbl(["ETH perpetual futures and spot demand", "Value"], [
         ["Open interest, Binance, OKX, Bybit and Deribit (20 Dec)", "6.19M ETH"], ["Change in 7 days", "+7.8%"],
         ["Open interest, 1-year z-score", "+3.3"], ["Funding, 7-day annualised to 17 Dec: BTC | ETH", "+3.6% | +3.2%"],
         ["Coinbase premium at daily closes this week", "negative, 5 of 5"]]) +
     '<div class="two"><div><h3>What supports the move</h3><ul><li>Funding is still modest: longs are not paying up to stay in.</li><li>ETF inflows show real money arriving.</li></ul></div>'
     '<div><h3>What makes it fragile</h3><ul><li>Open interest is three standard deviations above its 1-year average.</li><li>Coinbase traded below Binance at every daily close we have: US spot buyers did not lead.</li></ul></div></div>' +
     take("A rally carried by new leverage without US spot demand can reverse fast. Watch whether open interest falls while price holds."),
     "Binance, OKX, Bybit and Deribit public APIs (20 Dec 05:45 UTC); Coinbase and Binance ETH-USD(T) via TradingView; DefiUp calculation.")

page(9, "08 On-chain", "Bitcoin's on-chain picture still looks like a bottoming process, not a bottom.",
     tbl(["Bitcoin (CryptoQuant)", "Value"], [
         ["Exchange netflow, 17 Dec", "−57,973 BTC"], ["Apparent demand, 30 days", "+508,637 BTC"],
         ["Long-term holders, 30-day net position", "−1.59M BTC"], ["Short-term holder cost basis (19 Dec)", "$58,191"]]) +
     tbl(["Valuation (Coin Metrics)", "ETH", "BTC"], [["MVRV", "0.83", "0.95"]]) +
     "<p>Coins are leaving exchanges and 30-day apparent demand is positive. Against that, long-term holders are still net sellers, and recent buyers sit about 19% under water: BTC was $46,902 on 19 Dec against a short-term holder cost of $58,191.</p>"
     "<p>Both assets trade below their holders' average cost (MVRV below 1). Historically that has been a value zone, but not a timing signal.</p>" +
     take("Accumulation is under way while older holders distribute. A bottom needs the selling from long-term holders to stop."),
     "CryptoQuant (pages read 20 Dec), Coin Metrics; checked by DefiUp.")

page(10, "09 Macro and central banks", "Fear in stocks and bonds eased. Rates are still the risk.",
     tbl(["Central banks this week", "Rate"], [
         ["Bank of Japan (hike, 18 Dec)", "1.50%"], ["ECB deposit rate (hike, 17 Dec)", "2.75%"], ["Bank of England (hold, 17 Dec)", "4%"],
         ["Fed hike probability, 27 Jan 2027 (futures, DefiUp calculation)", "93%"]]) +
     tbl(["Markets, 18 Dec closes", "Value"], [
         ["10-year yield: US | Japan | China", "4.98% | 2.70% | 1.51%"], ["US 2-year | 30-year", "4.81% | 5.37%"],
         ["Dollar index | USD/JPY", "106.3 | 161.8"], ["VIX | MOVE", "17.4 | 87"]]) +
     "<p>Equity and bond volatility both fell and the Bank of Japan hike passed quietly. But the US 10-year is near 5% and fed funds futures price a January hike as very likely. That keeps the cost of money high for every risk asset, crypto included.</p>" +
     take("Macro is neutral for now, with one clear risk: a US 10-year above 5% would weigh on any crypto rally."),
     "Bank of Japan, ECB, Bank of England, CME 30-day fed funds futures (DefiUp calculation, FedWatch method), Eastmoney, CNBC, Yahoo Finance.")

page(11, "10 Week ahead, levels and what changes the view", "A thin holiday week with a large expiry on Friday.",
     tbl(["Date (UTC)", "Event"], [
         ["Wed 23 Dec, 13:30", "US PCE inflation for November"], ["Fri 25 Dec, 08:00", "Deribit quarterly expiry; max pain $1,770"],
         ["Fri 25 Dec", "US markets closed for Christmas"], ["Mon 18 Jan 2027", "US stablecoin law (GENIUS Act) takes effect"],
         ["Wed 27 Jan 2027", "Fed decision"]], left=2) +
     tbl(["ETH levels", "Price"], [["Large-holder cost basis (CryptoQuant)", "~1,600"], ["Old range top, now support", "1,538"],
                                   ["Next support", "1,507"], ["Average holder cost (realized price, Coin Metrics)", "$1,879"]]) +
     '<div class="two"><div><h3>Constructive if</h3><ul><li>ETH holds above 1,538 through the expiry.</li><li>ETF inflows continue and the Coinbase premium turns positive.</li></ul></div>'
     '<div><h3>Cautious if</h3><ul><li>ETH closes back below 1,538 with open interest still high.</li><li>The US 10-year moves above 5% after PCE.</li></ul></div></div>' +
     closing('Question for derivatives traders: when put skew is this high during a rally, do you read it as hedging demand from spot holders, or as a sign the rally is not trusted?'),
     "US Bureau of Economic Analysis release schedule, Deribit, Troutman Pepper (GENIUS Act), CryptoQuant, Coin Metrics.")

