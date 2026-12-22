# Opening A: who must trade in an auction, who may not, and who cannot see

An auction is a sealed bid. Three groups lose in it: those who **must** (index, NAV, pay-date cash, stops), those who
**sent early and cannot withdraw**, and those who **cannot see the other auctions clear**. Most tested rules only use the first.

## Three facts that puzzle me

1. **The best auction number we have was never hedged.** F11 limit-on-close: 18.4 bp, t only 1.9, cost 2.5; mean of days
   5.5. I read the engine: a `loc` fill is hedged "from the next open", so for close-to-open trades the hedge is *zero*. The
   "hedged" column of F11, PF4, PF25 and CF38 is a raw night. Fills cluster on days when the whole market moved after 15:40, so
   the t measures SPY's night, not the dent. CF38's verdict ("forced volume does not fade more") rests on the same figures.
2. **The error is the night's, not the auction's.** Limit-on-open 2 units from beta-fair value: 11.7, all 2000 names 17.0
   (t 5.7), 3 units 22.7, still growing at the close. The same order away from the stock's *own last pre-market price*:
   0.8. The auction agrees with the pre-market; both are wrong. Somebody sets a price at night without news.
3. **Size flips the sign.** Late move with a closing auction under 0.7 of normal continues (3.3 to the close, 10/10 years);
   over 4 times normal reverses (8.1, 10/10). Heavy opening auction without news reverses (12.8), with news goes on (6.4).

## Mechanisms and ideas

**A1. The slow exchange.** Nasdaq opens 100% of its names within a second. NYSE names open when the market maker is
ready. I counted: 30 seconds after the bell there were 257-292 unopened NYSE members a day in 2012-2015, 167 in 2016, 112
in 2017, 134 in 2018; after a full minute still 75-219. NYSE takes opening orders *until the name opens*. So at 09:30:30 we
know the auction prints of the whole Nasdaq peer group, of the NYSE names already open and of the sector ETF, and can still send
an order into an auction at 1 bp. Rule: fair opening from linked names' auction prints; MOO/LOO in the unopened name; out 10:00
or close. LK3 says half the peer edge is gone in five minutes, at a cost of 11.6: this buys those minutes at auction
cost. Loser: orders entered before 09:28. New because everyone treats "the open" as one moment. Kill: DMMs already include it.

**A2. Hedge the dent at 16:01.** The same LOC orders, night hedged in SPY or the sector fund at its own close (Arca
takes closing orders to 15:59; SPY trades at a tick until 20:00). Loser: blind MOC. Kill: hedged mean under 5.

**A3. Read the habit at the print.** Night-minus-day habit (F16: 2-4 bp) is an average of returns with 100 bp of noise. The
clientele shows in the *print*: opening price against the last pre-market price and the 09:45 price. The mean of 40 such dents
has a fraction of the noise. Predictable overshoot: sell it by LOO, out at the close; or sell our night longs into it.
Kill: it only measures the spread.

**A4. The false close.** Millions read daily bars. When the auction alone pushes the close over a visible line (red to
green, 20-day or 52-week high) that the 15:59 price had not crossed, tomorrow's opening orders respond to a signal that never
happened. Buy at that open? No: sell it. Control: same dent, no line crossed; same line, crossed at 15:30. Kill: control equal.

**A5. One variable, two signs.** Auction surprise x news. On event days a closing auction far above its expected size means that
institutions came and are not done: follow for 1-3 sessions. Without news it is a transfer: fade. FL95 excluded
results; nobody tested the news half of the closing auction. Kill: news half also fades.

**A6. The clean-up print.** Orders of several days end in a giant auction (a block found the other side). Four one-sided
sessions, then 5 times normal: pressure is over. FL95 (15-25 bp over 3-5 sessions, cost 4.5) should come entirely from cases where
prior signed flow has the sign of the move. Kill: equal without prior flow.

**A7. The weekend's pile.** Retail opening orders collect while the market is closed: 17.5 hours on a weekday, 65.5 over a
weekend. Attention shorts (EV21 20.1, FL26 10.4) should scale with closed hours. Kill: Monday not larger.

**A8. Do not sell into a bargain.** Every night trade leaves by MOO, also when the print lies 2 units on the wrong side of fair,
exactly where F5 *buys* for 13 bp to the close. Leave by LOO at fair less a unit; unfilled, stay to the close. Kill:
unfilled ones keep falling (peers' news).

**A9 (data to get). Autocall days.** Notes on single stocks are redeemed if the *closing* price on a fixed date is above a level
printed in a public 424B2. A redeemed note's hedge is sold at that close. Date, level and size are known for a year.
Kill: hedge under 2% of the closing auction.

What I would test first: A2, because it re-prices four families at once, then A1.