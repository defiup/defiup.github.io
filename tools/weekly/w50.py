# Weekly Report W50/2026. Same text and numbers as the report first published on 13 December 2026 as slides; set in the common template on 27 December 2026.
META = dict(key="w50", iso="2026-12-13", week="Week 50/2026", tag="Weekly Report · W50",
 title="Fed priced in. Fear deflated. Leverage stayed.",
 sub="The Fed hiked, CPI came in on target, and ETH implied volatility still dropped 18 points in a week. Money came back to Bitcoin ETFs, but leverage stayed and US buyers have not returned.",
 short="The Fed hiked, CPI came in on target, and ETH implied volatility still dropped 18 points in a week.",
 date="13 December 2026", read="8 min read", pdf="DefiUp_Weekly_Report_W50_2026.pdf", hero="assets/img/docs/w50_hero.jpg", thumb="assets/img/docs/w50_thumb.jpg",
 note="First published as slides. Set in the common report layout on 27 December 2026; the numbers are the ones first published.",
 keys=["ETH rose 3.5% to $1,474 and BTC 3.1% to $47,942. The Fed-day high ($1,509) did not hold.",
  "Deribit's ETH DVOL fell from 90.5 to 72.8. Options had priced a move of about 3.2% in ETH for CPI; the 6-hour move was about 0.7%.",
  "BTC spot ETFs took in $571M, the first inflow week after six weeks of outflows. ETH ETFs lost $21.7M, an 11th straight outflow week, but the smallest of the streak (Farside Investors).",
  "Crash insurance is still expensive: 10-delta puts near the 91st percentile of their range, upside calls near the 3rd.",
  "ETH open interest was only about 5% below its 30-day high and funding stayed positive. No flush yet."])

page(2, "01 The week in numbers", "Both closed the week green, but the Fed-day high did not hold.",
     chart("w50/c_index.svg") +
     tbl(["Week of 7 to 13 December", "Value", "Change"], [
         ["ETH", "$1,474", "+3.5%"], ["BTC", "$47,942", "+3.1%"], ["ETH/BTC", "0.03075", "+0.4%"]]) +
     tbl(["Daily readings", "ETH", "BTC"], [["Week high, 9 Dec (Fed day)", "$1,509", "$49,999"], ["10 Dec (CPI day)", "$1,449", "$47,329"]]) +
     tbl(["ETH distance to dense liquidation levels", "Value"], [["To ~1,543 (above)", "+4.7%"], ["To ~1,398 (below)", "−5.2%"]]) +
     "<p>ETH edged ahead at the end. Fear deflated through the week, and price won back part of the December drop.</p>" +
     take("Both closed the week green and ETH edged ahead at the end, but the Fed-day high ($1,509) did not hold."),
     "TradingView (23:00 UTC close), Coinbase, Coinglass heatmap (10 Dec).")

page(3, "02 What moved prices", "The big events were priced in. Quantum headlines were not.",
     chart("w50/c_month.svg") +
     tbl(["Event", "What happened", "ETH reaction"], [
         ["Fed, 9 Dec", "+25 bp to 4.00–4.25%, priced at ~95%; the 2027 dot (4.6%) matched futures almost exactly", "−1.3% after 1h, −3.3% after 24h"],
         ["November CPI, 10 Dec", "3.7% y/y, core 2.9%, −0.1% m/m; options had priced a ~3.2% move, the 6-hour move was ~0.7%", "−0.2% after 1h, −1.4% after 24h"],
         ["9 Dec, an hour before the Fed", "Quantum and Ethereum Foundation headlines; BTC was flat. Causality not proven", "+3.3%"],
         ["10 Dec", "An 'elliptic curve' headline. Causality not proven", "−1.5%"],
         ["US stopgap funding to 19 March", "Passed the Senate 82–14; shutdown risk removed", "no material reaction"]], left=2) +
     "<p>The 5 December crash took ETH to ~$1,240 and pushed DVOL above 120. This week price recovered slowly while implied vol stepped down; the Fed and CPI added no new fear. Price is still below the $1,600–1,800 range that held before the crash.</p>"
     "<p>The biggest moves around the Fed were not from the Fed. The week's implied-vol spikes, up to +6 points in an hour, coincided with quantum and AI headlines.</p>"
     "<p>Regulation was neutral to supportive: an SEC broker-dealer framework for tokens, a crypto tax break in Hong Kong and Senate votes on new SEC and CFTC commissioners. Restrictions touched only a digital dollar and prediction markets. One warning sign came from private credit, where Blackstone limited withdrawals from one fund.</p>" +
     take("The market moved before the news, not after it. Technology headlines (quantum) mattered more for ETH than macro news: a new risk to track."),
     "Federal Reserve, BLS (via news), Deribit, Google News, DefiUp Event Recorder, SEC, Bloomberg, TradingView; reactions from DefiUp data.")

