# Afternoon: midday to the close (AF)

*Round 6, 2026-12-22. Written by A, checked by B. Every number carries its kind: **[m]** measured in the 2012-2017 table, **[c]** counted from volumes or
calendars without looking at a later return, **[g]** guessed.*

**Read first (B's check).** (1) Until 2026-12-22 the engine left limit-on-close fills unhedged until the next open (`Spec.loc_hedge` in `r3.py`). The 2012-2017 table was written after the runs were
backed up for that repair (file times 21:43 and 20:17), so CF38's 9.2 / 3.3 and PF4's 7.3 are *probably* hedged at the close already; not verified. Confirm before judging AF-02 and AF-09. (2) The old array `intraday/auction/ca_vol` repeats closing volumes from 29 March to 10 May 2016 (correlation
from day to day up to 0.98); the current `r3/days` files are clean. Counts in AF-09 and AF-12 that used the old array are slightly too high.

## Two hard facts found in the talk

1. **Five closes in a row.** The index provider of the largest index-fund house moved in September 2017 from a one-day to a five-day change, 20% a day, Wednesday before
   the third Friday to the next Tuesday. Names with a swollen closing auction on days 1 and 2 (87 and 99 names) swell again on days 4-5 in 59-65% against 25% usually [c].
   The volume is certain, the side is not: names crossing the size borders are not the swollen ones [c].
2. **Toronto shows its closing imbalance at 15:40** (until 2021), five minutes before New York's order cut-off of those years. The 51-56 companies listed in both cities
   trade 9.6% / 10.8% (2014 / 2016) of the last hour's volume in the five minutes from 15:40; all others 7.4% / 7.9%; the same names on Toronto holidays 8.3% / 8.1% [c].

**What the talk settled**
- Forced *buying* that is announced doesn't lift on the last afternoon, forced *selling* presses: S&P 500 additions -30.2 from 13:00 (t -3.3), deletions short +42.6 (t 2.8) [m].
  The law is narrower than it looks: pressure lasts where stepping in front is dear (borrow). Employees' sales, easy to borrow, don't press (NE29 -18.2) [m].
- A programme's end can be seen: heavy until an hour ago, under normal since. The next hour then trades 0.99-1.13 of normal, and only 13-21% of these names get busy again [c].
- Regular clients leave before results: after three one-sided days the flow deviation that continues is 0.14 in ordinary last half hours, 0.05 on the last session before results (error 0.02) [c].

**Terms.** *Unit*: `D.vol(..., resid=True)` of the same window. *Residual*: against the sector ETF at `beta_sec`. *Relative volume*: `D.rvol(t0, t1)` over the day's median of ranks
1-700. *No news*: no story or 8-K since the previous close and no results within one session. All decisions are taken at bucket ends and entered one minute later.

---

## AF-01 · The minute he leaves

- **Story:** a large order that takes a share of the volume ends when its *shares* are through, not at a set hour. While it runs the price is pushed; when it stops nobody pushes and
  the price comes back. The payer is the client who wanted to be done. Reversal traders fade at a fixed clock, when half of the pushers are still there; the silence after heavy
  trading is on no screen as a signal. The table leans this way: a peer gap at 14:00 faded pays 2.0 on normal volume, 1.8 on light, 4.5 (t 4.8) on heavy days (FL82) [m].
- **Rule:** ranks 1-700, every half hour t from 11:30 to 15:00. *Wet:* relative volume from 09:30 to t-60 over 1.5. *Dry:* relative volume of the last 60 minutes under 1.0 and not above
  the median of the five closest peers (return correlation) in that hour. *Alone:* those peers' median volume until t-60 under 1.2. *Pushed, not jumped:* residual since the open
  over 1 unit, no five-minute bucket (the opening jump from the first print included) above *half* of it. No news. First time per name and day. Against the residual at market at t+1, out at
  15:55 at market. Sector ETF hedge, equal size.
- **Control:** (a) same volume path, but one bucket holds over half of the move (a digested story, no client); (b) still wet at t, same residual. **Killed if** it earns under 5, or
  less than 2 more than control (a): then it is EV6 (3.7 at 11.7) again.
- **Variants:** main; closing auction; held to the next open.
- **Arithmetic:** 6-7 [g] at 2.6-3.4 (ranks 1-200), 4.0 (201-500), 5.5 (501-700): half a midday spread, half a late one, about 0.7 for the hedge. Names a day, 2014 [c]: turn dry 69, no news 50, residual over
  one unit 31, no jump over half 12, peers not wet 10 (industry by SIC-2 in the count). So about 2,500 a year; control (a) has about 19 a day. With a third instead of a half only 4 a day remain. Capacity at $25,000 no issue.
- **Data:** have. **Nearest:** TS69 (order ends, never run), FL82 heavy days, PF23. New: the trigger is the *end* of the volume, at the name's own minute, with the peers dry.

## AF-02 · Toronto shows its hand at 15:40

- **Story:** pension and index orders for Toronto's close become public at 15:40. In names traded in both cities the push reaches New York at once. The order has no opinion and is filled at
  16:00; afterwards the reason for the price is gone. New York traders don't have the minute in their calendar. We answer in the auction, before the cut-off.
- **Live warning:** Toronto moved the minute to 15:50 in 2021, which is New York's cut-off for auction orders. The rule can be judged on 2018-2021 as written; traded today it must enter at market about
  15:53 (half a spread, about the same cost) while Toronto's push may still be running.
- **Rule:** companies with ordinary shares listed in both cities, members, any rank. At 15:43: move since 15:40, less beta x (XLE for oil and gas, GDX for miners, SPY for the rest) and less the
  median of US members of the same industry in the same minutes, over 2 units of that window, on 2x the bucket's normal volume, no news since 15:30. Limit-on-close *against* it,
  half a unit beyond the 15:43 price. Out in the next opening auction. Hedge with the same fund.
- **Control:** same rule at 15:40 in US names of the same industries; same names when Toronto is shut. **Killed if** under 5 or within 2 of the US names. Report miners, drillers, banks
  and rails apart: if only miners pay, it is gold.
- **Variants:** main; market-on-close instead of a limit; next close.
- **Arithmetic:** 7 [g] at 4 (auction, auction, hedge); 200-400 fills a year [g]. Nearest measured relatives: PF4 7.3 at 4.2 (t 2.4) with an industry anchor, FL9 1.2 without one [m].
- **Data:** have, except the list of two-city companies and Toronto's holidays (public). The list: CIKs with a form 40-F (`clean/sec/filings.parquet`, joined by `security_ciks`), 51-56 members a day [c]. The count used every 40-F
  of 2011-2018; the rule must use only a 40-F filed in the 400 days before the session. Canadians who file a 10-K are missing. Cut-off by session from `cutoff`. **Nearest:** PF4, FL9: other exchanges' minutes; nobody had a foreign one.

## AF-03 · The leveraged fund that is larger than its pond

- **Story:** funds of three times the day's return must trade assets x L(L-1) x return before 16:00, with the move. In SPY that is a drop, in gold miners or biotech it isn't. The fund's
  holders pay. Known, but everybody measures it in the index; pond by pond the ratio changes tenfold within the sample.
- **Rule:** GDX (NUGT, DUST), XBI (LABU, LABD), XLF (FAS, FAZ), SMH (SOXL, SOXS), IWM (TNA, TZA), XLE (ERX, ERY). At 15:30: pressure = (21-day dollar volume of the 3x funds in brackets over the fund's own, to yesterday) x |move since `pc`|. Enter
  with the move where pressure is over 0.5% (ratio 0.25 at a 2% move) and the move is over 1.5%. Out at market 15:59. No hedge; at most the three largest a day.
- **Control:** the dose. Ratio by year, 2012 to 2017: GDX 0.09 to 0.45, XBI 0 to 0.42, XLF 0.93 to 0.09 [c]. Same moves with a ratio under 0.1 are the placebo: XBI has 328 such days, most of them before its 3x funds started in mid 2015, and
  219 trade days after [c]; that is the clean test. XLF is only a hint (100 trade days, 42 of them in 2012). **Killed if** the placebo pays within 2 bp of the trades, or XBI doesn't change in 2015.
- **Variants:** main; closing auction; continuous size (pressure up to a cap).
- **Arithmetic:** 8-10 [g] (TS2 4.8, over 2 deviations 8.7 [m]) at 3.2-3.7 for GDX, 6.4 falling to 2.9 for XBI, 4.5 / 3.3 for XLF, 2.3 / 1.2 for SMH, 1.0 for IWM (2013 / 2017,
  `r3/hs`, late half hour). About 175 fund-days a year, with the day's whole move as stand-in for the move to 15:30 [c]. **57% of them are gold miners** (607 of 1,059), so report GDX alone. XOP never
  qualifies [c]; KRE left out, not counted. Large capacity.
- **Data:** daily bars of the leveraged products (on disk, `clean/bars/<year>`). Better: fund assets from the half-yearly and quarterly reports on EDGAR (free, about 100 documents).
  **Nearest:** FL1, TS2, FL2, CF50. New: only where the pond is small, and a test over time inside each fund.

## AF-04 · With the seller, never with the buyer

- **Story:** on the last afternoon before an index change, arbitrageurs have already bought what the funds must buy, and unload it. What the funds must *sell* nobody sold ahead, because that
  needs borrow and a stand against a bounce. So the announced buyer is late and the forced seller is alone.
- **Rule:** one ledger of rule-based sales due tonight, all known the evening before: names leaving the S&P 500, 400, 600 (not taken over); the sold side of the equal-weight rebalance (FL46's
  rule); the sold side of the momentum fund (FL47); share cuts over 1% at the quarterly update (FL45). Short at 13:00, cover in the closing auction, sector ETF hedge. Also short:
  announced *additions* to the S&P 500, for the warehouse is emptied. Shares due over the usual auction at least 10%.
- **Control:** the bought side of the same lists, same day; the same sold names on the next ordinary expiry. **Killed if** the sold side doesn't beat the bought side by 5 bp in the
  equal-weight and share lists (the 46 + 32 deletions alone prove nothing).
- **Variants:** main; 14:00; only the third with the lowest institutional ownership less index houses (13F, the only proxy for dear borrow before 2018).
- **Arithmetic:** 10-15 [g] at 4-5 for the large lists, 6-8 for S&P 500 names, 7-11 for those of the 400 / 600 [m]. Parts measured: deletions 42.6 (40 trades), 400/600 leavers 48.0 (t 1.9, 32 trades), additions short 30.2 (86), equal weight both sides 11.1
  (t 5.1, 2,295), momentum 5.5, share updates both sides -2.3. About 350 a year, on 4 large and some 15 single dates: judge by dates.
- **Data:** have. **Nearest:** FL40, CF24, FL46, FL47, FL45: all traded both sides alike. New: the side is the thesis, and buyers are sold.

## AF-05 · Three settlements before four o'clock

- **Story:** crude settles at 14:30, gold at 13:30, Treasuries at 15:00. The half hour before is when their desks finish; equity desks watch the index. The equity fund that hangs on the price
  moves late, and after the settlement nobody in the futures pit corrects it. Found as a wrong sign: energy ETFs *against* USO's 14:00-14:30 move lost 8.9 (t -2.8, 1 year of 6 up) [m].
- **Rule:** one rule, three markets. Move of USO 14:00-14:30, GLD 13:00-13:30, TLT 14:30-15:00 over 1.5 units of that half hour. Equity funds XLE / GDX / XLU and IYR that made under half
  of their beta (60 sessions, 5-minute, signed) x the move: with the move one minute after the settlement, out 45 minutes later at market. Hedge SPY.
- **Control:** the same rule at 11:00-11:30 and 12:00-12:30; for oil also Wednesday 10:30-11:00. **Killed if** gold *and* Treasuries don't share oil's sign, or the control hours pay as much.
- **Variants:** main; out at 15:59; XOP and OIH for XLE.
- **Arithmetic:** 3-4 [g] (the 8.9 is the best of a long search) at 2-3 for XLE, XLU, IYR, about 4 for GDX. About 27 days a year in oil [m], 80 in all [g].
- **Data:** have. **Nearest:** FL89 (reversed), LL90 (all hours, 1.7-4.3), LL85 (0.7), LL93. Test, don't trust.

## AF-06 · The reversal list, entered at each name's own minute

- **Story:** as AF-01, for a list that already pays. PF23 asks at 13:00 whatever has happened; the pusher of one name left at 11:30, that of another works until 15:00.
- **Rule:** PF23's five-part score, thresholds and cheap list unchanged, computed every half hour from 11:30 to 15:00. At each mark: a stretched name that has just turned *dry*
  after being *wet* (AF-01's two volume conditions) is entered. At 13:00 also every stretched name that isn't wet at that moment. One that is wet at 13:00 waits for its dry mark, and is dropped if there
  is none by 15:00. One entry per name and day, out in the closing auction. Nothing later than the mark is used.
- **Control:** the same name-days at 13:00. **Killed if** the own minute adds less than 1.5 bp to the 13:00 entry, or the names still wet do as well.
- **Variants:** main; next open (PF23: 6.8 [m]).
- **Arithmetic:** 5.5 [g] against 3.9 (t 11.5) [m]; cost 4.5-5.4. About 3,000-5,000 a year [g] change their minute. **Data:** have. **Nearest:** PF23, PF6. One family with AF-01.

## AF-07 · Wet and dry in the funds

- **Story:** as AF-01 for a client who sells a sector in one ticket. The fund is pushed off SPY, the volume stops, and the spread is a tenth of a stock's.
- **Rule:** the 28 equity funds less SPY. Volume conditions of AF-01 against the *fund's own* norm and SPY's surprise in the same window (over 1.5 until t-60, under 1.0 since). Move against beta x SPY
  since the open over 1 unit, no bucket over half of it, no 10:00 or 14:00 release in the wet phase. Against it at t+1, out at 15:55 at market, SPY hedge.
- **Control:** still wet; one jump. **Killed if** under 3 or no better than still wet.
- **Variants:** main; closing auction.
- **Arithmetic:** 3-4 [g] at 1-2.5 plus 0.5 for SPY (DIA, QQQ, IWM, MDY, XLE, XLV, XLY, XLI, IYR, XRT; skip XBI, XLF, GDX, KBE, ITB, whose own cost is over 3). 150-250 a year [g]. **Data:** have. **Nearest:** TS8 and TS12 (no volume path).

## AF-08 · The first print prices the industry (to build)

- **Story:** a new share starts trading at a random minute between about 10:00 and 13:00. Its first price over the offer is a number about the *industry*: how much money wanted this kind of company
  today. It comes without calendar and headline, and traders look at the newcomer, not at its neighbours.
- **Rule:** surprise = first print over offer, less the average of the last ten offerings, less the five peers' own move from their open to the minute before. Over +10%: long the five closest peers (same
  SIC-4, else 3; ranks 1-1500); under -10%: short. Five minutes after the first print, out in the closing auction, sector hedge. Drug developers apart. Offer over 5% of the peers' daily dollars.
- **Control:** the rival story (holders sell the neighbours to pay for the newcomer) predicts a *fall in both cases*; the table decides. Same peers the day before. **Killed if** neither sign reaches 10.
- **Variants:** main; peers short on every large offering from 10:00; next close.
- **Arithmetic:** 12-15 [g] at 6-8. 537 offerings with a prospectus in six years, 439 with a peer, 94 of them drug developers [c]: about 60 events, 200-250 trades a year.
- **Data:** to build: offer price from the final prospectus (free, EDGAR) and minute bars of the first day (vendor has them; not on disk). **Nearest:** CF49 (trades the newcomer), LL49 (neighbours of
  offerings, 25-55 over days [m]).

## AF-09 · Stand on both sides where the volume is certain and the side is not

- **Story:** some closes must take large orders whose side can't be known. Those orders pay for the print. Resting limits in the auction earned 9.2 (t 8.6) at 3.4 on Russell and quarterly expiries,
  3.3 on ordinary days (CF38) [m].
- **Rule:** a name qualifies tonight if (a) it is day 3, 4 or 5 of the five-day index change (from September 2017) and its auctions on days 1 and 2 were over 1.6x normal relative to the market, or (b) its last
  three auctions were over 1.8x relative and tonight has no news, or (c) Russell or quarterly expiry and its own auction swelled at the last two such dates. Limit-on-close buy and sell at 1.5 usual
  print gaps from the 15:44 price. Out at the next open. Ranks 1-1000.
- **Control:** the same names with one swollen auction only. **Killed if** (a) and (b) don't beat 3.3 by 3.
- **Variants:** main; 2.5 gaps; part (c) alone.
- **Arithmetic:** 6-8 [g] at 3.5. Chance of a large auction: 59-65% in (a), 34% in (b), usual 14-25% [c]; the same names swell at every expiry (correlation 0.38 a quarter apart, ordinary days 0.03) [c].
  Candidates: (b) 13 a day, (a) about 90 on 12 evenings a year; perhaps 1,500 fills. In 2012-2017 (a) has only two windows: the rule is fixed now, the later years judge it.
- **Data:** have. **Nearest:** CF38, FL12, FL43. New: who qualifies.

## AF-10 · Home is closed

- **Story:** a price nobody can check comes back when the checker returns. Toronto's names on Canadian holidays (New York volume in the last hour 0.46-1.18 of normal, median 0.77, on ten holidays of 2014 and 2016 [c]); HYG and LQD on the days the bond market is shut while
  stocks trade (Columbus Day, Veterans Day) or closes at 14:00 before holidays.
- **Rule:** residual of the closed hours (Toronto names against XLE / GDX / SPY from the open; HYG and LQD against SPY and TLT from the open, or from 14:00) over 1 unit, no news: against it in the closing
  auction, out at 10:00 of the next session on which home is open.
- **Control:** same names and rule on the sessions before and after. **Killed if** within 3 of it.
- **Variants:** main; out at the open.
- **Arithmetic:** 8 [g] at 5-7 (Toronto), 3 (bond funds). Under 250 trades a year on about 15 days: small book, clean claim. **Data:** two holiday lists (public). **Nearest:** FL86, FL91.

## AF-11 · Toronto shows New York's hand

- **Story:** pension and index orders buy a sector in both countries. If Toronto's energy names jump together at 15:40, New York's energy imbalance, published five minutes later, has the same side.
- **Rule:** at 15:41 median move since 15:40 of the two-city energy names (at least 8) over 2 units on 1.5x volume, less beta x USO and SPY: XLE with it, out 15:55. The same with miners and GDX.
- **Control:** 15:30-15:31 and Toronto holidays. **Killed if** under 2 after cost.
- **Variants:** main; out at 15:46.
- **Arithmetic:** 2-3 [g] at 1.2-1.3 in XLE plus 0.5 if hedged; miners pay GDX's 3.2-3.7 and are therefore a control, not a trade. At best 1 net: it stays on the list as a cheap test of AF-02's story. 60-100 a year [g]. One more line of code beside AF-02; both ends in the session. **Data:** as AF-02. **Nearest:** PF4.

## AF-12 · The client who didn't come

- **Story:** two evenings he came, tonight he is missing: the order is done and its push is given back. Silence is information nobody uses.
- **Rule:** ranks 1-1000. The last two auctions over 1.6x relative, both late residuals (15:30 to auction) on one side, together over 1 unit. Tonight volume 15:30-15:44 under normal, relative to the market.
  No news. Against the push by limit-on-close at the 15:44 price, out at the next close; sector hedge.
- **Control:** the same two late moves on ordinary auctions. **Killed if** within 2 of it (FL11 has 1.6 for any late move [m]).
- **Variants:** main; next 10:00.
- **Arithmetic:** 5-6 [g] at 3.5. Two visits: 24 names a day; next evening large again 31%, normal or below 45% [c]; about 4 a day after the unit filter [g]. **Data:** have. **Nearest:** TS69, PF13, FL11.
  Weakest of the list: its parents never showed a reversal.

## AF-13 · A filter for other books: no regular client on the eve of results

- **Rule:** FL7, PF13, PF12, PF36's habit part and every "follow the regular" list skip names that report between tonight's close and the next open (EV76's calendar) and the session after.
- **Why:** the continued flow falls from 0.14 to 0.05 in that last half hour, 0.08 for the whole next day against 0.26 [c, 1,949 programmes]. **Test:** the skipped trades alone must earn under a third
  of the rest. No cost, 2-4% of the trades.

---

## Order of testing, overlaps

AF-01 first (AF-06 and AF-07 share its volume path; if AF-01 fails its control (a), drop all three), then AF-03, AF-04, AF-02 with AF-11, AF-05, AF-09, AF-10, AF-12. AF-08 needs data first.
**Quota:** of the twelve trades, 9 enter or leave between 09:35 and 16:00 in continuous trading (not AF-02, AF-09, AF-12). Both ends: AF-01, AF-03 (out 15:59), AF-05, AF-07, AF-11, five of twelve.
**To buy:** nothing. **To build:** AF-08 (prospectuses, first-day bars), lists for AF-02 and AF-10.

## Rejected, one line each

- **Cashing in the calls** (holders of in-the-money calls sell on expiry afternoons): winners' volume doesn't rise on ordinary third Fridays (+0.03 in every return class up to 30%) [c].
- **Up over 30% on expiry Fridays:** 5-9% more volume, a cell left over from a dead story.
- **Rush to finish before results:** the opposite happens [c]; became AF-13.
- **Buy-write funds selling calls 11:30-13:30 on the third Friday:** the window is real (index rule book), the size gives 2-3 bp against an error of 3 on 72 days; put-write funds offset it.
- **Last fixing of bank notes (valuation and autocall dates):** hedges net out and most notes are small; reopen only if FI-14's gate (150 a year) is passed.
- **Offering launched, not yet priced:** TR-09. **Index trend through laggards / in SPY at half the cost:** TR-11, TR-12. **Bond day:** TR-13.
- **Attendance at 15:30; one ticket through several habits:** in the talks "flow", "continuation" and "fades". **Timetable of doors:** PF30, PF38, FT39.
- **Shorts cover on Tuesday to skip the weekend fee:** P5-06. **Bank under its average price:** PX-12. **Floating merger windows:** FI-15. **Blocks wake the machines:** "flow".
- **HYG and LQD without an anchor after 15:00, faded:** TS17 goes on to the next close (7.5) [m].
- **Rating agencies in the afternoon:** the newsroom stopped carrying them after 2014 ("livenews").
- **Floor broker's headline on closing imbalances:** 2013-2016 only, nothing left for the later years to judge.
- **Order behind schedule on a dry day, followed into the close:** the residual at 15:30 still comes back (LL63 0.9, FL82 1.8 on light days) [m].
- **All forced buying in one ledger by size over the auction:** ranks announced additions first, and they fall; became AF-04.
- **Five closes followed in the direction of the first two:** no readable side; became AF-09.
