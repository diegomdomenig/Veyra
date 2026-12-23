# ETFs: who trades the fund, and who the stocks behind it

*Pair etfs, 2026-12-22. Marks: [m] measured in the tables of 2012-2017, [c] counted for this talk (events, volumes and flows only, no return after an event), [g] guess. Counting scripts:
`data/research/intraday/r6/pairs/etfs/`.*

**What the talk found.** A cap-weighted sum of members *is* the fund, so prices of members say nothing new (LL65 0.8, LL102 0.6, LL16 0.9). What a sum of returns hides is *who* traded. Two facts carry the area:

1. **A block printed through the quote.** Dealers who print outside the national quote must sweep it at the same moment. Off-exchange blocks in funds with a sweep beside them move the fund with them in the same five minutes (HYG and LQD 0.58 sd, 28 equity
   funds 0.41), blocks without one not (-0.02 and -0.10) [c].
2. **Residents and visitors.** Sweeps in the 500 largest stocks, less what SPY's move explains, go on from morning to afternoon with a correlation of 0.65, and 0.22 into the next morning. The same for the index funds: 0.13 and 0.07 [c]. The night breaks the order.

**Few bets.** Ideas 3, 4, 5, 6 and 12 are *one* bet, the residents. Ideas 1 and 2 share nothing with them, nor with each other. An hour of SPY has 20-28 bp of noise: 3 bp needs some 400 independent hours for t = 2-3.

**Cost.** Median quoted spread, round trip, 2012-13 / 2016-17 [c]: SPY 0.7 / 0.4, DIA 0.8 / 0.6, IWM 1.1 / 0.8, TLT 1.0 / 0.8, LQD 1.2 / 0.8, GLD 0.9 / 0.8, HYG 1.1 / 1.1, QQQ 1.5 / 0.8, XLY 2.1 / 1.2, IYR 1.6 / 1.3, XLV 2.4 / 1.4, XLE 1.4 / 1.5, SMH 2.9 / 1.4, XLI 2.5 / 1.6,
XLP 2.7 / 1.9, XLU 2.7 / 2.0, KRE 3.5 / 2.0. An auction costs 1.2 a side, so leaving SPY, HYG, LQD or TLT at the market at 15:58 is cheaper than the close.

**Shared definitions (one module).**
- *Unit*: the standard deviation of the same instrument's move over the same clock window in the previous 60 sessions.
- *Resident flow* e(h), per half hour: sum over ranks 1-500 of (`iso_buy_vol` - `iso_sell_vol`) x `vwap`; z against the same half hour of the previous 60 sessions; less b x z of SPY's move in the same half hour, b fitted on those 60 sessions. *E(a, b)*: the sum of e over the half hours from a to b,
  over its own 60-session deviation. *Fund flow* S: the same with all signed volume of SPY, QQQ and IWM.
- *Block event*: in one five-minute bucket, 09:45 or later, `block_trf_vol` over 5% of the fund's 20-day volume; |block buys - block sells| over 80% of both; `qct_vol` under 20% of it. *Swept*: `iso_buy_vol` + `iso_sell_vol` at least 80% of `block_trf_vol`.

---

## ET-01 · Printed through the quote

- **Story.** A client sells $50m of a corporate bond fund by telephone and wants it done now. The dealer buys below the bid, and the rules make him sweep the bid as he prints (the intermarket-sweep exemption of Regulation NMS, from memory: check it before the test). He can't hedge in seconds: the bonds inside trade by telephone too. His unwinding falls into the next hour. The client pays. It isn't arbitraged at our speed
  because the hurry is the dealer's inventory, not a price error. The sign of the hour after is open: block sales in stocks go on falling (TS71, bought: -1.0, t -3.7), sweeps come back (TS70 -0.7, t -8.1). In *equity* funds he sold futures in the same second: there the dent should come back.
- **Rule.** HYG and LQD, swept block events known at the end of buckets up to 15:00. With the block's side, at the market one minute later. Hedge: LQD with TLT, HYG with SPY, 60-session beta of five-minute moves. Out at the market after 60 minutes, or after 120 where the block exceeds the fund's normal volume of the next hour; latest 15:55.
  One position per fund; a second event on the same side adds half and restarts the clock, on the other side closes.
- **Controls.** (i) the same blocks *not* swept (831 events, own move at the time -0.02 sd); (ii) sweeps over 3% of a day *without* a block (195 buckets): if they pay as much it is sweeps, not dealers; (iii) equity funds, swept, *against* the block (2,326 events). **Killed if** under 2 bp gross, or not above (i) by 1.5. If both arms go on, it is information
  and the story is wrong; if both come back, the bond arm is dead.
