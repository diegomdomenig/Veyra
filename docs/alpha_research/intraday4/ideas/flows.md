# Round 4 ideas: forced and predictable flows, auctions, corporate actions, calendars (CF)

*2026-12-22. Ideas only; no returns were computed for this file. Event counts are for universe members, 2012-2021, counted for this file unless marked "about". Expected edges are guesses.*

**What I had seen of 2022-2023.** One row of `check_2022_2023.md` (TS27) and three lines of `book_2012_2023.md` (among them the share of dollars that enters at the open) turned up in an earlier text search. Commit titles and memory notes also say how many round-3 trades held in total. No idea here builds on TS27 or uses any of that. I know no 2022-2023 number for any parent below.

## Lessons

1. **The ex-dividend day has the wrong shape, and so does the pay date.** Overnight into the ex-day the price falls by less than the dividend (longs gain 7.1 bp, t 8.6), then slides from open to close (-17.7 for yields over 1%, t -5.0). Efthymiou and Leledakis (2013) report the same shape and blame resting orders that are not adjusted for the dividend. But high yielders also lose from open to close on the **pay date** (-19.3, t -5.1), where nothing is adjusted. Either high yielders always lose by day, or two mechanisms look alike. Yields under 0.5% show nothing on either date (-0.9 and -0.8), so the effect grows with the yield. The ex-date names also fell over the five sessions before it (-18.5, t -2.6). Round 3 has no ordinary-day control for the same names. That is the first thing to run (CF1).
2. **An auction of eight times normal size leaves a dent; a normal one doesn't** (12.5-25 bp against 1.0). Forced volume is what matters, not the size of the move. Heavy and late opening auctions agree (TS28's follow trade loses 7.4; FL30's late opens fade by 44 when five minutes late). So ask where forced auction volume can be known beforehand.
3. **Late weakness carries on until 10:30.** FL63 bought late dips at the close and lost 6.5 to 9.7 bp by 10:30, in names with and without buybacks; only 1.7 of it came overnight. TS90, fading the day's move, lost 8.9 by 10:00. Lessons 2 and 3 have opposite signs. The auction's volume may be what decides between them (CF23).
4. **When index funds should have bought, somebody had already done it.** S&P additions, Nasdaq-100 day-of trades, offerings and completed stock deals showed no pressure on the day. The money was in the other leg: deletions (70 bp in the last afternoon), acquirers after completion (73 bp short), offerings that keep falling all day (-39.6 from 10:00). **Forced sellers still move prices; forced buyers are front-run.** Most new theses below look for sellers whose date is known and whose name isn't on anybody's list.
5. **Controls that worked as well as the idea:** down 8% bounces like down 10% (Rule 201 is irrelevant; the forced sale is what matters); last hours without any calendar event; bonds outside refunding months gave exactly zero, which speaks for the refunding story.
6. **Ten dates are not evidence.** June share updates, Nasdaq-100 and Russell-day trades rest on 10 sessions each. I propose events with hundreds of dates, or ways to add dates.

**Conventions.** "Hedge: sector" is the name's sector ETF. MOO/MOC are auction orders (about 1 bp a side). Every choice between variants is made on 2012-2017 and judged on 2018-2021. "Known" times follow the data card.

---

# A. New theses

## A1. Prices that are adjusted by machine

#### CF1 · High yielders lose by day, every day
- **Story:** holders of high-yield stocks are paid at night and care little about the day; liquidity-seeking sales by income funds and retirees fall in the session. If so, FL59 and FL61 are two samples of one standing effect.
- **From:** FL61 (-17.7 on ex-days over 1% yield) and FL59 (-19.3 on pay dates), neither with an ordinary-day control; F16 (night and day components persist).
- **Rule:** top 2,000; yield of the last regular dividend over the previous close, known the session before. Every session that is not an ex-date, pay date or release day: names with a quarterly yield over 1% short MOO, out MOC. Hedge: sector.
- **Variants and control:** (a) main; (b) the reverse at night, MOC to MOO; (c) ex-days and (d) pay dates of the same names, measured less their own ordinary days. Control: names of the same sector, size and beta that pay nothing.
- **Expected:** 3-6 bp a day if standing, against 2.5-4.8 in auctions. If the ordinary day is zero, CF2, CF3 and CF33 rise in value and the pay date needs its own story. Refuted by zero in (a).
- **Data:** have.
- **Priority:** A. It decides how to read two of our clearest results.

#### CF2 · The lowered open: one rule for every mechanical price cut
- **Story:** on a special dividend, spin-off distribution, stock dividend or split the previous close is no guide any more. Resting sell orders are not lowered as buy orders are, and screens show a "fall" that invites dip buyers. The opening print is too high and the session corrects it.
- **From:** FL61 special dividends (-29.3, t -2.3), FL37 forward splits (39 short, t 1.9, n 209); Dubofsky (1992) on order adjustment; Hartzmark and Solomon (2019) on investors who ignore dividends.
- **Rule:** *displayed gap* = open over the raw previous close, less the true overnight return. Events: dividends over 3%, split factors between 1.005 and 1.9 (spin-offs, stock dividends), forward splits. Short MOO, out MOC. Hedge: sector. The date must be known: declaration date for dividends; for the rest a story or filing before the session, else excluded.
- **Variants and control:** (a) all; (b) only where the true overnight return is above the sector's; (c) scaled by the displayed gap; (d) from the close, 2 sessions. Control: same names, same true overnight return, no adjustment that day.
- **Expected:** 25-50 bp, cost 5. About 80 a year (528 dividends over 3%, 245 distributions in ten years, about 210 splits). Strongest with a high retail share. Refuted if the displayed gap adds nothing to the true one.
- **Data:** have; announcement dates for splits from news titles (built for EV35).
- **Priority:** A.

#### CF3 · ETFs on their own ex-dates
- **Story:** the same resting-order asymmetry exists in ETFs, which pay on fixed, published dates and cost 1-2 bp to trade.
- **From:** FL61, in instruments not tested.
- **Rule:** the 33 ETFs, 1,416 ex-dates in 2012-2021 (90% with a declaration date; the sponsors publish the calendar). Long MOC the evening before, flip to short at MOO, out MOC. Hedge: SPY for sector funds; none for SPY; TLT against LQD.
- **Variants and control:** (a) both legs; (b) night alone; (c) day alone; (d) monthly bond payers (TLT, LQD, HYG; 359 dates) alone. Control: the same fund on the session one week before.
- **Expected:** yields are 0.2-0.7%, so 2-5 bp a leg against about 1 a side. Refuted if the night leg is under 1 bp.
- **Data:** have.
- **Priority:** A. A cheap, clean replication of the mechanism elsewhere.

