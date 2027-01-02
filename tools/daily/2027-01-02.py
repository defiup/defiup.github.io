META = dict(title="Iran War Resumes: Crypto Fell First",
 dek="The US and Israel struck Iran while every large market was closed. Crypto carried the first shock alone. ETH and Bitcoin are each about 5% lower.",
 keys=["Almost half of the fall came before the first strike was reported. ETH went from 1,601 to 1,563 in twenty minutes on a report of the decision.",
  "$417M of bets were closed by force in 24 hours, $367M of them longs. The borrowed money did not leave.",
  "ETH closed at 1,548, under our line of 1,566, and touched 1,512. The line of tonight is 1,520.",
  "Oil and US stock futures give the first real price on Sunday at 23:00 UTC."])
page(1, "01 The day in numbers", "ETH and Bitcoin are each about 5% lower in a day.",
     prices() + tbl(["2 January, 09:22 UTC", "Price", "24 hours", "7 days"], [["ETH", "$1,526", "−4.9%", "−2.6%"], ["BTC", "$46,968", "−4.9%", "−4.3%"], ["ETH/BTC", "0.03248", "+0.1%", "–"]]) +
     "<p>Most of the fall came in one night. The low of ETH was 1,512 at 05:25 UTC, 5.7% under the price at 21:00. The low of Bitcoin was 46,346 at 00:26 UTC.</p>" +
     take("Both coins fell by the same amount. In a shock from outside, nobody picks a coin."), "Coinbase (prices).")
page(2, "02 What moved the market", "The war with Iran resumed on a closed market.",
     news([["1 Jan, 21:05", "Reports say that Trump has decided to strike", "ETH from 1,601 to 1,563 in twenty minutes"], ["1 Jan, 22:43", "The first strikes are reported", "Almost half of the whole fall is already over"], ["1 Jan, 23:19", "Trump confirms the strikes", "The fall goes on until 05:25"], ["2 Jan, 05:25", "ETH reaches its low", "1,512, which is 5.7% under the price at 21:00"]]) +
     "<p>Iran fired back at Israel and at Gulf states that host US forces. From 13:30 UTC today it bans oil tankers from Gulf terminals. A terminal that lets one dock becomes a target. At 14:00 UTC Trump and his generals face the press.</p>"
     "<p>A new US Congress, led by Democrats, begins on 3 January. A large crypto law looks unlikely soon.</p>" +
     take("One story today. Oil and US stock futures have not voted yet; they open on Sunday at 23:00 UTC."), "Axios, Reuters, CNBC, CoinDesk; Coinbase for the prices.")
page(3, "03 ETF flows", "The funds have not seen the war yet.",
     '<div class="cp">' + chart("daily/2027-01-02/c_etf_eth.svg") + chart("daily/2027-01-02/c_etf_btc.svg") + "</div>" +
     tbl(["Period", "BTC ETFs, $M", "ETH ETFs, $M"], [["Thursday 31 December", "−32", "−19"], ["Week of 28 to 31 December", "+156", "−27"], ["Thirty trading days", "−5,168", "−904"]]) +
     "<p>US funds were closed on 1 January. One better week for Bitcoin funds is not a return: over thirty trading days both groups lost money.</p>" +
     take("The first vote of the funds on the war comes with Monday's trading."), "Farside Investors; the thirty-day sum for Bitcoin is from axeladlerjr.com.")
page(4, "04 Who sold?", "Longs were closed by force, but the borrowed money stayed.",
     tbl(["In 24 hours", "Value"], [["Bets closed by force", "$417M"], ["Longs among them", "$367M"], ["Net spot selling of Bitcoin", "$245M"], ["ETH futures in coins, 1 January", "+1.3%"]]) +
     "<p>On New Year's Eve the picture was the opposite: $273M of net spot buying of Bitcoin. This time real coins were sold, not only futures.</p>"
     "<p>ETH futures grew in coins while the price fell. So the market is not clean yet, and a second shake can find more bets to close.</p>" +
     take("A rebound is easier after the borrowed money leaves. That has not happened."), "CryptoKeyhole (forced closes), Cryptometer (spot flows), CryptoQuant (futures).")