page(4, "03 ETF flows", "Money came back to Bitcoin ETFs. ETH had its smallest outflow of the streak.",
     chart("w50/c_etf.svg") +
     tbl(["$ million", "BTC", "ETH"], [["Mon 7 Dec", "+214", "−34"], ["Tue 8 Dec", "+418", "−10"], ["Wed 9 Dec", "+177", "+6"], ["Thu 10 Dec", "−41", "+19"], ["Fri 11 Dec", "−197", "−3"],
         ["Week", "+571.3", "−21.7"], ["December to 11 Dec", "−804", "−256"]]) +
     "<p>BTC saw its first inflow week after six weeks of outflows. ETH logged an 11th straight outflow week, but the smallest of the streak (prior week: −$365M).</p>" +
     take("The last two days were negative for both: inflows are not yet stable."),
     "Farside Investors (read 13 Dec); cross-checked with The Block (+$570.9M).")

page(5, "04 Implied volatility", "Events were priced in, and the fear premium was released.",
     chart("w50/c_dvol.svg") +
     tbl(["Implied volatility", "ETH", "BTC"], [["DVOL on 13 Dec", "72.8", "67.5"], ["Change on the week, points", "−17.7", "−23.4"]]) +
     "<p>ETH 7-day at-the-money implied vol fell from 96.4 to 67.2. On the 11 December expiry it fell from 82 to 63 within hours of CPI (−18.8 points): volatility sellers won the event.</p>" +
     take("Options are cheaper now. With three central banks and a Friday expiry ahead, a new vol spike is possible."),
     "Deribit DVOL via TradingView; vol surface from the Deribit order book.")

page(6, "05 Skew", "Puts are still expensive, and nobody pays for a rally.",
     chart("w50/c_skew.svg") +
     tbl(["30-day ETH options, vol points", "Value", "Place in its history"], [["25-delta risk reversal", "−9.6", "10th percentile"], ["10-delta put wing", "+22.1", "91st percentile"], ["Call wing", "−1.45", "3rd percentile"]]) +
     "<p>Fear of a drop got cheaper (skew 16.8 to 9.6), but far puts are still rich and calls are cheap.</p>" +
     take("The market still buys downside insurance and does not pay for a rally: typical of an unconfirmed bottom."),
     "Deribit order book (daily snapshot).")

page(7, "06 Leverage", "Leverage has not been flushed.",
     tbl(["ETH leverage", "Value"], [["Open interest, all exchanges (12 Dec)", "5.42M ETH ≈ $7.90B"], ["Distance from 30-day max (4 Dec)", "−5.1%"], ["Binance ETH perp open interest", "2.65M ETH ≈ $3.90B"],
         ["Open interest on 12 venues (Coinalyze)", "$10.07B"], ["Funding since 7 Dec", "positive"], ["Estimated leverage ratio", "0.648"]]) +
     "<p>A real flush means open interest down at least 10% with negative funding. Neither happened this week.</p>"
     "<p>On 11 December 153K ETH flowed into Binance, alongside a quantum headline and a 3.2% four-hour drop. Binance has been migrating cold wallets since 5 December, so part of this may be internal.</p>" +
     take("Until leverage is cleared, any new drop can accelerate as longs get liquidated."),
     "CryptoQuant, Coinalyze, TradingView (Binance, Bybit).")

