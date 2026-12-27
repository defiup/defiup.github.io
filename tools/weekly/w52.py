# Weekly Report W52/2026. Text and numbers of the gated PDF of 27 December 2026.
META = dict(key="w52", iso="2026-12-27", week="Week 52/2026 · Monthly: December", tag="Weekly Report · W52 (Monthly: December)",
 title="Bitcoin led. Volatility cooled. ETH still waits for a buyer.",
 sub="Bitcoin gained 6.3% and Ether 2.5%, on a short squeeze and one strong day for US Bitcoin ETFs. This edition also closes December: what the crash changed, and how our forecasts scored.",
 short="Bitcoin gained 6.3% and Ether 2.5% on a short squeeze and one strong ETF day. With December in review and our forecasts scored.",
 date="27 December 2026", read="12 min read", pdf="DefiUp_Weekly_Report_W52_2026.pdf", hero="assets/img/docs/w52_hero.jpg", thumb="assets/img/docs/w52_thumb.jpg",
 keys=["ETH/BTC fell 3.6%: Bitcoin rose 6.3% to $49,304 and Ether 2.5% to $1,578 (Coinbase, Monday to Saturday close).",
  "BTC spot ETFs took in $7.6M, thanks to $281.7M on 24 December alone. ETH ETFs took in $16.8M, a second small inflow week (Farside Investors).",
  "Deribit's ETH DVOL fell from 74.4 to 66.5, while the price moved at a pace of about 61.",
  "Christmas expiry: Bitcoin settled at 49,697, far below a max pain of 60,000. The magnet did not work.",
  "Forecast scorecard for December: 32 settled, 23 on the right side, Brier score 0.181."])

page(2, "01 The week in numbers", "Bitcoin beat Ethereum by almost 4 points. Two bursts did all the work.",chart("w52/c_index.svg")+
 tbl(["Monday 21 Dec 00:00 UTC to Saturday close (27 Dec 00:00 UTC)","Value"],[["ETH (Coinbase)","$1,540.26 to $1,578.12, +2.5%"],["BTC (Coinbase)","$46,402.85 to $49,303.86, +6.3%"],["ETH/BTC","0.03319 to 0.03201, −3.6%"],["ETH week low (22 Dec) and high (25 Dec)","$1,444 and $1,624"],["BTC week low (21 Dec) and high (25 Dec)","$44,425 and $50,681"]])+
 "<p>The first burst came on Tuesday evening, when short sellers were forced to buy back. The second came on Thursday, when US funds bought. Between them the market drifted. ETH traded above $1,600 on two days and closed below it on both.</p>"+
 take("Last week ETH led. This week the lead went back to Bitcoin, because the new money went there."),"Coinbase ETH-USD and BTC-USD, daily and hourly; DefiUp calculation.")
page(3, "02 What moved prices", "A research note, an inflation print, an expiry and two security scares.",
 tbl(["Time (UTC)","Event","Reaction"],[["22 Dec, evening","Anthropic publishes AI-written cryptography notes on quantum-safe upgrades; shorts are squeezed","BTC $45,369 to $49,500 in 3h"],["23 Dec, 13:30","US core PCE inflation rises to 3.4%, the highest since November 2023","ETH −0.5% in 6h"],["24 Dec","US Bitcoin ETFs take in $282M, the most since 8 Dec","BTC +4.6% on the day"],["25 Dec, 08:00","Deribit's quarterly expiry, $11B on paper","settled without a shock"],["25 Dec","Coinbase confirms a theft of company funds; customer funds are safe, it says","the company gave no loss figure"],["25 to 26 Dec","Breach at Launchnodes, a Lido node operator; 259,596 staked ETH moved out as a precaution","stETH 0.06% under ETH"]],left=2)+
 "<p>The Tuesday jump was real, but its cause does not repair anything yet: the notes are ideas, not a change to Bitcoin. The move faded within a day. Thursday's was different, because money stood behind it.</p>"
 "<p>Two security stories in two days left no lasting mark on prices. That is a sign of a calmer market, not of a safer one.</p>"+
 take("Squeezes make headlines. Flows make trends. Only one day of this week had flows."),
 "Coinbase, BEA, Bloomberg Tax, investingLive, Cointelegraph, Farside Investors, Deribit, Lido forum, CoinGecko; reactions measured by DefiUp on Coinbase prices.")
