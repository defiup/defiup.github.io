# On-chain check, 17 December 2026. Text and numbers of the first version (slides), set in the common template on 27 December 2026.
META = dict(key="supply1217", iso="2026-12-17", series="On-chain check", week="Ethereum", tag="On-chain check · Ethereum", slug="2026-12-17-eth-supply-check",
 title="Is ETH supply lining up to sell? Five on-chain checks",
 sub="One claim from CryptoQuant, checked against a second data provider, plus three more supply checks.",
 short="One popular CryptoQuant claim, checked against a second data provider, plus three more supply checks.",
 date="17 December 2026", read="5 min read", pdf="DefiUp_ETH_Supply_Check_2026-12-17.pdf", art="exchange", note="First published as slides; set in the common layout on 27 December 2026. The numbers are the ones first published.",
 keys=["The claim holds: about 1.1M to 1.2M ETH moved onto exchanges in 30 days, confirmed by two independent providers.",
  "Exchange balances bottomed at 14.84M ETH on 16 November and are back at 15.93M, after a year-long drain from 17.9M.",
  "Day by day the providers disagree. Trade the trend, never one day of exchange flows.",
  "1.52M ETH waits to leave staking against 0.28M to enter: 5.5 to 1."])

page(1, "01 The claim, two sources", "About 1.1 to 1.2 million ETH moved onto exchanges in 30 days.",
     chart("supply1217/c_reserve.svg") +
     tbl(["16 November to 16 December", "CryptoQuant", "Coin Metrics"], [["ETH on exchanges, start", "14.57M", "14.84M"], ["ETH on exchanges, end", "15.59M", "15.93M"], ["30-day net inflow", "+1.19M", "+1.09M"]]) +
     "<p>After a year-long drain from 17.9M, exchange balances turned up at the 16 November low, while price kept falling.</p>" +
     take("Verdict: confirmed by two independent providers."),
     "Coin Metrics (chart, weekly), CryptoQuant; CryptoQuant values read from its charts.")

page(2, "02 Day by day", "Same trend, different days.",
     chart("supply1217/c_flow.svg") +
     tbl(["Net flow on one day", "CryptoQuant", "Coin Metrics"], [["5 December", "−368K", "+50K"], ["16 December (the low of the week)", "+111K", "+26K"]]) +
     "<p>Single days can differ a lot: providers label exchange wallets differently, and one relabelled wallet can swing a day by hundreds of thousands of ETH.</p>" +
     take("Trade the trend, never one day of exchange flows."),
     "Coin Metrics (chart, daily net flow), CryptoQuant.")

page(3, "03 Staking queue", "5.5 times more ETH is waiting to leave staking than to enter.",
     tbl(["17 December 2026", "To exit", "To enter"], [["Queue", "1,518,878 ETH", "276,947 ETH"], ["Wait", "27.5 days", "5.1 days"]]) +
     tbl(["Staking", "Value"], [["Staked ETH (share of supply)", "44.6M (36.4%)"], ["Staking APR", "2.44%"]]) +
     "<p>Exiting ETH is not automatically sold, but it becomes liquid over the next 4 weeks.</p>" +
     take("With staking paying 2.4% and dollar yields higher, the incentive to stay staked is weak."),
     "validatorqueue.com (data: pectrified.com), 17 Dec.")

page(4, "04 Stablecoins", "Buying power is leaving exchanges faster than the chain.",
     tbl(["Stablecoins", "On exchanges", "All on Ethereum"], [["90 days ago", "$63.0B", "$144.0B"], ["Now", "$50.4B", "$129.6B"], ["Last 30 days", "+2.5%", "−1.2%"]]) +
     "<p>The exchanges' share of the chain total fell from 43.8% to 38.9%. The cash that could absorb new ETH supply on exchanges fell twice as fast as total stablecoins.</p>" +
     take("The last month shows a small turn, not yet a trend."),
     "CryptoQuant (exchange balance, chart reading), DefiLlama (Ethereum total).")

page(5, "05 New issuance", "ETH supply keeps growing slowly.",
     tbl(["ETH supply", "Value"], [["Total, 16 Dec", "122.31M"], ["Change in 1 year", "+1.01M (+0.83%)"], ["Change in 30 days", "+84K"], ["Share on exchanges, now | 1 year ago", "13.0% | 14.5%"]]) +
     "<p>Issuance is small next to exchange flows: 84K against about 1.1M in a month.</p>" +
     take("Issuance is not the driver. Flows and the staking queue are."),
     "Coin Metrics.")

page(6, "06 Bottom line", "The supply side is heavy.",
     tbl(["Check", "Result"], [["Exchange balances", "Rising"], ["Staking exit queue", "5.5 : 1"], ["Stablecoin buying power on exchanges", "Falling"], ["New issuance", "+0.8% a year"]]) +
     closing("What would change our view: exchange balances back below 15M ETH, the exit queue under 2 to 1, and exchange stablecoins growing faster than the chain."),
     "CryptoQuant, Coin Metrics, DefiLlama, validatorqueue.com; DefiUp analysis.")
