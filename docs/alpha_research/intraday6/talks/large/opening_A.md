**Three facts that puzzle me** (2012-2017; three looks of our 25 used)

1. *The last half hour's habit pays the same in giants as in small names.* FL7 (20 sessions) earns 2.0 bp in ranks 1-200 (t 12), 2.2 in 201-500, 2.4 in 501-1000. If it were a price for illiquidity it would grow with the spread, which doubles. It doesn't, so it is a schedule: parent orders cut into days and benchmarked to the close. Where FL7 and the stock's own past auctions agree (PF13 "both agree"), ranks 1-200 earn 2.9 / 4.0 / 2.3 / 3.3 by VIX band from low to 28, at a tested cost of 3.6 *including an ETF hedge per trade*. The table says 1.5-2.2 for the spread there: half of that plus 1.2 for the auction is about 2.1. The edge is already above a well-built cost.
2. *Resting orders far from fair value earn MORE in giants* (LL77: 7.1 in ranks 1-200, 3.8 overall). Everywhere else in our results the small names pay more. So a passing dislocation in a giant is less often somebody who knows something.
3. *A heavyweight's news drags unrelated members of its sector fund, and the drag does not come back in the session* (LL14 from 11:00 to the close: 0.8) *but overnight* (6.0 from the auction to the next open, t 1.8). Hedgers trade the fund as long as the session lasts, then stop.

My reading: in this area we don't predict companies. We predict **schedules and hedges**: flows whose owner has already decided, and whose size, end or trigger can be computed.

**Ideas**

**A. Ride the habit across slots, pay the spread once.** FL7 buys one half hour. An institution working a six-week order leaves a drift over a *stretch* of the day. For each stock take the mean hedged path of the last 20 sessions in 13 half hours; find the contiguous stretch (at least 2 slots) with the highest t-value; trade the 5+5 best stretches of the day. New: length is chosen per stock. Kills it: slots before 15:00 have no habit (FL7 at 12:00 gives 0.2), so all stretches collapse into the last slot.

**B. The block that makes robots hungry.** Algorithms that trade a fixed share of volume must react when volume jumps for reasons of others. After a large print at a neutral price (over 3% of a day's volume, price unchanged), participation orders are suddenly behind and have to catch up in minutes. Direction: whoever was already working today (signed flow and drift before the print). Arithmetic: 10% participation in a print of 5% of a day = 0.5% of a day in five minutes, roughly 5 bp of impact at square-root scaling. Kills it: algorithms that exclude blocks.

**C. The wrong index.** The Dow is weighted by share price. Its small members (Travelers, 3M, Goldman) get far more index trading per dollar of value than their twins outside (Chubb, Allstate). When one expensive Dow stock moves on its own news, Dow-against-S&P arbitrage pushes the 29 others; the twin outside isn't pushed. The same with the Nasdaq-100: a move of Apple reaches Starbucks, Amgen, Costco but not McDonald's, Merck, Wal-Mart. Trade the member against its twin, against the push, late in the day. The twin removes everything that is real.

**D. Overwritten giants.** Old, calm, high-dividend giants are where funds sell calls every month: dealers are long gamma and must sell rallies and buy dips, most in the last days before expiry. On the Monday after, that brake is gone. So fade residual moves Wednesday to Friday of expiry week in these names, not in the week after; in lottery giants (volatile, retail) the sign turns round. No option data needed: the calendar is the experiment. FL76 tested pinning to strikes; this is about speed, not levels.

**E. Sort the fills by their cause.** LL77's fills come from two events: the stock ran into our order, or the sector ran and our price was old. One minute later we know which. Keep the cheap kind to the close, leave the other at once. The hold is conditional, the order isn't.

**F. The report is out, the hedge comes off.** Before a heavyweight reports, funds hold it against a short in its sector fund. Afterwards the short is bought back whatever the report says: the *other* members rise from 09:35 on. Trigger: abnormal selling of the fund in the five sessions before. Control: heavyweights without that selling.

**G. A jury for the last half hour.** Habit, own auction history, the index's day move times beta, leveraged sector funds' demand: four forced buyers with separate reasons. Trade 15:30 only where three agree, dollar neutral as one basket, no ETF hedge. Expected 4-5 at 2.1.

**H. Stuck on the tick.** Bank of America at $8 has a tick of 12 bp. Fair value from three other banks moves smoothly; the price can't. Count residuals in *ticks*, not deviations: beyond 1.5 ticks the next change is one-sided.

**I. Selling what can be sold.** When small stocks and credit fall and can't be sold, funds raise cash in liquid winners. Those fall more than their beta after 13:00 without news and recover when the redemption is paid. Trigger: HYG and IWM down more than SPY explains.

My own doubts: A may be FL7 in disguise; B's direction is a guess; F has few events (about 100 a year); I has fewer still.