page(4, "03 ETF flows", "One day saved the week for Bitcoin funds. ETH funds had a second small inflow.",chart("w52/c_etf.svg")+
 tbl(["Trading day, $ million","BTC","ETH"],[["Mon 21 Dec","−216.6","+26.6"],["Tue 22 Dec","−77.3","−32.5"],["Wed 23 Dec","+19.8","−13.7"],["Thu 24 Dec","+281.7","+36.4"],["Week 52","+7.6","+16.8"],["Week 51","−902.4","+47.7"],["2026 to 24 Dec","−7,448.7","−1,709.6"]])+
 "<p>Last week we wrote that a second positive week for ETH funds would make the turn more than a pause. It came, but at $16.8M it is too small to prove anything. With four trading days left, both groups are heading for their first year of net outflows.</p>"+
 take("The selling has slowed. That is not the same as buying. Monday's flows are the first test."),
 "Farside Investors, by trading day; US markets were closed on 25 December. Sums by DefiUp.")
page(5, "04 Implied volatility", "The market charged 74 for ETH volatility on Monday. The week delivered about 61.",chart("w52/c_dvol.svg")+
 tbl(["Annualised, %","ETH","BTC"],[["Implied (DVOL), Monday 00:00","74.4","69.7"],["Implied (DVOL), Saturday close","66.5","61.2"],["What prices really did, hourly closes","61","60"]])+
 "<p>Implied volatility is what options cost; realised volatility is what the price did. Protection bought on Monday was priced above what this week delivered, although DVOL looks 30 days ahead and one week does not settle the account.</p>"
 "<p>One oddity: a one-week Bitcoin option now costs more volatility than an Ether one, 62 against 58. Normally it is the other way round. We checked the few earlier cases and found no signal in it.</p>"+
 take("Fear is leaving the price of options faster than it leaves the headlines."),
 "Deribit DVOL, hourly; Coinbase hourly closes; Laevitas (one-week volatility, 27 Dec 07:29 UTC); DefiUp calculation.")
page(6, "05 The Christmas expiry", "Max pain said 60,000. Bitcoin settled at 49,697.",
 tbl(["25 Dec, 08:00 UTC, Deribit","BTC","ETH"],[["Settlement price","49,697","1,572"],["Max pain before the expiry","60,000","1,700"],["Settlement against max pain","−17.2%","−7.5%"],["Value of the expiring options at market price","$542M","$76M"],["Put/call ratio by open interest, before","0.69","0.58"],["Put/call ratio by open interest, 27 Dec","0.79","0.77"]])+
 "<p>Max pain is the price at which option buyers as a group lose the most. A popular idea says price is pulled towards it before an expiry. This quarter it was not.</p>"
 "<p>The size also needs reading with care. The expiry was $11B on paper, but the options were worth about $0.6B at market prices, because most of the calls sat far above the price and expired worthless.</p>"
 "<p>After the expiry the put/call ratio jumped. That is not new fear. Old calls left the book, so the puts that stayed weigh more.</p>"+
 take("Read an expiry by what the options are worth, not by the headline number, and read the put/call ratio only after asking what just left the book."),
 "Deribit option chain and delivery prices, read 25 and 27 Dec; DefiUp calculation.")
page(7, "06 Leverage and positioning", "Leverage eased in Ether and grew in Bitcoin.",
 tbl(["Perpetual futures, four exchanges, in coins (27 Dec)","Open interest","Week"],[["ETH","5.94M","−2.8%"],["BTC","269K","+3.7%"]])+
 tbl(["ETH positioning","Value"],[["Open interest against 2 Dec, before the crash","+6.9%"],["Forced trades above the price, mostly shorts","1,624 to 1,640"],["Forced trades below the price, mostly longs","1,508 to 1,520"],["29 Jan options: extra volatility paid for puts over calls","6.1 points"],["Largest ETH option position: 29 Jan puts at 1,400","28.3K ETH"]])+
 two("What supports the move",["The rise did not lean on new Ether leverage this week.","Shorts above 1,624 would have to buy if price breaks out."],"What makes it fragile",["Open interest is still higher than before the December crash: the excess was never cleared.","The Coinbase premium stayed negative at every daily close: US spot buyers did not lead."])+
 take("The clean-out that usually marks a bottom has not happened in leverage yet."),
 "Binance, OKX, Bybit and Deribit public APIs (27 Dec 05:50 UTC); CoinGlass and CoinAnk liquidation maps; Deribit; CryptoQuant; DefiUp calculation.")
page(8, "07 On-chain: cheap, not turning", "Bitcoin closed one day above its average holder cost, then slipped back.",
 tbl(["Bitcoin","Value"],[["Average holder cost (realized price)","$49,508"],["Close on 25 Dec | 26 Dec","$49,873 | $49,304"],["Average cost of short-term holders","$57,111"],["Average cost of long-term holders","$46,413"],["Bottom signs present | turn signs present (CryptoKeyhole)","10 of 12 | 0 of 10"]])+
 tbl(["Ethereum","Value"],[["Price against average holder cost","−31%"],["Coinbase premium index, 26 Dec","−0.089"],["Left exchanges in the week","472K ETH"],["Of which Bitfinex alone, on two days","406K ETH"]])+
 "<p>The 25 December close was Bitcoin's first above its realized price in three weeks. We looked at the nine earlier first returns since 2012: six fell back within 30 days. This one lasted a day.</p>"
 "<p>The Ether outflow looks like accumulation until you see that one exchange made 86% of it in two transfers. That is most likely a wallet move. We do not count it as buying.</p>"+
 take("By most on-chain measures the market is cheap. None of them says it has turned."),
 "LookIntoBitcoin and CryptoQuant pages (27 Dec, 26 Dec closes), CryptoKeyhole (cryptokeyhole.com, CC BY 4.0), Coinbase; DefiUp calculation.")