- **Variants.** Main; only blocks over the next hour's normal volume (237 events); blocks after 15:00 held to 10:30 (180 events), because after 15:00 the bond desks have gone and he carries it overnight.
- **Arithmetic.** 2.5 [g], 4 for the large ones [g], at 1.0-1.2 for the fund and 0.3-0.7 for the hedge. The block's own five minutes are worth about 1.4 bp and are gone. Counted: 1,109 events on 677 days, 929 before 15:00, 150 a year, half of them buys, in every year between 146 and 228. Noise some 10 bp a trade [g]: 1 bp shows at t = 3.
  So the test is sharp, the margin thin. Capacity: millions.
- **Data.** Have (`trade_buckets`).
- **Nearest.** FL72 (blocks in stocks, -1.2), TS71 (2.6), TS70 (sweeps come back). New: blocks split by whether they broke the quote; funds whose basket trades by telephone; opposite signs from one mechanism.

## ET-02 · Bond deals of the day

- **Story.** A company that sells bonds files its preliminary prospectus supplement at breakfast and the term sheet in the evening. Buyers sell old bonds to make room, underwriters clear their books. Price comes second for all of them. Every bond desk knows the calendar; people who trade LQD by its chart don't.
- **Rule.** Monday to Thursday. At 10:05 count the supplements (424B2, 424B3, 424B5) accepted 06:00-10:00 by filers who have filed a term sheet (FWP) the same day as a supplement at least once before (look back to 2010); filers with over 40 filings of one form in the *previous* 12 months are out (note programmes). Four or more: short LQD, long TLT at beta, 10:06, out 12:55.
- **Controls.** Days with none, matched on SPY's volume 09:30-10:00 (issuers choose quiet days: SPY's volume is 0.2-0.4 sd low all day) [c]; HYG instead of LQD (such deals are private and not in the filings). **Killed if** under 1.5 above the matched days, or HYG does the same.
- **Variants.** Main; two or more; turned round at 13:00, out 15:00.
- **Arithmetic.** 3 [g] at 1.0 + 0.4. With the filter as written: 2,092 supplements, 80% with a term sheet the same day; Monday to Thursday 183 days with four or more, 30 a year and rising (18, 16, 27, 32, 46, 44), 496 with two or more [c]. LQD's volume stands 0.10-0.21 sd above normal until 12:30 on those days and not after 13:00; TLT shows no trace of hedgers [c], so no trade in rates. Noise 10-12 bp: standard error 0.8, t = 3 or more in six years if 3 is true. (LQD's volume was measured with the older list, 143 days.)
- **Data.** Have (EDGAR table of filings). **Nearest.** EV97 (equity offerings in the session), CF19, FL55. No taken idea uses the bond calendar.

## ET-03 · The bell stops him

- **Story.** Somebody sweeps stocks all afternoon because his order must end today. Those who took the other side hold it overnight at a discount. At 16:00 he stops. Liquidity suppliers are paid by the hurried seller. The effect (weak close, strong night) is known; that it belongs to the *members'* flow isn't.
- **Rule.** SPY's move 13:30-15:30 below -0.75 unit and E(13:30, 15:30) below -0.8, both known at 15:30; order sent at 15:46. Buy SPY and IWM in the closing auction, out in the opening auction. No hedge.
- **Controls.** The same fall without resident selling; the same fall with *household* selling (retail flow instead of sweeps); every night. **Killed if** not above the fall without him.
- **Variants.** Main; wider: move below -0.5 and E below -0.5; out 10:30 at the market.
- **Arithmetic.** 9-10 of which 3.9 is the ordinary night [m]: 5 net of it [g], at 2.4. FL20 with the fund's own flow: 10.1, t 3.0, 566 trades, 6 of 6 years [m]. **Fewer events than we said in the talk:** 233 such falls in five and a half years, 76 with the resident, 14 a year (2012 to 2017: 3, 16, 12, 15, 18, 12); the wider form 124, 23 a year [c].
  Two funds, one bet. A night has some 45-50 bp of noise: standard error 5.5 on 76 nights. **This rule alone can't be decided, neither in six years nor in ten.** See "How to judge the residents". Large capacity.
- **Data.** Have. **Nearest.** FL20, TS3, FH-12. New: the seller is seen in 500 stocks, not in the fund, whose own flow is gone in two hours.

## ET-04 · He stops before the bell

