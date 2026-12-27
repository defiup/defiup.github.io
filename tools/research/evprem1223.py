# Options Risk, Explained No. 2, 23 December 2026. Text and numbers of the first version, set in the common template on 27 December 2026.
META = dict(key="evprem1223", iso="2026-12-23", series="Options Risk, Explained", week="No. 2 · The event premium", tag="Options Risk, Explained · No. 2", slug="2026-12-23-event-premium",
 title="What does one day of risk cost?",
 sub="How to read the event premium in ETH options, which US releases really move ETH, and why a correct guess about the move can still lose money.",
 short="How to read the event premium in ETH options, which US releases really move ETH, and why a correct guess about the move can still lose money.",
 date="23 December 2026", read="6 min read", pdf="DefiUp_Options_Risk_Explained_02_Event_Premium.pdf", art="hourglass", note="Set in the common layout on 27 December 2026. The numbers are the ones first published.",
 keys=["The event premium is the gap between one day and its neighbours: 67.2 for the PCE day, 61.7 for the next day and 49.6 for Christmas Day.",
  "The PCE report itself was priced at about ±1.4%, or ±$21 on ETH.",
  "Events are not equal: CPI is the first-hour event, the Fed the 24-hour event, PCE usually neither.",
  "A straddle bought that morning lost about 3% although ETH moved 2%: time and lower implied volatility took more than the move gave."])

page(1, "01 Reading the event premium", "A near expiry hides one day's price. Take it out.",
     chart("evprem1223/c_days.svg") +
     "<p>Options that expire soon after a known event carry extra implied volatility (IV), because one jump can decide their value. On 23 December at 08:34 UTC, five hours before the US PCE inflation report, Deribit's at-the-money ETH options were quoted at 67.2 for 24 December, 64.5 for 25 December and 59.9 for 26 December.</p>"
     "<p>Each number is an average over the option's whole life. Subtract one from the next (in variance, not in volatility) and you get the price of each single day, shown in the chart.</p>"
     "<p>The PCE day cost more than the day after it, and much more than Christmas Day. If 24 December is treated as an ordinary day, the report itself was priced at about ±1.4%, or ±$21 on ETH at $1,521.5. The full move priced to Thursday 08:00 UTC was ±$53 (one standard deviation).</p>" +
     take("The event premium is the gap between one day and its neighbours, not the headline IV."),
     "Deribit ETH options metrics page (at-the-money IV by expiry), read 23 Dec 2026, 08:34 UTC; the day-by-day split is a DefiUp calculation.")

page(2, "02 Which events really move ETH", "CPI is the first-hour event. The Fed is the 24-hour event. PCE is usually neither.",
     chart("evprem1223/c_events.svg") +
     "<p>The bars show the median size of ETH's move, up or down, in percent, against ordinary days with the same weekday and hour. January 2024 to mid-December 2026: 24 Fed decisions and 35 releases each of CPI, jobs (NFP), PPI and PCE.</p>"
     "<p>CPI moved ETH 1.5% in the first hour, almost four times an ordinary hour, but over 24 hours it was close to a normal day. Fed decisions moved it 3.8% in 24 hours against 2.6% normally. PCE days were quieter than ordinary days in both windows. Much of PCE can be estimated from CPI and PPI, which come out earlier.</p>"
     "<p>Medians hide the tail. One PCE day in ten moved ETH about 4.5% or more, and one Fed day in ten about 7.3% or more.</p>" +
     take("\"Big event\" is not one category. Ask which event, and over which window."),
     "ETH price at release time, three events rechecked against Coinbase minute data; release calendars: ALFRED/FRED, Federal Reserve. 13 of the 35 PCE releases came together with GDP. DefiUp calculation.")

page(3, "03 What happens to implied volatility", "After the news, volatility usually slips. Not always.",
     tbl(["DVOL, 24 hours after the event", "Median change, points", "Share of events with a fall"], [["Fed decision", "−1.4", "62%"], ["PCE", "−0.8", "63%"], ["Jobs (NFP)", "−0.5", "60%"], ["CPI", "−0.2", "60%"], ["PPI", "−0.2", "51%"], ["Ordinary day", "−0.2", "about 55%"]]) +
     "<p>The popular rule says \"IV gets crushed after the event\". In DVOL, a 30-day index, the effect is clearest for the Fed and, more weakly, PCE. A 30-day option barely notices one day.</p>"
     "<p>The crush lives in the shortest expiries. On 23 December the 25 December IV fell from 64.5 in the morning to 61.4 at 14:45 UTC, about 75 minutes after the PCE report. Over the same hours DVOL went up, from 71.8 to 72.9, as ETH fell. So one report did two things at once: it removed the event premium from the front expiry, and the falling price lifted the 30-day index.</p>" +
     take("If you trade the event premium, look at the expiry that contains the event. DVOL is the wrong thermometer."),
     "Deribit DVOL around each release, January 2024 to mid-December 2026 (same events as section 02); Deribit ETH options metrics page, 23 Dec 2026, 08:34 and 14:45 UTC. DefiUp calculation.")

page(4, "04 Right about the move, still losing", "ETH moved 2%. The straddle buyer still lost.",
     tbl(["1,520 straddle, model value per 1 ETH", "Dollars"], [["Paid at 08:34 UTC (IV 64.5)", "$57.6"], ["Gain from the price move", "+$4.0"], ["Loss from six hours of time", "−$3.5"], ["Loss from lower IV (61.4)", "−$2.3"], ["Value at 14:45 UTC", "$55.8"], ["Result", "−3%"], ["Result if ETH had not moved", "−11%"]]) +
     "<p>A straddle is one call and one put at the same strike: it profits from a move in either direction. Take the 1,520 strike for 25 December, bought in the morning before PCE and valued again at 14:45 UTC, with ETH down from $1,521.5 to $1,491.</p>" +
     two("If you buy the event", ["The move must beat time and falling IV together, not only happen.", "At expiry this straddle needs ETH below $1,462 or above $1,578.", "The most you can lose is the premium."],
         "If you sell the event", ["You win on most quiet days and pay on the rare one.", "A day like 5 December (−14.8%) would cost about $224 at expiry against $58 collected.", "Size for that day, not for the median."]) +
     take("Being right about the move is not enough. The move has to be bigger than what you paid for it."),
     "Deribit index and at-the-money IV, 23 Dec 2026, 08:34 and 14:45 UTC. Black-76 model values before fees and bid-ask spread, not traded prices; each value uses the at-the-money IV of that moment. DefiUp calculation.")

page(5, "05 A five-point checklist", "Before you trade an event.",
     "<ol><li><b>Isolate the day.</b> Compare the expiry that contains the event with the next one, and take the variance difference.</li>"
     "<li><b>Turn it into dollars.</b> IV ÷ 19.1 gives the daily move in percent. An IV of 67 means about ±3.5% a day.</li>"
     "<li><b>Compare with the right history.</b> Use the same event and the same window: CPI for the first hour, the Fed for 24 hours.</li>"
     "<li><b>Price the exit.</b> Work out what the position is worth if IV returns to its neighbours and the price does not move.</li>"
     "<li><b>Respect the tail.</b> A quiet median says nothing about the worst day. Decide the loss you accept before the release.</li></ol>"
     "<p>Limits of this note: 24 to 35 events per type is a small sample, and most of them come from calmer markets than December 2026. The example is one day and one strike. It shows how the pieces work. It is not a trading rule.</p>" +
     closing("Question for options traders: do you close event trades right after the release, or hold them to expiry?"),
     "Next dates: Deribit quarterly expiry, 25 December 2026, 08:00 UTC; Federal Reserve decision, 27 January 2027.")