page(9, "08 Ethereum staking and DeFi", "Eight times more ETH waits to leave than to enter. The queue is still shrinking.",
 tbl(["Staking","Value"],[["Waiting to leave | to enter","1.23M | 0.16M ETH"],["Exit queue on 18 Dec","1.51M ETH"],["Staking yield: Lido | ether.fi","2.27% | 2.24%"],["stETH against ETH, after the Launchnodes breach","−0.06%"]])+
 tbl(["Aave v3 on Ethereum","Rate"],[["Borrow USDC","4.58%"],["Borrow WETH","1.90%"],["Supply WETH","1.31%"]])+
 "<p>The headline about eight times more exits than entries is correct. What it leaves out is the direction: the exit queue is 18% shorter than on 18 December.</p>"
 "<p>Borrowing dollars costs 4.58%, while staked Ether earns about 2.3%. A loop that borrows dollars to hold staked Ether loses money every day unless the price rises.</p>"
 "<p>The Launchnodes breach is the event to follow. Lido is taking all of that operator's validators out. No sign of stolen validator keys has been reported, and the stETH price shows no stress.</p>"+
 take("Dollar demand is strong and Ether demand is weak in DeFi. That is a cautious market, not a broken one."),
 "validatorqueue.com, DefiLlama and CoinGecko (27 Dec), Lido forum; DefiUp calculation.")
page(10, "09 Macro and rates", "Stocks rose, fear fell, and the US 10-year stayed above 5%.",
 tbl(["10-year government yields","Level","5 sessions, points"],[["United States","5.04%","+0.05"],["Germany","3.26%","+0.08"],["Japan","2.72%","+0.03"],["China","1.55%","+0.04"]])+
 tbl(["Markets (24 and 25 Dec closes)","Value"],[["S&P 500 | Nasdaq 100, five sessions","+2.5% | +1.7%"],["VIX | MOVE","14.8 | 82.7"],["Dollar index | USD/JPY","106.4 | 161.92"],["US bonds (AGG): time below their peak","76 months"],["Fed: odds of a hike on 27 Jan (CME FedWatch)","85.0%"]])+
 "<p>Core inflation at 3.4% keeps the Fed on a hiking path. A 10-year yield above 5% pays investors to wait, and that is the main brake on every risk asset, crypto included.</p>"
 "<p>China tells the opposite story. Its 10-year touched a record low of 1.49% on 17 December, because money there hides in bonds while credit demand is weak.</p>"+
 take("Macro is neutral with a rate risk. Calm stocks help; a yield above 5% does not."),
 "Eastmoney, CNBC, Yahoo Finance, TradingView index closes, BEA, CME FedWatch; read 27 Dec.")
page(11, "10 ETH technical map", "The short trend points up. The big one is still down.",chart("w52/c_tech.svg")+
 tbl(["Level","Why it matters"],[["1,624","The week's high. A daily close above it breaks the stall. It also clears the round 1,600"],["1,650","50-day average, the first stop after a break"],["1,520","24 December low. A daily close below it ends this rebound"],["1,458 to 1,477","Busiest prices of the last 30 days: weak support"],["1,241","December low. Losing it resumes the downtrend"]],left=9)+
 "<p>Lines on a chart show where many traders look; they do not predict. In our own test on 14 coins, price turned at Fibonacci levels (0.382, 0.5 and 0.618) 52.3% of the time, against 53.4% at made-up levels of the same swing. That is why every trigger here is a daily close.</p>"+
 take("Neutral between 1,520 and 1,624. Outside that range the market has chosen."),
 "Coinbase daily candles (27 Dec 11:23 UTC); DefiUp levels and test.")