- **Story.** As ET-03, inside the day: the pressure part of a move comes back when the sweeping ends, whoever was right about the news.
- **Rule.** Half hours from 11:30. The three before: sweep flow of the 500 stocks, z *without* taking out SPY's move, of one sign, each beyond 0.4, together beyond 2.5, SPY's move with them beyond 1.5 units (sum of three z). The current one: z under 0.1 on that side. At its end, against the move, SPY at the market; out after 90 minutes, latest 15:55. Once a day.
- **Controls.** The same three half hours and the flow *goes on* (z over 0.7): 414 cases. **Killed if** that one pays within 2 bp of the main rule, or main under 2.
- **Variants.** Main; IWM; only after falls.
- **Arithmetic.** 3-4 [g] at 0.5. 254 events on 243 days with entry up to 15:00, 45 a year [c]. With the price-adjusted e only 22 events would be left: here the price is *meant* to have moved with him. Noise 30 bp: standard error 1.9, t about 1.5-2. Large capacity.
- **Data.** Have. **Nearest.** AF-01, AF-07 (volume of one name or fund), TS22. New: the sign comes from 500 tapes.

## ET-05 · The gap has a judge

- **Story.** The night's gap is made by few people in futures. By noon we see if owners of stocks sweep with it or against it.
- **Rule.** 12:00: |SPY's gap| over 0.5 of a normal night and |E(10:00, 12:00)| over 0.5. SPY in the sign of E, out 15:58 at the market.
- **Controls.** This is "follow E on gap days", so report all four cells (gap up or down, flow with or against). The *opposed* cells must pay at least as well as the agreeing ones, otherwise it is the gap (TS5) or the trend. To beat: SPY's own move to 12:00 beyond 2 deviations, followed (LL103's control: 11.2, t 2.4, 105 trades [m]), and E on days without a gap.
  **Killed if** the opposed cells are under 2.
- **Variants.** Main; E alone, outer fifth, any gap.
- **Arithmetic.** 3 [g] at 0.5. 704 gap days, 311 agreeing, 102 opposed (5 in 2012) with sweeps [c]: 75 a year. Noise 45 bp: standard error 2.2 for all, 4.5 for the opposed cells that decide. Say it openly: in six years this proves little. Its sign is the weakest: flow the price ignores was met by a patient seller.
- **Data.** Have. **Nearest.** FL29, TS37, TS5, LL103.

## ET-06 · Sold, not hedged

- **Story.** Frightened holders first short the fund, then decide. A fall with fund selling and quiet stocks is a hedge; a fall with stock selling and a quiet fund is a decision, and large orders have hours to run.
- **Rule.** Half hours 10:00-15:00. SPY's move beyond 1 unit, members' non-retail signed flow beyond 1 on the same side, fund flow S under 0.3 on that side (z, not price-adjusted). With the move, SPY, 90 minutes, latest 15:55. Once a day.
- **Controls.** Both beyond 1 (1,186 half hours); fund only (114: too few to trade, faded for the record). **Killed if** not 2 bp above "both".
- **Variants.** Main; falls only; to 15:58.
- **Arithmetic.** 2-3 [g] at 0.5. 455 half hours, at most 75 a year [c]. t about 2. **Data.** Have. **Nearest.** TS22 (adds both up), LL106 (fund flow followed: -0.5).

## ET-07 · What the auction left behind

- **Story.** Coupon auctions of the Treasury close at 13:00. After weak demand dealers own more than they wanted and hedge until bond futures settle at 15:00; after strong demand they are short.
- **Rule.** TLT's volume 13:00-13:05 over 3 times its 20-session mean for that bucket. With the bucket's move (if over 1 unit), from 13:06, out 14:58, at the market. No hedge.
- **Controls.** The same volume rule at 12:55 and 13:05-13:10 (75 and 72 cases); with the auction calendar (free, to be loaded) 10- and 30-year against 2- and 3-year auctions. **Killed if** under 3, or neighbours do the same.
- **Variants.** Main; over 2 times (212 cases, two thirds of them Wednesday and Thursday).
- **Arithmetic.** 5 [g] at 0.9. 119 cases, 20 a year [c]. Noise 25: t 2 at best. An event note.
- **Data.** Have. **Nearest.** CF19 (trades the calendar before and after, not the result), TR-13.

## ET-08 · Quiet distance