#### CF4 · Short sellers step aside for the dividend
- **Story:** a short seller owes the dividend, and lenders recall stock over the record date. Some shorts cover before the ex-date and return on the ex-day. That lifts the price into the last close and presses it after the open.
- **From:** FL61's shape, as a rival explanation. One row already speaks against it: ex-date names fell over the five sessions before (-18.5, t -2.6), where covering should lift them.
- **Rule:** ex-dates with a yield over 0.5%. Crowding: short-volume ratio against its own 60 sessions (previous session's file, public that evening) and, from 2018, short interest over shares outstanding. Top third by crowding: short MOO on the ex-day, out next MOC. Hedge: the uncrowded third's ex-days on the same dates.
- **Variants and control:** (a) main; (b) long from 3 sessions before to the last close; (c) short interest, 2018-2021 only. Control: the same crowded names on pay dates, when no short obligation changes.
- **Expected:** 10-15 bp on about 900 trades a year if this is the driver; zero if resting orders are.
- **Data:** have.
- **Priority:** B. Valuable as a test between explanations.

## A2. Sellers whose date is known and whose name nobody lists

#### CF5 · Vest day
- **Story:** restricted stock vests on fixed dates, the same for all employees. Brokers sell part of it the same day or the next to pay tax ("sell to cover"). The date isn't in any calendar, but officers' Form 4 filings show it a year ahead: tax withholding is transaction code F.
- **From:** new. Edmans, Goncalves-Pinto, Groen-Xu and Wang (2018) show executives sell soon after vesting; the use of code F as a calendar for everybody's shares is ours.
- **Rule:** days on which 3 or more insiders of a firm had a code F: 33,451 in 2012-2021. 62% fall within one calendar day of the same firm's date a year earlier. Predict this year's date from last year's (next session if closed). Short MOO on the predicted day, out MOC the next session. Hedge: sector. Skip a results day within 2 sessions.
- **Variants and control:** (a) top third by last year's stock compensation over market value, or by withheld shares over volume when that is missing; (b) all; (c) long from the second close, 3 sessions; (d) only dates seen in both of the two previous years. Control: the same names 10 sessions later; and firms whose compensation is under 0.1% of value.
- **Expected:** 8-20 bp in (a), cost 5; about 5-8 trades a day on average, a third of them in February and March. Strongest where employees are paid in stock (software, biotech, semiconductors) and volume is low. Refuted if the top third equals the bottom third.
- **Data:** have (`insider_trades`, `facts`: check the stock-compensation tag's coverage).
- **Priority:** A. Many dates, a dated forced seller, a source nobody reads this way.

#### CF6 · Shares handed to a fund's investors
- **Story:** venture and buyout funds give listed shares to their own investors, who mostly sell at once. The hand-over shows in Form 4 as code J by a 10% owner, within two business days.
- **From:** new here; Gompers and Lerner (1998) on venture distributions.
- **Rule:** code J disposals by 10% owners (1,919 name-days), over 0.5% of shares outstanding, with no price. Short at the next open or 3 minutes after an acceptance in the session; out after 5 sessions MOC. Hedge: sector.
- **Variants and control:** (a) main; (b) footnote says "pro rata" and "distribution"; (c) 2 sessions; (d) long after 10 sessions, for 5. Control: code J with a mere change in the form of ownership (footnote, or the shares reappear under a related owner).
- **Expected:** 30-60 bp over 5 sessions, cost 8-15, about 100 trades a year. Refuted if the control falls as much.
- **Data:** have; footnotes to extract from the raw Form 4 sets (small).
- **Priority:** A.

#### CF7 · A large holder is working an exit
- **Story:** a 10% owner who sells over days must report each batch within two business days while the rest is still to come.
- **From:** EV117 (officers' large sales, 13.7) looked at insiders as informed; here the seller is a flow.
- **Rule:** non-officer 10% owners with open-market sales over $20M (2,216 name-days) or over 5 times the hedge size of the name, a second report within 10 sessions, and over 1% of the company still held. Short 1 minute after acceptance (MOO if overnight), hold until 3 sessions pass without a new report, at most 10. Hedge: sector.
- **Variants and control:** (a) main; (b) the last sale happened in the last two sessions; (c) first report only. Control: the final sale (nothing left), which is CF8 and should go the other way.
- **Expected:** 25-50 bp over about 4 sessions, about 80 a year.
- **Data:** have.
- **Priority:** B.

#### CF8 · The overhang is gone
- **Story:** buyers wait while a known holder unloads. The report that shows zero left removes the reason to wait.
- **From:** the mirror of CF7; EV31's holder sales fell less (-5.4) than company sales (-24.1), though neither number is significant (t -0.2 and -1.2).
- **Rule:** events: a Form 4 with shares after of zero for a 10% owner who sold on 2 or more dates in 60 sessions; a 13D/A or 13G/A flagged `below5` after sales; a 424B7 for all remaining shares. Long at the next open, 5 sessions. Hedge: sector.
- **Variants and control:** (a) all; (b) stock down over 5% against its sector since the first sale; (c) 10 sessions. Control: a report by the same kind of holder that leaves over half the stake.
- **Expected:** 30-60 bp, cost 7, about 100 a year. Refuted if (a) equals the control.
- **Data:** have.
- **Priority:** A.

#### CF9 · The sponsor's next block
- **Story:** after a sponsor-led secondary the remaining shares are locked for a set number of days, often 45, 60 or 90. When that ends, the next block follows quickly. Bidders shade the price ahead of it.
- **From:** FL65 (IPO lock-ups) couldn't be tested, since new listings aren't members. Follow-on lock-ups fall on members.
- **Rule:** 424B7 filings, plus 424B4/B5 with a selling holder (1,165 and more). The holder keeps over 5% (13G, Form 4 or a later sale). Lock-up end = pricing day + the stated days; default 60 where the text is missing. Short MOC 3 sessions before the end, out 5 sessions after. Hedge: sector.
- **Variants and control:** (a) main; (b) the end falls within 10 sessions after results (the usual window); (c) price above the last deal price. Control: secondaries in which the holder sold out.
- **Expected:** 40-80 bp over 8 sessions, about 80 a year. Refuted if the control matches.
- **Data:** have; the length must be read from the underwriting section. The covers on disk rarely contain it (5 of 400), so a full-text fetch of about 1,200 filings (under 1 GB) is needed.
- **Priority:** B.

#### CF10 · Under the offer price
- **Story:** in a follow-on, banks may support the price at the offer price and buy back up to the over-allotment. Once the stock trades clearly under it, the support has given up and every buyer of the deal is under water. Above it, the banks exercise the option and there is no buyer of last resort, but no seller either.
- **From:** EV31: buying the gap lost 39.6 from 10:00 to the close (t -3.7), 162.7 for gaps over 10%. The gap was measured from the old close; the level that matters is the deal price.
- **Rule:** overnight deals with an offer price on the prospectus cover or in the 8-K. At 10:00: price more than 0.5% under the offer → short to MOC. Price between -0.5% and +0.5% at 10:00 and at 12:00 → no trade; a first break under after 12:00 → short to MOC. Hedge: sector.
- **Variants and control:** (a) under at 10:00; (b) late break; (c) over the offer by 1% → long to next MOC; (d) (a) held 3 sessions. Control: the same distance from the offer price on session 10, after support ended.
- **Expected:** 60-100 bp, cost 15-18 at 10:00, about 60 a year. Refuted if the sign doesn't change at the offer price once the gap is held fixed.
- **Data:** to build: 24,102 covers on disk; a simple pattern finds a dollar price in 24% (about 5,700); at-the-market and debt prospectuses make up much of the rest.
- **Priority:** A.

#### CF11 · The convertible's hedge day
- **Story:** hedge funds that buy a new convertible short part of the stock while the deal is priced, usually in one session. The pressure is mechanical and stops at the pricing.
- **From:** new here; de Jong, Dutordoir and Verwijmeren and co-authors tie the announcement fall to this shorting. The share of hedge funds among buyers changed after 2008, so expect less than older papers.
- **Rule:** launch: a title naming convertible notes (378 name-days), or an evening 8-K. Leg 1: short MOO on the pricing day, out MOC. Leg 2: long MOC, 3 sessions. Completion is confirmed later by one 8-K with items 1.01, 2.03 and 3.02 (916 filings), usable as a label only. Hedge: sector.
- **Variants and control:** (a) leg 1; (b) leg 2; (c) leg 2 where the company announced a buyback with the deal; (d) deals over 5 sessions of volume. Control: straight-debt offerings (2.03 without 3.02).
- **Expected:** leg 1 40-80, leg 2 30-60 bp, cost 5-6. About 40 launches a year with a known time, 90 if evening filings are read. Refuted if leg 2 is zero.
- **Data:** have; launch filings need text already on disk.
- **Priority:** A.

#### CF12 · The bank inside an accelerated buyback
- **Story:** the bank delivers borrowed shares on day one and buys them back over months. It gains when it buys under the average price, so it buys more on dips and stops at a date of its choice. The support is real and has an end.
- **From:** FL62 found no support from ordinary buybacks (2.3, t 0.8), where the timing is unknown. Here a contract fixes the amount. Guéant, Pu and Royer (2015) model the bank's behaviour.
- **Rule:** 8-K text with "accelerated share repurchase" (about 0.2-0.3% of filings on disk, so 600-750) and an amount over 1% of value. From the second session for 40: at 11:00, residual move under -1 sigma without news → long to MOC. Hedge: sector.
- **Variants and control:** (a) dips; (b) dips under the average price since the start; (c) short for 5 sessions after the completion filing. Control: the same firm in the 40 sessions before the start.
- **Expected:** 8-12 bp on about 1,500 trades (cost 9: enter with a limit or restrict to ranks 1-300); (c) 30 bp. Refuted if before equals during.
- **Data:** have the text; a keyword pass over 300,000 filings (hours, no model).
- **Priority:** B.

#### CF13 · Flow-back: holders who cannot keep the acquirer's shares
- **Story:** when a stock deal closes, the target's holders receive shares of a larger company, often outside their mandate (a small-cap fund gets a large cap). They sell over the next days.
- **From:** FL49: acquirers fell after completion (73.3 short, t 3.5, 205 trades). We bet on index buying and found the opposite; this names the seller.
- **Rule:** at completion (8-K 2.01, public): new shares over the acquirer's volume, times the share of the target held at the last 13F by managers who held none of the acquirer. Top half short MOC, 5 sessions. Hedge: sector.
- **Variants and control:** (a) main; (b) weighted by the size mismatch; (c) wave timing: 1, 3 and 10 sessions; (d) long after 10. Control: deals whose target was held by the same managers as the acquirer; and cash deals.
- **Expected:** 80-120 bp in the top half. About 20 a year on `merger_terms`, which nearly stops in 2020 (16 deals in 2020-21); 40 with S-4 filers added. Refuted if the mandate mismatch doesn't rank the falls.
- **Data:** have; terms after 2019 to extend from S-4 filings (250 a year).
- **Priority:** A.

#### CF14 · Takeover cash looks for a new home
- **Story:** when a large cash deal closes, billions reach holders on one day. Sector funds must put them back into the same sector.
- **From:** new.
- **Rule:** cash deals (delisting class `merger`, 861 in all; cash value = last price x shares) over 1% of the sector's float value, or over 5 sessions of volume of the five closest peers. Long the five closest text peers by common ownership with the target, MOC on the last trading day, 3 sessions. Hedge: sector.
- **Variants and control:** (a) main; (b) peers weighted by the target holders' own positions; (c) the day of payment to the next. Control: peers with no shared holders; stock deals.
- **Expected:** 15-30 bp, about 25 deals and 125 trades a year. Refuted if ownership overlap doesn't matter.
- **Data:** have (13F, text peers, delistings).
- **Priority:** B.

#### CF15 · Dividend cash spent on the holders' other stocks
- **Story:** an index or income fund that receives a large dividend spreads it over everything it holds. The buying lands on other stocks than the payer, on a date fixed weeks ahead.
- **From:** FL59 looked at the payer's own shares and found -11.8. FL60 (the market's total) wasn't specific.
- **Rule:** each pay date: cash to each manager = shares held x dividend. Spread it over the manager's portfolio by weight; sum by stock; divide by its volume. Top tenth long MOC on the pay date, out next MOC; bottom tenth short. Hedge: dollar-neutral in sector.
- **Variants and control:** (a) main; (b) index and mutual-fund managers only; (c) MOO to MOC on the pay date. Control: the same cash spread on the ex-date, when nobody has received it.
- **Expected:** 3-6 bp in auctions (cost 2.7) on 200 names a day, clustered in mid and end of month. Refuted if ex-date equals pay date.
- **Data:** have.
- **Priority:** B. Small edge, but auction to auction.

#### CF16 · Who sells the morning after
- **Story:** after a bad day holders sell at different times. Hedge funds the same day, index funds at the close, mutual funds the next day (orders arrive until 16:00, the manager sees them overnight), households the next morning. Ownership tells which stock is still to be sold.
- **From:** F25 (TS96, morning after a rout: 16.6, t 3.3; 23.7 in the first half of the window, 10.1 in the second) didn't ask who sells what.
- **Rule:** SPY down over 1.5% close to close. Ownership by adviser type from 13F and Form ADV. At the next MOO short the top fifth by active mutual-fund share, long the bottom fifth, matched on beta, size and the day's return; out 11:00. Then the reverse from 11:00 to MOC the day after.
- **Variants and control:** (a) short leg; (b) recovery leg; (c) after two bad days; (d) top fifth by retail share, out 10:30. Control: days with SPY up over 1.5%.
- **Expected:** 8-15 bp, cost 6-10, about 20 days a year x 200 names. Refuted if the up days look alike.
- **Data:** have (13F classes 2004 on, about 60% matched).
- **Priority:** B.

#### CF17 · The one-year mark
- **Story:** a private US investor pays far less tax on a gain held over a year. When a crowd bought on one day and is up, many wait for day 366. When it is down, the tax loss is worth more before the year ends.
- **From:** new; the tax-timing literature (Constantinides 1984; Reese 1998 on IPOs one year on).
- **Rule:** day with volume over 6 times normal exactly one year before (32,314 name-days). Gain since over 30% (11,903): short MOO on the first session after the anniversary, out MOC 2 sessions later. Loss over 20% (6,318): short from 5 sessions before to the anniversary. Hedge: sector.
- **Variants and control:** (a) gains; (b) losses; (c) gains where retail bought net a year ago (sub-penny flow that day); (d) long after, for 5 sessions. Control: the same names at 9 and 15 months.
- **Expected:** 8-15 bp in (c), cost 5, about 1,200 trades a year in (a). Refuted if 9 or 15 months look the same.
- **Data:** have.
- **Priority:** A. Many dates, a legal reason, a sharp placebo.

#### CF18 · Winners sold on the first morning of January
- **Story:** the mirror of tax-loss selling: gains are deferred into the new tax year.
- **From:** FL58 (losers, 178.6 on 9 dates) never looked at the winners.
- **Rule:** top tenth by return of the calendar year among names with above-median retail share. Short MOO on the first session of January, out MOC on the third. Hedge: IWM.
- **Variants and control:** (a) main; (b) long the last 5 sessions of December (nobody sells). Control: first session of February and of July.
- **Expected:** 40-80 bp, 10 dates. Weak evidence by nature; pool with CF17 as one tax family.
- **Data:** have.
- **Priority:** C.

## A3. Bonds, settlement and the close

#### CF19 · Before and after the 13:00 bond auction
- **Story:** dealers hedge ahead of a Treasury auction and lift the hedge once it is placed. Yields rise into 13:00 and fall afterwards.
- **From:** FL55: TLT's month-end gain came only in refunding months (13.8, t 3.3, all ten years; other months 0.0). Lou, Yan and Zhang (2013) show the pattern over days; the intraday path in TLT is untested here.
- **Rule:** days with a 10-, 20- or 30-year auction at 13:00 (about 27 a year). Short TLT MOO, cover 12:55; long 13:05 to MOC and to the next MOC.
- **Variants and control:** (a) before; (b) after, same day; (c) after, next close; (d) size of the sale against its last four. Control: 2- and 3-year auctions, and the same weekday without one.
- **Expected:** 4-10 bp a leg, cost 1.6-2. Second use: high-dividend and utility shares after 13:00. Refuted if the short maturities move TLT as much.
- **Data:** to build: the auction calendar and sizes from TreasuryDirect, free, under 1 MB.
- **Priority:** A.

#### CF20 · Settlement drains
- **Story:** on the days new Treasuries settle (mid-month and month end) and corporate taxes fall due, cash leaves dealers' books. Leverage is dearest that day.
- **From:** new; FL53's nights around the 15th gave 2.9 (t 0.9) without a reason to choose them.
- **Rule:** net new cash of the settlement (issues less redemptions) over $30bn. Short SPY and IWM MOC the session before, cover next MOC; long the session after.
- **Variants and control:** (a) main; (b) with quarterly tax dates; (c) high-beta less low-beta stocks. Control: settlements that repay more than they raise.
- **Expected:** 5-10 bp on about 25 dates a year, low t. Refuted if net paydowns look alike.
- **Data:** the same free Treasury file.
- **Priority:** C.

#### CF21 · Giant closing auctions in sector ETFs
- **Story:** a sector fund's closing auction is tiny (0.2-3% of volume), so one large order moves the print away from the basket. Arbitrage can't act until the next open.
- **From:** FL95's mechanism in instruments with no news and a known fair value.
- **Rule:** ETF closing auction over 5 times its 60-session median (6,334 fund-days; 2,654 over 10 times). Print against fair value = 15:55-16:00 VWAP moved by SPY's last minutes. Beyond 1 half-spread unit: opposite side at MOO, out 10:00 and MOC. Hedge: SPY.
- **Variants and control:** (a) main; (b) print against the members' own closes (synthetic basket); (c) over 10 times; (d) the members lean with the ETF's print the next morning. Control: large auctions that print at fair value.
- **Expected:** 3-6 bp, cost 2-4, about 200 a year after the filter. Refuted if the gap is gone at the open.
- **Data:** have.
- **Priority:** B.

#### CF22 · Two giant auctions in a row
- **Story:** a second large auction within a day of the first means the trade is being spread over several closes. The first isn't the end, so fading it is early.
- **From:** FL95 faded every spike. 3,569 of the 42,390 followed an auction of 4 times or more the day before.
- **Rule:** predict a multi-day programme on day one: the auction printed at the late VWAP (patient, price-sensitive), the name isn't in a cluster of 20 or more, no index date. At 15:30 on day two join the day-one direction to MOC; fade only after a day with a normal auction.
- **Variants and control:** (a) join on day two; (b) fade after the end. Control: one-off spikes on day two.
- **Expected:** (a) 5-8 bp against 5; (b) 20 bp. The prediction may fail: count first how well day one tells the two apart.
- **Data:** have.
- **Priority:** C.

#### CF23 · Late weakness goes on until 10:30, unless the auction took it
- **Story:** an unfinished sale goes on the next morning; a sale finished in the auction leaves only the dent. The auction's volume tells which.
- **From:** FL63 controls (long from the close to 10:30: -9.7, t -3.6), TS90 to 10:00 (-8.9, t -4.4), against FL95 (+12.5 to +25 for fading heavy auctions). Same moves, opposite signs.
- **Rule:** at 16:01: residual return since 15:00 beyond 1 sigma, auction volume over its norm = A. A under 0.7: follow, MOO to 10:30. A over 4: against, MOO to 10:30. Hedge: sector. (The night itself needs the auction size before the close: CF46.)
- **Variants and control:** (a) follow when A is low; (b) fade when A is high; (c) A replaced by the share of the day's volume done after 15:30; (d) one score, move x (A - 1), traded MOO to MOC. Control: the same split by the *opening* auction of the day before.
- **Expected:** 6-10 bp a leg, cost 5-7, dozens a day. Refuted if A doesn't change the sign. (b) overlaps with FL95 and can't count as new evidence.
- **Data:** have.
- **Priority:** A.

#### CF24 · Changes in the S&P 400 and 600 and the Nasdaq-100, read from the announcements
- **Story:** funds on the small-cap indices hold a larger part of each member than S&P 500 funds do, and members trade less, so the same rule forces more volume. Fewer people front-run it. Names moving between indices are bought by one and sold by another; only the net counts.
- **From:** FL40: deletions 70.2 in the last afternoon (t 3.7, 69 trades) and still falling after (-83.7 for buying them). FL96 found 158 named changes from titles, only 10 of them deletions, and no edge (18.4, t 0.5). The deletions have to come from the article bodies. Round 3 had no list.
- **Rule:** parse Benzinga bodies (on disk from 2009) for S&P Dow Jones and Nasdaq announcements: name, index, side, effective date. Net demand = index weight x assets, summed over the indices left and joined, over volume. Net sold: short from 13:00 on the last session to MOC, held 3 sessions. Net bought: long from 13:00.
- **Variants and control:** (a) net sold; (b) net bought; (c) MOO after the announcement to the last session's 13:00; (d) moves within the family with net demand near zero. Control: (d), which should do nothing.
- **Expected:** 40-80 bp for net sold, 10-20 for net bought, cost 9. About 100 changes a year instead of 23.
- **Data:** to build from text we hold (a day's work; check completeness against the 500 list).
- **Priority:** A. It turns our best index result from 69 events into several hundred.

## A4. Constraint, borrow and rule-driven flows

#### CF25 · The margin clock
- **Story:** brokers sell out undermargined retail accounts at fixed times (after the open and in mid-afternoon), at any price. That is selling with a clock and no information.
- **From:** TS60's placebo: down 8% without touching Rule 201 bounced 37.2 to the close (t 3.8), as much as the rule itself. So the forced seller matters, not the rule.
- **Rule:** name down over 8% by the previous close or by now, no own news, retail share over 10%. Retail sells per 5 minutes (sub-penny) over 4 times their norm for the time of day while other flow is balanced. Buy when that ratio falls back under 1.5; out MOC. Hedge: sector.
- **Variants and control:** (a) main; (b) 09:45-10:30 only; (c) 14:30-15:30 only; (d) after two falling days. Control: the same fall with *non-retail* selling.
- **Expected:** 40-70 bp, cost 17-20, about 300 a year. Strongest in 2020-21, so report it without them. Refuted if the control bounces as much.
- **Data:** have.
- **Priority:** A.

#### CF26 · Shares called back for the vote
- **Story:** funds recall lent shares before the record date of a contested or important meeting. Shorts must return stock on a date that repeats each year, and lending resumes right after.
- **From:** new here; Aggarwal, Saffi and Sturgess (2015) show supply falls and fees rise before the record date.
- **Rule:** record date predicted from last year's (proxy text) or as the meeting date (8-K 5.07) less the firm's usual gap. Most crowded tenth by short-volume ratio, short interest from 2018. Long MOC 5 sessions before, out on the record date; short the 5 after. Hedge: uncrowded names in the sector.
- **Variants and control:** (a) before; (b) after; (c) contested meetings (DFAN14A) only. Control: uncrowded names on the same dates.
- **Expected:** 20-40 bp a leg, about 180 names a year. Refuted if crowding doesn't matter.
- **Data:** to build: record dates from about 18,400 proxies (first pages, about 2 GB) or the meeting-date rule for free.
- **Priority:** B.

#### CF27 · Resale registrations become effective
- **Story:** shares sold privately (mergers with shell companies, private placements) can't be sold until the SEC declares the resale prospectus effective. The notice appears on EDGAR with no headline. From then on the holders may sell.
- **From:** EV96: "notice of effectiveness only" 430 bp short, 44 trades, t 1.3.
- **Rule:** form EFFECT (2,699 on members) for firms with an 8-K 3.02 or 5.01 in the 12 months before and a 424B3 naming selling holders within 5 sessions. Short MOO after the notice, 5 sessions. Hedge: sector.
- **Variants and control:** (a) main; (b) registered shares over 20 sessions of volume; (c) from the first 424B3. Control: EFFECT without selling holders (mergers, debt exchanges).
- **Expected:** 80-150 bp, cost 15-30 with borrow, about 40 a year, most in 2020-21.
- **Data:** have.
- **Priority:** B.

#### CF28 · The close-out clock
- **Story:** a broker with undelivered short sales must buy by the open of the settlement day plus one: T+4, and T+3 from September 2017. A burst of short selling in a stock hard to borrow leads to buying at a known open.
- **From:** FL70 (threshold list) was Nasdaq-only from 2015 and had 265 events.
- **Rule:** hard to borrow: fails over 0.3% of shares in the last *published* file. Burst: short volume over 4 times normal. Long MOC on T+3 (T+2 later), out at the next open, 09:45 and 10:30.
- **Variants and control:** (a) main; (b) the date rule before and after September 2017; (c) short from that 10:30 to MOC. Control: one session earlier and later.
- **Expected:** 10-20 bp, cost 5 to the open, about 300 a year. The rule change is a natural experiment: the buying must move by one day.
- **Data:** have.
- **Priority:** B.

#### CF29 · Sector funds cut their largest holdings
- **Story:** the Select Sector indices cap single weights and the sum of large ones at each quarterly rebalance. When Exxon, Amazon or NextEra passes the cap, the fund sells it and buys everything else in one close.
- **From:** FL46: equal-weight rebalances gave 20.2 over 3 sessions in the S&P 500 (t 1.9) and nothing in the industry funds (-3.0). They move small amounts in many names. Here the sale is concentrated.
- **Rule:** weights from market caps of S&P 500 members by sector two weeks before; caps from the index rules. Predicted trade over 10% of volume: with it from 14:00 to MOC, against it from MOC for 3 sessions.
- **Variants and control:** (a) with; (b) against; (c) small members, always bought. Control: sectors under the cap.
- **Expected:** 5-10 bp, about 100 trades a year on 4 dates a year.
- **Data:** have; assets from N-PORT (2019 on), before that dollar volume.
- **Priority:** C.

#### CF30 · The day after a self-tender ends
- **Story:** arbitrageurs hold the stock while the company's own offer is open. After it expires the floor is gone and the unaccepted shares come back.
- **From:** EV104 traded the announcement (231 trades, nothing). This is the end.
- **Rule:** SC TO-I expiry, stated at launch; results in the last amendment. Short MOO the session after expiry, 5 sessions. Hedge: sector.
- **Variants and control:** (a) main; (b) heavily prorated; (c) price over the range (no floor: control).
- **Expected:** 40-80 bp, about 25 a year.
- **Data:** to build: expiry dates from about 250 filings.
- **Priority:** C.

#### CF31 · Moving to the other exchange
- **Story:** a stock that moves to Nasdaq becomes eligible for the Nasdaq-100 and leaves NYSE floor support; its closing auction changes rules for a few days.
- **From:** new; 66 stories, and 8-K 3.01 filings (1,329, mostly other matters).
- **Rule:** listing exchange changes in the trade files (20-70 a year from 2017) with a prior 3.01. Limit-on-close orders 1 sigma away on the first three days; long large movers from the announcement to the next reconstitution.
- **Variants and control:** (a) dislocations; (b) eligibility drift. Control: moves the other way.
- **Expected:** 10-20 bp on a few dozen names a year.
- **Data:** have.
- **Priority:** C.

#### CF32 · A fund that closes
- **Story:** a fund in liquidation sells everything within weeks, starting with nothing public but its board's filing.
- **From:** new; F74 (crash holders) failed since the holders weren't forced.
- **Rule:** a liquidation supplement (form 497) from a fund that holds over 3 sessions of volume of a stock (N-PORT). Short to the liquidation date; long 5 sessions after.
- **Variants and control:** (a) pressure; (b) rebound; control: fund mergers, where holdings move without a sale.
- **Expected:** 30-50 bp, few events: 491 final reports in 2019-21.
- **Data:** N-PORT from late 2019 only; 497 filings to fetch.
- **Priority:** C. Short history.

---

# B. Better trades from edges that are real but small or costly

#### CF33 · The ex-day as one position that turns at the open
- **Story:** the night gain and the day loss are the same orders seen twice.
- **From:** FL61: night +7.1 (t 8.6), day -4.4, over 1% yield -17.7 (t -5.0). Cost 5 a leg because each was booked as its own round trip.
- **Rule:** yields over 0.5%, declared before. Long MOC on the last session with the dividend; at the ex-day MOO sell and go short in one order; out MOC. Hedge: sector, turned at the same auctions.
- **Variants and control:** (a) both legs; (b) short leg over 1% only; (c) weight by yield, no threshold; (d) short leg only if the open is above the ex-dividend fair value from pre-market trades. Control: yield under 0.5%.
- **Expected:** 15-25 bp for both legs on yields over 1%, 4 auction sides (about 5). 574 a year over 1%.
- **Lever:** three auctions instead of four, and the subset where the unadjusted amount is large. That mask follows from the resting-order story, but I saw the table first, so only (c), which has no threshold, is a clean choice.
- **Data:** have.
- **Priority:** A, once CF1 has been read.

#### CF34 · The night book
- **Story:** a dozen small effects say who gains between the close and the open. Each earns 2-7 against a cost of 2.7-5; together they need one trade.
- **From:** FL23 63 sessions (2.4, t 5.6), TS92 (3.1, t 5.0), LL59 news (4.7, t 5.6), EV8 (4.3), EV156 (2.3), LL114 (1.6), TS87 (7.0), FL17 (its overnight give-back), FL61's night leg (7.1), TS77's fade reversed (2.2).
- **Rule:** each signal standardised by its own past; equal weights by group (persistence, news, crowding, dividends). At 15:40, trade only the top and bottom 5% of the net score, MOC to MOO, neutral in sector and beta.
- **Variants and control:** (a) equal weights; (b) weights from 2012-2017 slopes, shrunk by half; (c) top 1,000 only; (d) keep a position overnight only if the day book (CF35) doesn't want the opposite. Control: signals shuffled across names within sector.
- **Expected:** 6-9 bp gross against 2.7. The lever is netting plus a hurdle.
- **Data:** have.
- **Priority:** A.

#### CF35 · The day book
- **Story:** the same from MOO to MOC, where one auction order can turn a night position into a day position.
- **From:** FL23's day leg (2.5, t 3.4), FL26 after an up day (8.3), LL72, CF1, FL61's day leg, FL59 (-11.8), FL78 (4.7), FL37 (39). FL26 was checked on 2022-23 already, so this is judged with and without it.
- **Rule:** decided at 09:25, top and bottom 5%, MOO to MOC, neutral in sector and beta.
- **Variants and control:** as CF34, plus one version that holds both books and trades only the differences.
- **Expected:** 7-12 against 2.5-4.8.
- **Data:** have.
- **Priority:** A.

#### CF36 · One score for the last half hour
- **Story:** the last half hour has the lowest spread of the day and the most scheduled flow. FL7's t of 22 shows the pattern is real; 2.5 bp can't pay for a spread.
- **From:** FL7 last half hour (2.5, t 22.5, cost 6.1), FL17 (1.2), FL2 whole basket (7.1, t 3.5, cost 7.0), TS78 (1.0), FL75 (0.5), FL9 on index days (1.7).
- **Rule:** at 15:30 net score; ranks 1-500 only (half-spread 1-2); in by a limit at mid for 5 minutes, then market; out MOC. Trade where the expected move is over twice the modelled cost.
- **Variants and control:** (a) main; (b) days with a scheduled close only (expiry, month end, index dates), since FL7's mechanism is repeated institutional closing trades; (c) positions the night book wants anyway, entered at 15:30 instead of the close. Control: the 13:00 half hour's own periodicity.
- **Expected:** 5-6 against 3.5 in (a); in (c) the cost is only the difference between a spread and an auction.
- **Data:** have.
- **Priority:** B; (c) is the best part.

#### CF37 · Use small edges to time trades we make anyway
- **Story:** an edge under its cost is still worth having when the trade is made for another reason.
- **From:** the edges that are clear but smaller than their cost, above all FL7, LL55 and LL63.
- **Rule:** the daily strategies' orders are given. For each, choose between MOO, 10:30, 15:30 and MOC by the sign of the net small-edge score. Measured in bp against always trading at MOC.
- **Variants and control:** (a) close against next open; (b) four times; (c) split 50/50 unless the score is strong. Control: random choice.
- **Expected:** 1.5-3 bp per dollar traded, at no extra cost, on every dollar.
- **Data:** have (order lists of a daily strategy on 2012-2021 only).
- **Priority:** A. The least risky use of round 3.

#### CF38 · Limit-on-close orders only where forced volume is due
- **Story:** resting auction orders earn when the other side has no choice. On ordinary days they catch news.
- **From:** FL12, 2 sigma: 18.4 (t 1.9), median day 5.5; FL43 on Russell day 22.6-29.0 (t 2.2-3.9); FL95. **Against it:** FL12's own event-day version made less, 7.9 (t 0.9). That used a few calendar flags for every name alike; here the expectation is per name. If this fails too, drop the idea.
- **Rule:** build expected auction volume without prices: a regression of the log auction surprise on calendar and event flags (expiry, index dates, S&P changes, share updates, deal completions, ex-date eve, month end, MSCI, vest days, yesterday's surprise). In the top 5% by expectation: buy and sell limits at 1.5 and 2.5 sigma of the usual print gap from the 15:45 price; out MOO and next MOC.
- **Variants and control:** (a) main; (b) by event type; (c) with a cap of 1% of the print. Control: the bottom half by expectation, same distances.
- **Expected:** 15-25 bp a fill, cost 2.5; about 10 fills a day on event days.
- **Lever:** fewer, forced counterparties. The reason predates the table.
- **Data:** have.
- **Priority:** A, with the doubt above.

#### CF39 · Heavy and late opening auctions, held to the close
- **Story:** a giant or late opening print is an order that found no other side.
- **From:** TS28: following a 4x auction loses 7.4 to 10:30 and 7.9 to the close (t -4.8, -4.0). FL30: 5 minutes late 44.0 (t 3.9, cost 17), auction over 3x 27.4 (t 4.0). TS28's lasted to the close and FL30's grew from 12.6 at 10 minutes to 16.9 at 60, while most of the cost was a spread paid just after the open.
- **Rule:** ranks 1-1000, opening auction over 4x its norm and a gap over 1 unit, no own news. Against the gap: a limit at the opening print from 09:35 to 10:00, out MOC. Hedge: sector, once filled.
- **Variants and control:** (a) limit; (b) market at 10:00, when spreads have halved; (c) late opens only; (d) both conditions. Control: heavy auction with news.
- **Expected:** 12-20 against 6-8. Limits suffer adverse selection (F118), so (b) is the honest benchmark.
- **Data:** have.
- **Priority:** B.

#### CF40 · Yearly share updates on Russell's date
- **Story:** in June every Russell member's share count and float is reset at once. Companies that bought back stock are sold, those that issued are bought.
- **From:** FL45 in June: 109.1 (t 3.8, ten of ten years) but measured at the June expiry, one week before the Russell close; other quarters 5 bp or so.
- **Rule:** change in shares since last June from filings public by May. Trade = change x index ownership over volume. MOC 5 sessions before the last Friday of June, out at its MOC; then the reverse for 5 sessions.
- **Variants and control:** (a) to the Russell close; (b) to the expiry close as before; (c) reversal; (d) banded by the 2000's higher ownership. Control: the same score in the last week of May.
- **Expected:** 60-100 bp, 10 dates. More dates only from the other three quarters and from earlier years: propose 2005-2011 as an extra sample if the owner allows it.
- **Data:** have.
- **Priority:** B.

#### CF41 · Month-end reversal across asset classes
- **Story:** funds that rebalance to fixed weights sell what won. If the effect is real it isn't only stocks against long bonds.
- **From:** FL52's reversal over the first 2 sessions of the month: 40.8 (t 3.0, 60 dates), while the month-end pressure it should reverse was absent (-0.4).
- **Rule:** SPY, IWM, TLT, LQD, HYG, GLD, IYR ranked by month-to-date return over volatility, 4 sessions before month end. (a) Pressure: sell the top two, buy the bottom two from then to the last MOC. (b) Reversal: the opposite for 2 sessions.
- **Variants and control:** (a); (b); (c) night and day legs apart. Control: the same at mid-month.
- **Expected:** 10-20 bp, cost 2.6, 120 dates. If (a) is zero again, treat (b) as unexplained.
- **Data:** have.
- **Priority:** B.

#### CF42 · Month-end bond buying, by how much the index lengthens
- **Story:** index funds buy long bonds at month end in proportion to what was issued.
- **From:** FL55: refunding months 13.8 (t 3.3), others 0.0. A subset I found in the table; the size of the extension is its cause and needs no subset.
- **Rule:** new 10- to 30-year supply settled this month over the amount outstanding. TLT long 13:00 to 15:00 on the last session, weight by that number.
- **Variants and control:** (a) weighted; (b) LQD by corporate issues; (c) shorter TLT position from 15:00. Control: 2- to 7-year supply.
- **Expected:** 5-14 bp, cost 1.6, 12 dates a year. Shares its data with CF19.
- **Data:** Treasury file, free.
- **Priority:** B.

#### CF43 · Expiry week as an ETF pair, open to close
- **Story:** dealers' hedges for expiring index options are bought back during the day.
- **From:** FL78: 4.7 open to close (t 3.7), all from large caps (8.5), 0.3 on other days. Hundreds of names for one bet.
- **Rule:** Monday to Thursday of the monthly expiry week: SPY long, IWM short, MOO to MOC.
- **Variants and control:** (a) pair; (b) SPY alone; (c) quarterly expiries; (d) weight by VIX. Control: the week after.
- **Expected:** 5-8 against 2.4-3; 48 days a year.
- **Data:** have.
- **Priority:** B. With options data it gets a real driver (CF53).

#### CF44 · December's losers: sold in the morning, back by the close
- **Story:** tax sales are entered in the morning. The bounce is spread over the day long before the year turns.
- **From:** FL58: nights of the last 10 sessions lost 8.9 (t -2.0), yet holding from 6 sessions before the end into January gained 248 (t 2.0), of which about 100 came after the last close. If both hold, December's part must sit in the days.
- **Rule:** losers as in FL58, last 10 sessions of December: long MOO to MOC every day.
- **Variants and control:** (a) main; (b) from 10:30; (c) only names over 30% down. Control: November's last 10 sessions.
- **Expected:** 15-30 bp a day against 5, about 95 dates instead of 9.
- **Lever:** the profitable leg only, on ten times the dates. The leg follows by arithmetic from the table, so it isn't independent evidence.
- **Data:** have.
- **Priority:** B.

#### CF45 · Buying the dent at 16:05
- **Story:** after a giant auction many desks still have shares to place. On such days after-hours volume is 11% of the day's, against 1.7% normally, so there is somebody to trade with.
- **From:** FL95 and FL43 enter at the next open. Whatever comes back overnight isn't in their results.
- **Rule:** event days with a published date (Russell, MSCI, S&P changes, quarterly expiry). From 16:02 to 17:30 a limit at the auction price, against the 15:50-to-close move; out MOO.
- **Variants and control:** (a) main; (b) limit half a sigma better; (c) out at 10:30. Control: event days, names with normal auctions.
- **Expected:** 10-20 bp on the night. Fills are uncertain: count trades through the limit. For unlisted spikes this is only FL95 with another entry, so it can't be confirmed on 2022-23.
- **Data:** have the bars; the engine must learn after-hours fills.
- **Priority:** B.

---

# C. Features and data

## C1. Features to build from what we hold

| Feature | Built from | Known | Serves |
|---|---|---|---|
| **Vest calendar** per firm, with a repeat score | Form 4 code F | a year ahead | CF5; a filter for every insider-sale rule |
| **Expected auction volume** and its surprise | calendar and event flags, past auctions | 15:30; surprise at 16:01 | CF22, CF23, CF38, CF45 |
| **Displayed gap** less true gap | open, dividend, split factor | at the open | CF2, CF3, CF33, and a cleaner "gap" for every opening rule |
| **Holder's exit state** (selling, share left, finished) | Forms 4, 13D/G, 424B7 | acceptance | CF7, CF8, CF9 |
| **Offer price table** of follow-ons | 424B covers on disk | acceptance | CF10 |
| **Index changes 400, 600, 100** | news bodies | publication | CF24, and a truth set for FL95 |
| **Who is the marginal holder** (index, mutual fund, hedge fund, household) | 13F with Form ADV classes, sub-penny flow | 45-day lag | CF13, CF16 |
| **Cash about to reach each manager** | 13F x dividends and cash deals | pay date | CF14, CF15 |
| **Crowd's entry date and gain** | volume, retail flow, one year back | daily | CF17 |
| **After-hours fills in the engine** | minute bars to 20:00 | - | CF45, EDGAR-evening rules |

## C2. Theses that need data we don't have

#### CF46 · Join the published imbalance, then fade the print
- **Story:** from 15:50 the exchange tells everybody what is missing. A very large one-sided imbalance moves the price into the close and leaves the dent we measured.
- **From:** FL95 (known only after the close) and FL9 (guessing from the price jump: 0.4, cost 8.9).
- **Rule:** first message: imbalance over 30% of the usual auction. With it from 15:51 to MOC; an opposite limit-on-close or offsetting order; out MOO.
- **Variants and control:** (a) join; (b) provide; (c) imbalance that flips by 15:58. Control: balanced auctions of the same size.
- **Expected:** join 5-10 against 5; provide 15-25 against 2.5, 50 or more names a day.
- **Data:** to buy (table below). **Priority:** A among purchases.

#### CF47 · The opening imbalance before the bell
- **Story:** the 09:28 imbalance says whether a gap is an order or an opinion.
- **From:** TS28, FL30 (late opens 44.0).
- **Rule:** gap over 1 unit, no news, imbalance in the gap's direction over 2x normal: limit-on-open against it where still accepted; out 10:30 and MOC.
- **Variants and control:** (a) main; (b) gap with an opposite imbalance: follow. Control: gap without imbalance.
- **Expected:** 15-25 against 5-7.
- **Data:** the same feed. **Priority:** B.

#### CF48 · Spin-offs dumped by the parent's holders
- **Story:** index funds and large-cap managers receive a small company they can't hold and sell it in the first days.
- **From:** new; not testable today because a new listing is a member only after a year.
- **Rule:** 125 spin-offs in 2012-2021. Short the first MOO to the third MOC; long from the tenth session for 20. Size by the share of the parent held by index funds.
- **Variants and control:** (a), (b); parents outside the S&P 500 as control.
- **Expected:** 100 bp and more, 12 a year.
- **Data:** minute bars and trade features of new listings (table). **Priority:** B.

#### CF49 · New listings: lock-up, support level, first index purchase
- **Story:** the three best-dated supply and demand events of a stock's life all fall in the year we exclude.
- **From:** FL65, never testable; CF10 for the support level.
- **Rule:** 932 IPOs. (a) Short MOC 3 sessions before the lock-up ends to 1 after; (b) a break under the IPO price in the first 30 days, short to MOC; (c) long 5 sessions into the quarterly Russell or fast S&P entry.
- **Variants and control:** as listed; control: the same day counts plus 20 sessions.
- **Expected:** 50-150 bp; borrow is dear, so show long-only versions.
- **Data:** as CF48. **Priority:** B.

#### CF50 · Leveraged funds' exact closing demand
- **Story:** the trade is assets x L(L-1) x the day's return. We used dollar volume as a stand-in.
- **From:** TS2 (4.1, t 3.8), FL2 whole basket (7.1, t 3.5); the version sorted by estimated pressure found nothing (-0.5), which may be the stand-in's fault.
- **Rule:** demand over the last half hour's volume, by index and by member; top tenth, 15:30 to MOC; reverse to MOO.
- **Variants and control:** (a) ETFs; (b) members; (c) reversal. Control: funds with L of 1.
- **Expected:** 8-12 against 3-7.
- **Data:** ETF shares outstanding, from April 2017. **Priority:** B.

#### CF51 · Baskets bought by yesterday's creations
- **Story:** new fund shares mean a dealer bought the basket today or hedged it and will tidy up tomorrow. In small sectors that moves the least liquid members.
- **From:** LL106 (members that lag the ETF's flow, 1.9, t 4.1) saw the flow without knowing whether shares were created.
- **Rule:** net creations over 2% of fund assets, times member weight over volume. Against the top tenth from MOO after publication, 3 sessions.
- **Variants and control:** (a) fade; (b) follow for the first session. Control: heavy fund trading with no creation.
- **Expected:** 8-15 against 5.
- **Data:** shares outstanding and constituents. **Priority:** B.

#### CF52 · Active ETFs that publish their trades every evening
- **Story:** a transparent fund that builds or cuts a position over several days shows the first day's trade that night.
- **From:** new. In 2020-21 a few such funds held over 10% of some companies.
- **Rule:** change in shares held, after fund flow, over 20% of the stock's volume. With it from MOO, 2 sessions; against it once it stops.
- **Variants and control:** (a), (b); control: changes explained by fund flow alone.
- **Expected:** 15-30 bp, concentrated in 2020-21.
- **Data:** daily constituents from April 2017. **Priority:** C.

#### CF53 · Hedges that disappear at expiry
- **Story:** when options expire, the stock held against them is no longer needed. Its size and side can be computed the evening before.
- **From:** FL77 (pinned stocks after expiry 31.1, t 2.5), FL78 (4.7), FL76 (pinning without open interest: zero).
- **Rule:** per name, delta of expiring open interest on Thursday's close over volume. Friday 14:00 to MOC and Monday's MOO to MOC in the direction of the unwinding.
- **Variants and control:** (a) Friday; (b) Monday; (c) pins only where open interest at the strike is over a day's volume. Control: the same names in weeks with little expiring.
- **Expected:** 10-20 against 5-8 in the top tenth, 12 monthly dates a year plus weeklies.
- **Data:** end-of-day open interest by strike. **Priority:** A among purchases if options are bought for other reasons too.

## C3. What to acquire, in order

Start dates and prices are from vendors' public pages on 2026-12-22, except where marked as my estimate. Nothing was downloaded.

| # | Data | Source | From | Smallest useful extract | Serves |
|---|---|---|---|---|---|
| 1 | **Treasury auction calendar, sizes, settlement** | TreasuryDirect | decades | all of it, under 1 MB, free | CF19, CF20, CF42 |
| 2 | **Minute bars and trade features for new listings' first year** and about 100 more ETFs (S&P 400/600, leveraged, 7-10 year Treasuries, active) | the Massive subscription we have | 2004 | about 1,450 listings x 252 sessions; my estimate 3-5 GB of features | CF48, CF49, CF50 |
| 3 | **Closing and opening imbalance messages** | NYSE historical "TAQ Order Imbalances": NYSE from May 2008, American from December 2008, Arca from January 2012 (price not shown on the page). Nasdaq through Databento's TotalView, from May 2018, charged by use | 2008 / 2018 | first, last and one-a-minute message per name and auction for the top 2,000; my estimate under 5 GB after reduction | CF46, CF47, CF23, CF38 |
| 4 | **ETF shares outstanding, flows and daily constituents** | ETF Global through Massive, from $99 a month per data type | April 2017 | flows for US equity ETFs (tiny); constituents for about 150 funds, my estimate 2-3 GB | CF50, CF51, CF52, CF29 |
| 5 | **Option open interest by strike, end of day** | Cboe DataShop end-of-day quotes with open interest (January 2012 on); other vendors from 2007-2010. Massive's option files have minute bars from June 2014 and quotes from March 2022, and I found no open-interest file | 2012 | one row per contract and day for the 500 most traded underlyings, within 20% of the price and 60 days of expiry; reduced to about 30 numbers per name and day, my estimate under 5 GB | CF53, CF43, pinning |
| 6 | **Fund holdings before 2019** (forms N-Q and N-CSR of about 60 index funds) | EDGAR | 2004 | about 3,500 filings, free, but unstructured | CF24's check, CF29, true membership of the 400, 600 and Russell |

Items 1, 2 and 6 cost only work. **Of what must be bought, I would take the imbalance messages first:** they turn the strongest result of my round-3 batch from something seen after the close into something tradable in it, and NYSE's cover the whole research window. ETF Global's April 2017 start leaves less than five years of learning data.

---

## Summary table

| id | title | part | priority | data | expected bp / cost | parent |
|---|---|---|---|---|---|---|
| CF1 | High yielders lose by day | A | A | have | 3-6 / 2.5-4.8 | FL61, FL59 |
| CF2 | The lowered open | A | A | have | 25-50 / 5 | FL61, FL37 |
| CF3 | ETFs on their ex-dates | A | A | have | 2-5 a leg / 2-2.5 | FL61 |
| CF4 | Shorts step aside for the dividend | A | B | have | 10-15 / 5 | FL61 |
| CF5 | Vest day | A | A | have | 8-20 / 5 | new |
| CF6 | Shares handed to fund investors | A | A | have | 30-60 / 8-15 | new |
| CF7 | Large holder working an exit | A | B | have | 25-50 / 8-15 | EV117 |
| CF8 | The overhang is gone | A | A | have | 30-60 / 7 | EV31 |
| CF9 | The sponsor's next block | A | B | build | 40-80 / 6 | FL65 |
| CF10 | Under the offer price | A | A | build | 60-100 / 15-18 | EV31 |
| CF11 | The convertible's hedge day | A | A | have | 30-80 / 5-6 | new |
| CF12 | The bank in an accelerated buyback | A | B | build | 8-12 / 9 | FL62 |
| CF13 | Flow-back after stock deals | A | A | have, extend | 80-120 / 6 | FL49 |
| CF14 | Takeover cash reinvested | A | B | have | 15-30 / 5 | new |
| CF15 | Dividend cash into other holdings | A | B | have | 3-6 / 2.7 | FL59, FL60 |
| CF16 | Who sells the morning after | A | B | have | 8-15 / 6-10 | F25 |
| CF17 | The one-year mark | A | A | have | 8-15 / 5 | new |
| CF18 | Winners sold in January | A | C | have | 40-80 / 6 | FL58 |
| CF19 | The 13:00 bond auction | A | A | free | 4-10 / 2 | FL55 |
| CF20 | Settlement drains | A | C | free | 5-10 / 2.5 | FL53 |
| CF21 | Giant ETF closing auctions | A | B | have | 3-6 / 2-4 | FL95 |
| CF22 | Two giant auctions in a row | A | C | have | 5-20 / 5 | FL95 |
| CF23 | Late weakness and the auction's size | A | A | have | 6-10 / 5-7 | FL63, TS90 |
| CF24 | S&P 400/600, Nasdaq-100 changes | A | A | build | 40-80 / 9 | FL40, FL96 |
| CF25 | The margin clock | A | A | have | 40-70 / 17-20 | TS60 |
| CF26 | Shares called back for the vote | A | B | build | 20-40 / 6 | new |
| CF27 | Resale registrations effective | A | B | have | 80-150 / 15-30 | EV96 |
| CF28 | The close-out clock | A | B | have | 10-20 / 5 | FL70 |
| CF29 | Sector funds cut their largest | A | C | have | 5-10 / 6 | FL46 |
| CF30 | After a self-tender ends | A | C | build | 40-80 / 6 | EV104 |
| CF31 | Moving exchange | A | C | have | 10-20 / 3 | new |
| CF32 | A fund that closes | A | C | build | 30-50 / 7 | F74 |
| CF33 | Ex-day, turned at the open | B | A | have | 15-25 / 5 | FL61 |
| CF34 | The night book | B | A | have | 6-9 / 2.7 | ten small edges |
| CF35 | The day book | B | A | have | 7-12 / 2.5-4.8 | seven small edges |
| CF36 | Last half hour, one score | B | B | have | 5-6 / 3.5 | FL7, FL2 |
| CF37 | Timing trades made anyway | B | A | have | 1.5-3 / 0 | FL7, LL55, LL63 |
| CF38 | Limit-on-close where volume is due | B | A | have | 15-25 / 2.5 | FL12, FL43 |
| CF39 | Heavy, late opens to the close | B | B | have | 12-20 / 6-8 | FL30, TS28 |
| CF40 | Russell's yearly share update | B | B | have | 60-100 / 3 | FL45 |
| CF41 | Month-end reversal, all assets | B | B | have | 10-20 / 2.6 | FL52 |
| CF42 | Bond buying by index extension | B | B | free | 5-14 / 1.6 | FL55 |
| CF43 | Expiry week as an ETF pair | B | B | have | 5-8 / 2.4-3 | FL78 |
| CF44 | December losers by day | B | B | have | 15-30 / 5 | FL58 |
| CF45 | The dent at 16:05 | B | B | engine | 10-20 / 5 | FL95, FL43 |
| CF46 | Join and fade the imbalance | C | A | buy | 5-25 / 2.5-5 | FL95, FL9 |
| CF47 | The opening imbalance | C | B | buy | 15-25 / 5-7 | TS28, FL30 |
| CF48 | Spin-offs dumped | C | B | build | 100 / 6 | new |
| CF49 | New listings' dated events | C | B | build | 50-150 / 10-20 | FL65 |
| CF50 | Exact leveraged-fund demand | C | B | buy | 8-12 / 3-7 | TS2, FL2 |
| CF51 | Baskets of new creations | C | B | buy | 8-15 / 5 | LL106 |
| CF52 | Active ETFs' published trades | C | C | buy | 15-30 / 6 | new |
| CF53 | Hedges that vanish at expiry | C | A | buy | 10-20 / 5-8 | FL77, FL78 |

## The ten I would test first

1. **CF1**, high yielders by day: it decides what FL59 and FL61 mean.
2. **CF5**, vest day: many dates, a forced seller, a calendar nobody publishes.
3. **CF23**, late weakness and the auction's size: explains two results with opposite signs.
4. **CF24**, index changes from text: several hundred events in place of 69.
5. **CF10**, under the offer price: gives the all-day fall of offerings its level.
6. **CF17**, the one-year mark: 11,900 events and a sharp placebo.
7. **CF34 with CF35**, the night and day books: the way to use the small edges.
8. **CF38**, limit-on-close where volume is due.
9. **CF11**, the convertible's hedge day.
10. **CF19**, the 13:00 bond auction: free data, cheap to trade.

## Doubts about round-3 results

- **FL59 and FL61 have no ordinary-day control for the same names** (CF1). Their controls are low-yield names, which may differ on any day. Until it is run, the day losses can't be put down to dividends.
- **Market-on-open trades and their hedge aren't simultaneous.** In `r3.py` the hedge of a `moo` leg is the ETF's own opening print (09:30), while an NYSE stock may open minutes later. When the market moves in between, the hedged return is off. This should average out, and it doesn't touch FL30, TS28 or limit-on-open trades, which are hedged from the print on. It matters for rules that enter at the open on days when many stocks open late.
- **FL45's June result uses the expiry Friday,** not the Russell date a week later (CF40).
- **FL49's deal sample nearly ends in 2019** (16 deals in 2020-21), and its second half made more (113.0 against 41.6).
- **FL70 is a Nasdaq test:** NYSE's threshold list is missing after January 2015.
- **FL95 starts at the next open,** so it says nothing about the night after the auction.
- **FL58 has 9 year ends,** because holds that cross into 2022 are dropped.

## Sources

Efthymiou and Leledakis (2013), [MPRA 49770](https://mpra.ub.uni-muenchen.de/49770/1/MPRA_paper_49770.pdf) · Lou, Yan and Zhang (2013), [LSE](https://researchonline.lse.ac.uk/id/eprint/46329) · convertible arbitrage, [Journal of Banking and Finance 2012](https://ideas.repec.org/a/eee/jbfina/v36y2012i11p2884-2899.html) · Edmans and co-authors on vesting, [NBER 20476](https://www.nber.org/papers/w20476.pdf) · Guéant, Pu and Royer, [arXiv 1312.5617](https://www.arxiv.org/abs/1312.5617) · recalls before votes, [ECGI](https://www.ecgi.global/publications/working-papers/recall-of-duty-mutual-fund-securities-lending-and-proxy-voting) · data: [NYSE order imbalances](https://nyse.com/market-data/historical/taq-order-imbalances), [Databento Nasdaq](https://databento.com/docs/venues-and-datasets/xnas-itch), [ETF Global flows](https://massive.com/docs/rest/partners/etf-global/fundflows), [ETF Global constituents](https://massive.com/docs/rest/partners/etf-global/constituents.md), [Massive option minutes](https://massive.com/docs/flat-files/options/minute-aggregates.md), [Cboe end-of-day options](https://datashop.cboe.com/option-quotes-end-of-day-with-calcs).

Papers named without a link (Dubofsky 1992; Hartzmark and Solomon 2019; Gompers and Lerner 1998; Constantinides 1984; Reese 1998; Aggarwal, Saffi and Sturgess 2015) are cited from memory.