page(12, "11 December in review", "A crash in the first week, then three weeks of repair.",chart("w52/c_month.svg")+
 tbl(["December, to the close of 26 Dec","ETH","BTC"],[["Change since the 1 Dec open","−5.1%","−17.2%"],["Low, 5 Dec","$1,241","$40,788"],["Rebound from the low to the 26 Dec close","+27.2%","+20.9%"],["ETF flows, $ million (to 24 Dec)","−191.2","−1,699.0"],["ETF flows in November, $ million","−1,488","−6,204"]])+
 "<p>The crash of 3 to 5 December followed a US government call on 2 December to move faster to quantum-safe cryptography, which the market read as a threat to Bitcoin. On 5 December OpenAI and Anthropic said the weaknesses their AI models had found are no immediate threat, and prices turned the same day. Over the month ETH lost less than a third of what Bitcoin lost.</p>"
 "<p>ETH implied volatility peaked at 135 on 4 December and has halved since. The price has recovered part of the fall. The missing piece is demand: ETF flows went from heavy selling to almost nothing, not to buying.</p>"+
 take("December ended the panic. It did not start a trend."),
 "Coinbase daily candles, Deribit DVOL, Farside Investors; crash background: Decrypt, Crypto Briefing. DefiUp calculation.")
page(13, "12 Events and volatility", "Five scheduled events, five times volatility fell afterwards.",
 tbl(["Event in December","ETH, 6h after","BTC, 6h after","ETH DVOL, before and after"],[["4 Dec, US jobs report","−2.0%","−6.2%","77.6 to 76.0"],["9 Dec, Fed decision","−1.1%","−2.3%","74.7 to 74.0"],["10 Dec, US CPI","−0.1%","−1.6%","76.2 to 75.3"],["18 Dec, Bank of Japan","+0.8%","+0.4%","76.1 to 72.1"],["23 Dec, US PCE","−0.5%","−0.3%","72.8 to 71.0"]])+
 "<p>Before a scheduled event, traders buy protection and options get more expensive. When the number is out, the unknown is gone and that extra price goes with it. It happened after all five big releases of the month, whichever way the price went.</p>"
 "<p>A popular pattern says crypto sells off before a central-bank meeting and recovers after it. In December only the Bank of Japan decision looked like that: one case in five.</p>"
 "<p>Five events are a small sample. We will keep the table running through 2027 and report it when it holds enough cases to mean something.</p>"+
 take("Around a known date the question is not only where price goes, but how much of the move is already paid for."),
 "Deribit DVOL and Coinbase prices (TradingView feed), about six hours after each release; DefiUp calculation.")
page(14, "13 Forecast scorecard", "32 forecasts settled, 23 on the right side, Brier score 0.181.",chart("w52/c_cal.svg")+
 tbl(["December scorecard (forecasts written since 6 Dec)","Value"],[["Settled","32"],["On the right side of 50%","23"],["On the wrong side","9"],["Brier score (0 is perfect, 0.25 is a coin flip)","0.181"]])+
 "<p>Each point groups forecasts by the probability we gave. On the dashed line, our words match reality. Two weak spots stand out: events we called unlikely, at 20% to 40%, happened four times in ten; near-even calls came true only once in five. Few cases sit in each group, so this will move.</p>"+
 tbl(["What we wrote last week","What happened"],[["Constructive if ETH holds above 1,538 through the expiry","It did not hold: closes of 1,486 and 1,524 on 21 and 23 Dec, then a settlement at 1,572"],["Cautious if the US 10-year moves above 5% after PCE","It did: 5.04% on 24 Dec"]],left=9)+
 take("Every forecast stays public, right or wrong: defiup.github.io/track-record"),
 "DefiUp track record, 27 Dec; one forecast (26 Dec volatility) was scored after this week's post, which showed 31 and 22.")
page(15, "14 Week ahead", "US funds come back on Monday. That is the first real test.",
 tbl(["Date (UTC)","Event"],[["Mon 28 Dec","US stocks and ETFs trade again after the holiday"],["Wed 30 Dec, 19:00","Minutes of the Fed's December meeting"],["Fri 1 Jan, 08:00","Weekly options expiry on Deribit"],["Mon 18 Jan","US stablecoin rules under the GENIUS Act start"],["Wed 27 Jan","Fed decision"]],left=2)+
 tbl(["New public forecasts, logged 27 Dec","Probability"],[["ETH: at least one daily close above $1,624.40, by 3 Jan","53%"],["ETH: at least one daily close under $1,508, by 3 Jan","32%"],["ETH spot ETFs: positive net flow, 28 to 31 Dec (Farside)","52%"],["ETH DVOL under 70 at 23:00 UTC on 3 Jan","70%"],["BTC: at least one weekly close above $54,000, by 31 Jan","27%"],["Fed raises its rate on 27 Jan","87%"]])+
 two("Constructive if",["ETH closes a day above 1,624 with ETF inflows behind it.","Bitcoin holds above $49,508 for more than a day."],"Cautious if",["ETH closes a day below 1,520.","The US 10-year keeps rising above 5% while ETFs lose money."])+
 closing('Bottom line: cheap, calmer, and still without a steady buyer. Short term neutral to slightly positive, long term constructive.'),
 "Federal Reserve calendar, Deribit, OCC (GENIUS Act rule), CME FedWatch; forecasts and view by DefiUp.")