- **Story.** Distance made quietly is somebody's programme; variance without distance is a thin book. Our tables show both and average them away: a violent first hour comes back on both sides (TS9 -7.9, control +8.1), a two-deviation noon goes on (11.2), all days together 0.5 (TS6) [m].
- **Rule.** 12:00. SPY, TLT, GLD, HYG: |move since the last close| over 1 unit. Variance of five-minute moves since 09:30 over its 20-session mean for the same hours: under 0.8 (quiet): with the move, out 15:58; over 1.5 (loud): against it, out 15:00.
- **Controls.** The middle (0.8 to 1.5); TS6's plain trend; quiet and loud matched on the size of the move, because loud ones are larger (1.4-1.6 against 1.7-2.1 units) [c]. **Killed if** quiet less loud, both signed with the move, is under 4 bp.
- **Variants.** Main; 11:00.
- **Arithmetic.** 5 [g] at 0.5-1.2. Quiet: 554 trades on 433 days, loud: 469 on 329 [c], so some 100 and 85 a year in three separate assets. Noise 40 bp: t 2-2.5.
- **Changed in the check.** Move squared over variance ("efficiency") can't be used: large moves are efficient by construction. Of 1,041 moves over 1.25 units 809 sat in its top third and 6 in the bottom third with raised variance.
- **Data.** Have. **Nearest.** TS43 (stocks), TS24, CO-03, TR-13: overlaps with both, run as their filter.

## ET-09 · Buy the ward, not the patient

- **Story.** When several members collapse, a fund that holds the whole group is being sold. Its impact reaches the healthy members and the sector fund. The rebound of the fallers themselves (PF45, FT32) costs 14.
- **Rule.** First half hour from 10:30 in which three members of ranks 1-800 are down over 6% on the day *and* the fund's residual (beta x SPY, less the fallers' weight x move) is below -0.75 unit. Buy the fund, short SPY at beta, out 15:58. Skip if the residual is beyond 3 units.
- **Controls.** Same residual without three fallers; three fallers with healthy members unhurt. **Killed if** not 3 above the first.
- **Variants.** Main; 8%.
- **Arithmetic.** 3-4 [g] at 1.5-3 + 0.5. 486 fund-days on 379 days, 80 a year; 171 at 8% [c]. t under 2. The fallers weigh a median 0.9%: their own rebound gives the fund nothing, and the 38-73 bp of the parents were earned *against* this fund. TS11 (3.3, t 1.4) is the only support.
- **Data.** Have. **Nearest.** FT32, PF45, TS11.

## ET-10 · A jury of outsiders

- **Story.** Large stocks outside the S&P 500 don't get the index's orders. When SPY moves and they don't, a basket moved it.
- **Rule.** Every half hour 11:00-14:30: SPY's last 60 minutes over 28 bp; jury = average beta-adjusted move of companies over $5bn not in the index (public lists; 45 a day), less its usual relation to SPY, QQQ and MDY. Jury 8 bp or more behind: against SPY, 60 minutes, at the market.
- **Controls.** Jury ahead by 8 (378 windows); the same with 45 random *members*. **Killed if** under 2.
- **Variants.** Main; excess over 12.
- **Arithmetic.** 2 [g] at 0.5. 383 windows on 264 days before QQQ is taken out [c]. Two random halves of the jury correlate 0.47 (0.35 without mid and small caps): it isn't noise, but it may be a style. The return may sit in the jury, which is too dear.
- **Data.** Have. **Nearest.** LL92, FH-12, PF6.

## ET-11 · Adopted and orphaned sector moves

- **Story.** A sector move with a parent (bonds, oil, gold, size) goes on while the parent runs; one that nobody can explain comes back. FL51 fades all of them and gets zero.
- **Rule.** 13:00. Only funds that have both kinds: GDX, KRE, XLE, XOP, OIH, XRT, XBI. Residual to SPY since the open beyond 1 unit. TLT, USO, GLD, IWM less SPY (60 sessions, half-hour betas) explain under a quarter: against it; over half: with it. SPY hedge, out 15:55.
- **Main result: the difference of the two.** **Killed if** under 4 or if one side alone carries it.
- **Variants.** Main; without the size factor.
- **Arithmetic.** 2 a side [g] at 1.5-4 + 0.5: a test, a trade only in XLE and KRE. Beyond 1 unit 8,089 fund-days in 19 funds: 75% orphans, 9% adopted, nine tenths of these in the seven funds [c, one slope a year]. **Data.** Have. **Nearest.** FL51, LL65, LL90, LL93.

## ET-12 · The last half hour, with the owners (a filter)

- **Story.** The day's move goes on after 15:30 (TS2 4.8, FL1 3.7). If a parent order in the stocks must also end by 16:00, two forced traders push.
- **Rule.** CO-03 and TR-12's trade (SPY, QQQ, IWM, 15:30 to 15:58, day move over 0.5 unit), kept only if E(13:30, 15:30) is on its side.
- **Control.** The rest, matched on size of the move in three bins. **Killed if** the difference is under 2.
- **Arithmetic.** 4 against 2 [g] at 0.4-0.8. 444 days with, 224 neutral, 93 against (27 of them in 2017) [c]; the days with it are larger (1.30 against about 1.0 units). One run, no more. **Data.** Have. **Nearest.** TS2, FL1.