page(8, "07 US buyers and market share", "US selling slowed. Buying has not arrived.",
     chart("w50/c_premium.svg") +
     tbl(["Share of total crypto market cap", "6 Dec", "13 Dec"], [["Ethereum", "10.41%", "10.45%"], ["Bitcoin", "55.31%", "56.03%"], ["Stablecoins", "17.02%", "16.81%"]]) +
     "<p>The Coinbase premium was negative every day (7-day mean −0.10), but less so at the end. A little money left stablecoins for the market, mostly into Bitcoin.</p>" +
     take("Until the Coinbase premium is positive for several days in a row, there is no sign of US buyers returning."),
     "TradingView (CRYPTOCAP, Coinbase premium), CoinMarketCap.")

page(9, "08 On-chain", "Valuation is historically cheap, but no reversal signal has confirmed.",
     tbl(["Ethereum", "Value"], [["Realized price (CryptoQuant); price against it", "$2,284; 0.64×"], ["Realized price (Coin Metrics); days below", "$1,885; 35 days"], ["MVRV | NUPL", "0.64 | −0.57"], ["SOPR (below 1 since 20 Nov)", "0.974"],
         ["50-day | 200-day EMA", "$1,811 | $2,125"], ["Price against its 4-year mean: ETH | BTC", "0.58 | 0.72"], ["Staking exit | entry queue", "1.50M | 0.44M ETH"]]) +
     "<p>ETH has been below its EMA cloud for 38 days and most supply is at a loss. Historically that is a bottoming zone, but it does not tell the timing.</p>"
     "<p>The staking exit queue is three times the entry queue (~26-day wait): potential sell pressure ahead.</p>" +
     take("Valuation sits in historically cheap territory, but no reversal signal has confirmed yet."),
     "CryptoQuant, Coin Metrics, TradingView, Ethereum validator queue.")

page(10, "09 Outside claims, checked", "Other analysts agree on leverage. The whale-buying story does not hold.",
     tbl(["Claim", "Our verdict"], [["Glassnode: BTC leverage not flushed; 41K–51.7K range", "Agree"], ["BTC supply in loss: highest since 2015", "Conditional"], ["Thin Binance order book", "Agree"], ["Stablecoins into Coinbase = US buying", "Conditional"],
         ["Binance NVT low; 6 months later usually higher", "Conditional"], ["Elliott: final wave to 36–37K", "Neutral"], ["'New whales bought 300K BTC'", "Doubtful"]]) +
     "<p>Outside analyses agreed with our data on 'leverage not flushed' and 'no confirmed bottom'. The whale-buying claim fails on entity-adjusted data: much of it is exchange wallet reshuffling.</p>" +
     take("Before trusting a buying story, check whether the coins changed owners or only wallets."),
     "Glassnode, CryptoQuant (public analyses); verification by DefiUp.")

page(11, "10 Week ahead", "Three central banks and a big Friday expiry.",
     tbl(["Date (UTC)", "Event"], [["Mon 14 Dec", "CFTC comment deadline on retail trading"], ["Tue 15 Dec, 13:30", "US PPI"], ["Wed 16 Dec, 13:30", "US retail sales"], ["Thu 17 Dec, 12:00", "Bank of England decision"], ["Thu 17 Dec", "ECB decision"],
         ["Fri 18 Dec, 08:00", "Deribit options expiry"], ["Fri 18 Dec", "Bank of Japan decision; US triple witching"]], left=2) +
     tbl(["Dense ETH levels", "Price"], [["Above", "1,520–1,560 | 1,600–1,660"], ["Below", "1,440–1,460 | 1,400–1,420"]]) +
     two("Constructive if", ["Leverage clears out: open interest down at least 10% with negative funding.", "The Coinbase premium stays positive for several days in a row."],
         "Cautious if", ["A new drop starts while leverage is still high.", "ETF inflows fade again, as they did for Bitcoin at the end of the week."]) +
     closing("Bottom line: a green week for Ethereum, slightly ahead of Bitcoin. Fear faded, but leverage stayed and US buyers have not returned."),
     "Economic calendar, Deribit, Coinglass heatmap (10 Dec).")
