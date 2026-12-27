# Options Risk, Explained No. 1, 19 December 2026. Text and numbers of the first version, set in the common template on 27 December 2026.
META = dict(key="ivhv1219", iso="2026-12-19", series="Options Risk, Explained", week="No. 1 · Implied vs realized", tag="Options Risk, Explained · No. 1", slug="2026-12-19-eth-options-iv-vs-hv",
 title="Are ETH options cheap? One day says yes",
 sub="Implied against realized volatility, and why a single crash day can make options look cheap for a month.",
 short="Implied against realized volatility, and why a single crash day can make options look cheap for a month.",
 date="19 December 2026", read="5 min read", pdf="DefiUp_Options_Risk_Explained_01_IV_vs_HV.pdf", art="gauge", note="Set in the common layout on 27 December 2026. The numbers are the ones first published.",
 keys=["On 19 December DVOL was 70.6 and 30-day realized volatility 86.4: options priced about 18% less movement than ETH had just delivered.",
  "Take out one session, 5 December, and realized volatility drops to 70.4, almost exactly where DVOL sits.",
  "That day leaves the 30-day window on 4 January. Unless new large moves arrive, the 'cheap options' signal fades on its own.",
  "Before calling options cheap, recompute realized volatility without the largest day."])

page(1, "01 Two volatilities, one ratio", "Implied volatility is a price. Realized volatility is a record.",
     tbl(["19 Dec 2026, 00:00 UTC", "Value"], [["ETH price (Coinbase)", "$1,518.75"], ["Implied, DVOL", "70.6"], ["Realized, HV30", "86.4"], ["Ratio, DVOL ÷ HV30", "0.82"]]) +
     "<p><b>Implied volatility (DVOL)</b> is Deribit's 30-day ETH volatility index, read from option prices. It is what the market charges today for the next 30 days of movement, in annualised percent.</p>"
     "<p><b>Realized volatility (HV30)</b> is how much ETH actually moved over the last 30 days: the standard deviation of 30 daily close-to-close log returns, times √365.</p>"
     "<p>Divide the first by the second and you get a simple gauge. Most of the time it sits above 1: option sellers carry the tail risk, so they get paid more than recent movement. Below 1, options are priced for less movement than ETH has just delivered.</p>" +
     take("On the headline numbers, ETH options look about 18% cheap against the movement of the last month. Section 03 shows why that reading is fragile."),
     "Deribit DVOL and Coinbase ETH-USD hourly data (TradingView feed), 00:00 UTC readings; HV30 is a DefiUp calculation.")

page(2, "02 Eight weeks of ETH", "In October options were rich. Since mid-November they have mostly been cheap.",
     chart("ivhv1219/c_ivhv.svg") +
     "<p>In late October ETH was calm (HV30 near 35) while DVOL sat above 50, so the ratio ran near 1.5. Sellers were well paid. From mid-November realized volatility caught up and the ratio fell below 1 on most days.</p>"
     "<p>On 3 December it read 0.87. Over the next two days ETH fell 14.8% in a single session and DVOL jumped to 105.</p>" +
     take("Cheap options paid off that time, but one example is not a rule."),
     "Deribit DVOL and Coinbase ETH-USD (TradingView feed), daily 00:00 UTC readings, 23 Oct to 19 Dec 2026; HV30 is a DefiUp calculation.")

page(3, "03 The one-day trap", "One session sets the realized number. Take it out and options are fairly priced.",
     chart("ivhv1219/c_rets.svg") +
     tbl(["Realized volatility over the same 30 days", "HV30", "DVOL 70.6 against it"], [["All 30 days", "86.4", "0.82"], ["Without 5 Dec (−14.8%)", "70.4", "1.00"], ["Without the two largest days", "64.7", "1.09"]]) +
     "<p>Close-to-close volatility squares each return, so one crash day dominates the whole month. It also leaves on a fixed date: the −8.2% day of 21 November drops out of the 30-day window on 21 December, and 5 December drops out on 4 January. Unless new large moves arrive, HV30 falls by itself and the \"cheap\" signal disappears without any change in option prices.</p>" +
     take("A low ratio driven by one outlier day says more about the past than about the next 30 days."),
     "Coinbase ETH-USD daily closes at 00:00 UTC (TradingView feed), 19 Nov to 19 Dec 2026; DefiUp calculation.")

page(4, "04 How each side should read it", "Same ratio, two different questions.",
     tbl(["DVOL against realized volatility over the following 7 days (51 days)", "Days", "Next 7 days moved more than priced"], [["Ratio below 0.9", "5", "4 of 5"], ["Ratio 0.9 to 1.2", "31", "19 of 31"], ["Ratio 1.2 or higher", "15", "7 of 15"]]) +
     two("If you sell options", ["A ratio below 1 means you are paid less than the movement ETH just delivered.", "Ask whether that movement was one shock or a new regime. One shock fades; a regime does not.", "Your loss comes from the move you did not price, so size for the tail, not for the average day."],
         "If you buy options", ["A low ratio makes movement cheaper to own, not more likely.", "You need realized volatility above the implied you paid, before the option's time value runs out.", "A cheap option can still expire worthless. The premium is the most you can lose; plan for losing it."]) +
     take("Read this table as a description, not a backtest. The five low-ratio days cluster around the 5 December crash, and eight weeks of one asset prove nothing about the next eight."),
     "Deribit DVOL and Coinbase ETH-USD (TradingView feed), start dates 23 Oct to 12 Dec 2026; forward 7-day realized volatility is a DefiUp calculation.")

page(5, "05 A five-point checklist", "Before you call options cheap or expensive.",
     "<ol><li><b>Match the horizon.</b> DVOL is a 30-day measure. Compare it with 30-day realized volatility, not 7-day or 90-day.</li>"
     "<li><b>Look inside the window.</b> Recompute realized volatility without the largest day. If the ratio jumps back to 1, one shock is doing the work.</li>"
     "<li><b>Mark the drop-out dates.</b> Write down when each big day leaves the window. Here: 21 December and 4 January.</li>"
     "<li><b>Check the calendar.</b> Known events move implied volatility before they move price: US PCE and Q3 GDP on 23 December, Deribit's quarterly expiry on 25 December, thin holiday liquidity.</li>"
     "<li><b>Size so that being wrong is survivable.</b> The ratio tells you about price, not direction or timing.</li></ol>" +
     closing("Question for options traders: for this comparison, do you use close-to-close realized volatility, or a range-based estimator such as Parkinson or Garman-Klass, which reacts less to a single closing print?"),
     "US Bureau of Economic Analysis release schedule; Deribit expiry calendar.")