## ET-13 · Dear funds replaced (lever)

- XLF's one cent is 4-6 bp. Use its five largest members (about 2.4) for every sector trade and hedge; KRE for KBE (2.0 against 2.5), XHB for ITB (2.8 against 3.4). **Rule:** cheapest instrument whose half-hour moves correlate over 0.95 with the fund over 60 sessions. **Control:** tracking noise under a fifth of the trade's own. Saves 0.5-2 bp a trade, earns nothing
  by itself. **Data.** Have. **Nearest.** PF16.

## ET-14 · One index position, many clocks (capital rule)

- SPY's own effects change sign: opening to 10:30 against the pre-market move (PF43 8.0), last half hour with the day (3-5), night after a sold close (10.1) [m]. **Rule:** one position in SPY, each accepted rule adds its weight, only the *change* is traded; a late long that ET-03 wants overnight isn't sold at 15:58. **Control:** the rules run apart. Saves about 1 bp on
  each pair that meets. **Data.** Have. **Nearest.** CF37.

---

## How to judge the residents (3, 4, 5, 6 together)

None of the four can reach t = 3 alone if its own forecast is true (standard errors 5.5, 1.9, 2.2 and about 1.4 bp). So one joint test, fixed now: every trade of the four main rules divided by the usual noise of its holding period, netted per day, one series. **Pooled t under 1.5 on 2012-2017: all four are out, and ET-12 with them.** A single one that looks good is then luck.
Only ET-01 and ET-02 can be decided each on its own.

---

## For the neighbours

- **Flow, micro:** FL72 and TS71 hold 70,690 to 312,127 block trades in stocks, unsplit. Split them by `iso` volume over `block_trf_vol`: printed through the quote or inside it. In funds the second kind has no sign at all.
- **Continuation (CO-02):** the Fed's hour is visible in TLT: 5.3% of the morning's volume at 11:00-11:05 in 2012, 4.4 and 4.1 in 2013 and 2014, 3.5-3.7 from 2015.

## Rejected

- **Rotation confirms the trend:** LL103's own main form made 3.0 / t 0.6; the 11.2 was SPY beyond its own two deviations.
- **Residents by sector:** sector flow without the market's persists only 0.21; LL104's industry timing -0.4.
- **Round against exact share counts:** the split worked (0.10 against 0.33 sd) only because exact blocks are swept 70% of the time.
- **Reception of good news** (upgrades against downgrades): -0.18 on the same morning, 0.00 day to day. No state.
- **New share issues sell the neighbours:** no waves; 12 days with two or more in biotech in six years.
- **Weight arithmetic** (a giant's private news drags the fund): six cases a year; with results the peers' part is earned.
- **The evening's bill in QQQ:** the same, 20-25 a year.
- **Resting orders at a fund's fair value:** 95% of the excursions vanish against the sibling fund; TS102 in ETFs -4.2 (t -14).
- **Unstoried sector moves:** 66% of all moves, only 166 of 2,865 are storied: no contrast.
- **The fund of the day** (retail attention, short at the open): a fund's opening price is checked against its members in a second.
- **The night the giants report:** EV76's morning list -18.2; 278 nights can't decide.
- **Locked members, sold funds:** 51 fund-days in six years.
- **Clock volume as a sign of programmes:** flow persists 0.27 with it, 0.29 without.
- **Cross-section thermometer for SPY's trend:** morning to afternoon 0.14.
- **Sell the last hour of a falling session:** 10:00-15:30 alone 3.9 against 4.8 with the gap; CO-03.
- **Buyback blackout as a market state:** FL62 is better *in* the blackout (4.4 against 3.0).
- **Taken by neighbours:** the hour without bond dealers (afternoon), the Fed's shopping hour (CO-02), the Chair (TR-10), bond day (TR-13), leveraged funds (AF-03), settlements (AF-05).
- **Known to every desk:** expiry week in SPY (CF43 10.2, t 2.7), auctions by calendar (CF19), siblings against each other (LL66).

*Seen by accident:* notes in round 4's idea files quote older ten-year figures that include 2018-2021 (parents of CF19, CF41, CF43, CF50, OP38, LK70, FT31; PF43's parent TS14). None is used for a forecast here; every figure marked [m] is from `results_2012_2017.tsv` or the trade store.