page(5, "05 Options", "The cover for January was bought before the strikes.",
     tbl(["ETH options on Deribit", "Value"], [["New puts for January on 31 December", "+23,509"], ["New puts for January in the fall", "+552"], ["Volatility index DVOL of ETH", "66"], ["The same index on the day of the Cuba strike", "69"], ["Range priced until Friday, about 2 chances in 3", "1,403 to 1,648"], ["Gamma line", "1,561"]]) +
     "<p>A put pays when the price falls, so it works like insurance. Traders bought it one day before the news and added almost nothing in the fall. The fear sits in Bitcoin: its one-week volatility rose 8.6 points, and Ether's 5.8.</p>"
     "<p>The price is under the gamma line. There, the hedging of dealers can make moves faster in both directions. This rests on the usual assumption about dealers.</p>" +
     take("Options show less fear than on the day of the Cuba strike."), "Deribit, Laevitas.")
page(6, "06 On-chain and DeFi", "Bitcoin lost the average cost of its holders again.",
     tbl(["Bitcoin line", "Price"], [["Average cost of all holders", "$49,269"], ["Price now, 4.7% under it", "$46,968"], ["Average cost of long-term holders", "$46,252"]]) +
     "<p>The return above the line lasted two closes. The low of the night stopped just above the cost of long-term holders. Nobody rushed coins to exchanges: 29K ETH left them on 1 January. The Fear &amp; Greed index stands at 12.</p>" +
     tbl(["Ether staking and lending", "Value"], [["ETH waiting to leave staking", "1.15M"], ["ETH waiting to enter", "7.1K"], ["Aave borrow rate, USDC", "5.98%"], ["The same rate a day earlier", "4.54%"], ["Aave borrow rate, WETH", "1.87%"], ["Lido staking yield", "2.70%"]]) +
     take("ETH did not rush to exchanges. The next line for Bitcoin is $46,252."), "BGeometrics, LookIntoBitcoin, CryptoQuant, validatorqueue.com, DefiLlama.")
page(7, "07 Global macro", "These are the last prices before the strikes.",
     tbl(["10-year yield, 31 December", "Close"], [["United States", "5.20%"], ["Germany", "3.29%"], ["Japan", "2.79%"], ["China", "1.56%"]]) +
     tbl(["Dollar, oil and bonds", "Value"], [["Dollar index", "107.4"], ["USD/JPY", "162.6"], ["US bonds (AGG), time below their peak", "77 months"], ["Brent oil", "$90.3"], ["Brent in weekend trading", "about $95"], ["Priced chance of a January hike", "90%"]]) +
     "<p>More expensive oil means more inflation, and the bond market already broke on that fear on Thursday. That is the real danger of this war for crypto.</p>"
     "<p>What did earlier steps of the war do? After four of them in 2026, ETH was 1.2% to 7.0% higher three days later. Four cases are a clue, not a rule.</p>" +
     take("Watch oil and the US 10-year yield on Sunday night, not the headlines."), "Yahoo Finance, Eastmoney, CNBC, Reuters, CoinDesk, CME FedWatch; own count.")
page(8, "08 Levels and what comes next", "Tonight's close against 1,520 decides.",
     tbl(["ETH level", "Meaning"], [["1,584 to 1,600", "The area that opens after a daily close above 1,566"], ["1,566", "The busiest price of 30 days, now resistance"], ["1,520", "The line of tonight. It was pierced, but no day has closed under it; a close below it ends the idea"], ["1,508 to 1,513", "The last near block of longs"], ["1,470 to 1,482", "The next support after a close below 1,520"], ["1,303", "Below it the pattern of higher highs and higher lows since 5 December is broken"]], left=2) +
     "<p>Yesterday we said that a close below 1,566 clears the way to 1,520. ETH closed at 1,548 and touched 1,512. The rise had three waves, A, B and C. Under 1,541, the top of A, the count of five waves is over. These tools do not predict.</p>"
     "<p>After Sunday night the next date is Friday 8 January, when the US jobs report comes at 13:30 UTC.</p>" +
     closing("Bottom line: this is an outside shock on a thin holiday market, not yet a new trend. Our range for Sunday's close is 1,460 to 1,580, and one more shake lower before a rebound would not surprise us. Long term constructive."), "Coinbase daily candles; DefiUp analysis.")
