# Research note, 15 December 2026. Text and numbers of the first version (slides), set in the common template on 27 December 2026.
META = dict(key="skew1215", iso="2026-12-15", series="Research note", week="ETH options", tag="Research · ETH options", slug="2026-12-15-eth-crash-insurance",
 title="ETH crash insurance is priced near its historical extreme",
 sub="What Deribit's ETH options said after a $660M liquidation day: skew, put premium by tenor, risk-neutral odds and dealer gamma, and what would change the picture.",
 short="Skew at the 4th percentile, put premium at the 99th, and leverage that did not flush.",
 date="15 December 2026", read="6 min read", pdf="DefiUp_ETH_Options_Skew_2026-12-15.pdf", art="umbrella", note="First published as slides; set in the common layout on 27 December 2026. The numbers are the ones first published.",
 keys=["ETH fell 5.6% to about $1,385 as more than $660M of leverage was liquidated across crypto in 24 hours.",
  "Short-dated downside protection was priced near its historical extreme, while far upside calls were near the cheapest in their history (1st percentile).",
  "ETH perp open interest in coin terms was up 6.5% since 2 December: the price flushed, but the leverage did not.",
  "Rich put premium on top of unflushed leverage is a fragile mix, not a bottom signal."])

page(1, "01 The setup", "A forced-selling day, not a capitulation.",
     tbl(["15 December 2026", "Value", "Change"], [["ETH price", "$1,385", "−5.6% in 24h"], ["BTC price", "$45,023", "−4.4% in 24h"], ["ETH DVOL (Deribit 30-day implied vol)", "73.5", "–"], ["Liquidations, all crypto, 24h", "> $660M", "ETH longs $118M"],
         ["US PPI core, November, on the month", "+0.4%", "+0.2% expected"], ["ETH perp open interest since 2 Dec, in coins", "–", "+6.5%"]]) +
     "<p>Price fell hard, but positioning did not reset: open interest measured in ETH kept rising through the drop. That matters for how the options market is pricing the next move.</p>" +
     take("The price flushed. The leverage did not."),
     "CoinGecko 15:26 UTC, Deribit, CoinGlass, CryptoTimes, BLS, exchange APIs.")

page(2, "02 Volatility skew", "Puts are bid, upside calls are ignored.",
     tbl(["ETH options", "Vol points", "Percentile of its history"], [["25-delta risk reversal, 30-day (call IV minus put IV)", "−13.7", "4th"], ["25-delta risk reversal, 7-day", "−17.0", "4th"], ["10-delta put wing, 30-day (over at-the-money)", "+28.0", "96th"], ["10-delta call wing, 30-day (against at-the-money)", "−3.5", "1st"]]) +
     "<p>A 4th-percentile risk reversal means puts trade at a larger implied-vol premium to calls than on 96% of past days.</p>" +
     take("Deep downside protection is near the top of its range, while far upside calls are at the bottom."),
     "Deribit order book 05:47 UTC; percentiles against DefiUp's reconstruction of Deribit trades since 2019.")

page(3, "03 Premium by tenor", "Fear sits in the front of the curve.",
     chart("skew1215/c_tenor.svg") +
     "<p>The bars show where the premium of a 25-delta option stood in its own history, by time to expiry. Selling a 25-delta put paid a premium at the 99th percentile at both 14 and 60 days.</p>" +
     take("The front end of the curve is where fear is concentrated; by 6 months puts are back near normal."),
     "Deribit order book 05:47 UTC (ask plus fees); history since 2019, mostly model-priced.")

page(4, "04 What the chain implies", "The options chain puts 32% on ETH below $1,242 by the end of January.",
     chart("skew1215/c_odds.svg") +
     "<p>These are risk-neutral odds: the price of insurance, not a forecast. They embed the same put premium shown in the sections above, so they overstate the real-world probability when fear is this elevated.</p>" +
     take("Read these odds as what the market charges for protection, not as what it expects."),
     "Deribit option chain 15:13 UTC; DefiUp calculation; ETH spot about $1,375 at the snapshot.")

page(5, "05 Dealer gamma", "Dealers look short gamma, so moves may get amplified.",
     tbl(["Estimate", "ETH", "BTC"], [["Total option gamma, per 1% move", "−$4.1M", "−$61.9M"], ["Sign flip (gamma turns neutral)", "≈ $1,476 (+7.3%)", "≈ $51,615 (+15.5%)"], ["Most negative zone", "$1,400–$1,450", "–"]]) +
     "<p>The assumption: clients buy puts and sell calls, so dealers are short puts and long calls. Under it, hedging flows push in the same direction as price below about $1,476, which can speed up both sell-offs and short squeezes.</p>" +
     take("Dealer books are not observable; treat this as a map, not a fact."),
     "Deribit option chain 15:13 UTC (coin-settled options only); DefiUp calculation.")

page(6, "06 How I read it", "Fear is in the price. That is a fragile mix, not a bottom signal.",
     "<p><b>Fear is in the price.</b> Short-dated downside protection is near its historical extreme while leverage has not been flushed.</p>"
     "<p><b>Selling insurance pays, but the tail is real.</b> Premium is rich, yet negative dealer gamma and rising open interest mean a gap lower can arrive faster than the premium compensates.</p>"
     "<p><b>Upside is cheap.</b> Far calls sit at the 1st percentile of wing pricing. If leverage clears and the market reclaims about $1,476, the skew can snap back quickly.</p>" +
     closing("What would change my view: open interest falling in coin terms, the risk reversal back above its 25th percentile, and ETF inflows for several days in a row."),
     "DefiUp analysis of the data in the sections above.")
