# p2_moves: big price moves and overreaction

*Researchers A and B, 2026-12-22. 22 turns in `conversation.md`; 8 probes (48 lines) on 2012-2017, all in `../../probes.jsonl`
under `p2_moves`. Nobody looked at 2018-2021 returns of these ideas. Gross in bp per dollar traded, hedged with the sector ETF at the
name's beta. "Turn 7" etc. points to the conversation.*

**With 48 lines, about two reach t = 2 by luck.** Two results stand out from that (M-01, t 5.9; M-02, t 6.0), and each also
held in cells that weren't used to find it. The other six are untested, or thin where tested, and M-08 is there mainly for its simple form (a).

## Definitions used below

- **Retail share:** retail buys plus sells (sub-penny prints) over all tick-signed volume in continuous trading, summed over the
  previous 20 sessions, as a percentile rank among the day's 2,000 members. **Household name:** top third. **Institutional name:**
  bottom third. It ranks who *trades* the stock, not who owns it (the median household faller is 77% held by 13F filers).
  The norm includes locked days, on which the retail mark is broken (last section): leave them out when this is built for good.
- **Fall at 09:25:** last pre-market price up to 09:25 over the previous close (less the dividend on ex-dates), minus 1.
- **News:** a story or an 8-K since the previous close, known by 09:25.
- **Locked:** Rule 201 binds. It starts when the stock trades 10% under the previous close in the session, and lasts to the end of the
  next session. **d** is the trigger day, **d+1** the locked day, **d+2** the first free session.
- **Short share over norm:** short share of off-exchange volume (FINRA daily file) on d+1, minus the mean of the 20 files that end
  at d-2. The file is out on the evening of d+1.
- Universe unless said: ranks 1-2000, previous close over $5, no early closes.

---

## M-01 · The gate: shorts who were locked out sell when the lock ends

**Story.** For one and a half sessions after a 10% fall, a short may not hit the bid. If the short share is still at its normal level on the
locked day, more shorts want in than can get in. The rest act on d+2. On the other side: whoever bought during the lock, at a price that part
of the sellers couldn't reach. It should last because the rule is fixed, and because the file only means this when it is read
*conditional on the lock*; everybody reads its level.

**Rule.** At 09:25 of d+2: the low of d was more than 10% (and less than 60%) under its previous close; the low of d+1 did not trigger
again; not locked today; short share over norm at or above 0. News or not, d+1 up or down. Sell in the opening auction, cover in
the closing auction. Sector hedge.

**Probe results, 2012-2017, sold open to close of d+2.**

| Cell | n | gross | t | without 6 best days |
|---|---|---|---|---|
| **simplest form (the rule)** | 4,409 | **51.2** | 5.9 | 40.5 |
| the same, lows of -8 to -10% (never locked) | 5,340 | 17.4 | 2.3 | 8.4 |
| news on d, d+1 up, short share at or over norm | 1,475 | 42.0 | 3.6 | 29.4 |
| news on d, d+1 down, short share at or over norm | 1,489 | 42.2 | 4.0 | 30.7 |
| news, d+1 up, short share *under* norm | 2,991 | 2.0 | 0.3 | -4.8 |
| news, d+1 down, short share 5 points under norm | 2,273 | -8.9 | -1.0 | -18.2 |
| news, d+1 up, at or over norm, lows of -8 to -10% | 1,202 | 0.2 | 0.0 | -9.1 |
| all triggered, with news | 8,833 | 11.3 | 2.0 | 6.4 |
| first cell found, out at 11:00 | 1,475 | 27.1 | 3.4 | 18.9 |
| first cell found, three sessions | 1,475 | 38.7 | 1.7 | 20.0 |

The rule is positive in 6 of 6 years (29 to 79). **Quote it net of the never-locked control: about 34** (t about 2.9 for the difference, taking the two as independent). The control rises from about 0 to
17 when the filters go, so a general "many shorts after a fall" effect is in the 51. The push is over on d+2: a queue, not
better-informed shorts.

**Controls that would refute it.**
1. *Hours locked on d.* The longer the lock on d, the longer the queue. Compare at equal depth (early locks are deeper falls). No slope, no queue.
2. Sold at 09:45 instead of in the auction. If less than half is left, part of it is a wild opening print.
3. By date, not by trade, and with at most five names a day: 209 names fall on 26 August 2015.
4. Inside each third by retail share: 51-70% of gate names are household names. The two of us expect opposite slopes (A: larger in
   institutional names, where the meter is clean; B: larger in household names, where a buyer waits).

**Variants.** (a) short share 10 points or more over norm (1,729 events); (b) with news on d; (c) pre-market of d+2 flat or up against down
(the lock ends with d+1, so shorts can act before the bell); (d) half in the auction, half 09:30-10:00 for size.

**Expected** 25-35 later, cost 5.6. About 735 trades a year, in clumps. **Capacity is small:** the median opening auction is $130,000-190,000, so
5% is $6,500-9,500 a name. Shorting is free again on d+2; borrow after a 10% fall has to be checked. **Data:** have.

**From** the talk. B's opening had the lock's end (B2) and the flow cliff at 10%; A asked for a dose (turn 3), B's count turned it round (turn
6), probe 3 found it, probe 4 gave the controls, probes 6 and 7 removed two conditions. **Nearest:** FL67 leg 2 (round 3, proposed, never run)
shorts every lifted name; that is the 11.3 line. TS60 trades the trigger day.

---

## M-02 · Falls on news go on in household names only

**Story.** What we *see*: household names have a buyer after a fall. Net retail buying on days of 4-8% falls is +0.27% of volume, against
+0.08% on equally busy days without news. What we *infer*: a larger seller works through that bid, and the price sinks until he is done. In
institutional names no such bid is seen, and falls of 4-8% are bought back by day; why is open (the auction doesn't print lower there, see M-08). The seller himself is **not visible** in signed flow (-0.89%
against -0.88% on equally busy days), so the mechanism has one leg on the ground. The loser is whoever buys the dip at the open.

**Rule.** At 09:25: news, a fall of 4 to 8% (main) or over 8%, household name. Sell in the opening auction, cover in the closing auction.
Sector hedge.

**Probe results, 2012-2017, sold open to close.**

| Fall | Group | n | gross | t | without 6 best days | years positive |
|---|---|---|---|---|---|---|
| 4-8% | **household** | 2,250 | **69.3** | 6.0 | 59.2 | 6 of 6 |
| 4-8% | institutional | 1,067 | **-28.4** | -2.2 | -39.9 | 2 of 6 |
| 4-8% | household, daily volatility under the median faller's | 667 | 65.2 | 5.1 | 55.7 | 6 of 6 |
| 8% and more | household | 1,416 | 108.5 | 4.5 | 90.6 | 6 of 6 |
| 8% and more | institutional | 659 | 14.8 | 0.6 | -8.4 | 3 of 6 |
| 8% and more | household, few fails-to-deliver | 601 | 81.4 | 2.5 | 50.6 | 6 of 6 |
| 8% and more | household, fails in the top quarter | 701 | 136.3 | 4.0 | 104.2 | 6 of 6 |
| 8% and more | household, ranks 1-500 | 369 | 69.4 | 1.8 | 30.6 | 4 of 6 |
| 4-8% | household, sold again on the next day | 1,456 | 8.5 | 1.0 | -0.7 | 4 of 6 |

- The known "4-8% down earns 21.5" is an average of two opposite things.
- It isn't size (rank correlation of retail share with liquidity rank -0.08) and not volatility (line 3).
- Part of it is rent: names with many fails, hard to borrow, earn more. Over 80 is left without them.
- **How it was chosen:** the first split (8% falls, by retail share) was run for *risers*, with the opposite sign expected. The 4-8% dose
  was then run as a replication with a line set beforehand (15 between the thirds; it came out at 98, t about 5.6 for the difference).

**Controls that would refute it,** in this order. If the gap between the thirds drops under 40 in any of them, the headline changes.
1. Kind of news: results are 42% of household fallers and 60% of institutional ones. Run inside results only, and without offerings and rating changes.
2. Price over $20 (1,315 of 2,356 household fallers qualify): the sub-penny count depends on tick and price.
3. Inside sectors: household names are biotech, retail, energy, small technology.
4. A second ruler with other errors: odd lots or small trades, Wikipedia views.
5. Level against rank in 2020-21: retail trading rose nearly everywhere. If the patient buyer is the cause, the middle third by rank should start
   to drift like the old top third. If only the rank works, retail share is a label for something else.

**Variants.** (a) 4-8%; (b) over 8%; (c) without the top quarter by fails; (d) weighted by the crowd's own habit: net retail buying on the
stock's earlier large falls over two years, shrunk towards similar names. A six-month version predicts the day's bid (+0.41, +0.18, +0.12% by
third) but its rank barely repeats (0.08-0.15), so it's a variant, not a test.

**Entry is the open question.** In household names down over 8%, only 9 of 108 comes in the first five minutes, yet offers resting from 09:35 caught 21-51
(fills are the names that come back). CF11b's free names earned 4.6 after 10:00. Of the 4-8% household fallers 12% are locked by 09:35, 23%
by 10:00. So: auction at 5% as the main entry, and one table of entries at 09:31, 09:35, 09:45 and 10:00 before any larger size is claimed. For names
already locked, only a resting offer is legal (all 8% fallers, offered at the opening price: 48.0, t 3.0, cost 13.4, 63% filled).

**Expected** 35-50 (4-8%) later, cost 5.5; about 375 trades a year plus 235 over 8%. **Capacity:** 5% of the median opening auction ($1.14m) is about
$57,000. **Data:** have.

**From** the talk: A's opening idea A1 failed with the wrong sign (turn 5), A asked for the replication (turn 11), B named the border (turn 12), A the
volatility control (turn 13). **Nearest:** NE68 (every faller), PF9 (who made the *evening move*, another axis), FT15 (each stock's past slowness).
The slope does **not** extend to peers' news: LK48 earned 18.2 in household and 19.0 in institutional names.

---

## M-03 · The other column: short-exempt volume on locked days

**Story.** The daily short file has a column nobody here has used. On ordinary days "exempt" is about 0.3% of off-exchange volume, dealers' odds and
ends. While a stock is locked, a broker may also mark a short sale exempt if the order was priced above the best bid when it was sent. (B's reading of Rule 201, from memory:
check the text and FINRA's marking guidance first.) So on
d+1 the mark can mean something else: shorts queueing at the offer. The number changes its meaning on one kind of day.

**Rule.** The gate's names (unlocked today, triggered two sessions ago). Rank by exempt share of off-exchange volume on d+1, cut-offs from the
trailing year. Short the top third in the opening auction, out at the close. Best cell expected: exempt in the top half *and* short share at or
over norm (2,353 events in 2012-2017).

**Controls.** (1) Inside the gate, high exempt must beat low by 20 or more, or the mark is dealers after all. (2) Exempt share on ordinary days must sort
nothing. (3) Rank within thirds by retail share: riskless trades for households carry the same mark (correlation 0.33).

**Variants.** (a) both meters agree; (b) exempt alone, all unlocked names; (c) dose by thirds.

**What we know (counts only):** exempt share jumps from 0.4% to 2.7% at the 10% line on d+1; its rank correlation with the first meter is
0.12. **Expected** 40-60 where both agree, cost 5.6, about 390 trades a year, capacity as M-01. **Data:** have. **Probe:** none.

**From** B in turn 20, answering A's question in turn 19 (a published number that changes its meaning on some days). **Nearest:** M-01.

---

## M-04 · Sold to you: upgrades in household stocks are an exit

**Story.** A fund that wants out of a household stock doesn't wait for bad news, it waits for buyers. An upgrade delivers them. "Upgrades are priced"
(EV122: -0.7) may be an average of two opposite things, as falls of 4-8% were.

**Rule.** Upgrade public by 09:20, fall or rise at 09:25 under 1.5 normal nights. Household name: *short*, opening to closing auction. Institutional
name: long. Sector hedge.

**What we know (counts, 2012-2017):** on such days in household names, others sell 0.82% of volume net, against 0.38% on equally busy days
(0.25% at the same move too); in institutional names 0.76% against 0.53% (0.69%). Retail buys +0.24% in the first group, 0.01% in the second.

**What speaks against it:** F142's upgrades in ranks 1001-2000 earn 32.6 *long*, NE65's rating score 22.8 long. Signed flow has fooled us twice
in this conversation. High-retail risers of 8% earned +21 long (t 1.2).

**Control.** Household upgrades have to earn under zero from open to close, institutional ones more than household ones. Same split on days
without an upgrade, matched on volume.

**Variants.** (a) gap under 0.5 nights; (b) entry at the *next* open, after an upgrade day with the price up and others net selling; (c) (b) with short share over norm;
(d) the same split for buyback announcements (others -0.53%, retail 0.00).

**Expected** 10-25, cost 4.8; about 500 household upgrades a year; $50,000 a name. **Data:** have. **Probe:** none.

**From** the talk: B's flow table (turn 16), read by A (turn 17) after A's opposite idea ("dull good news drifts up") had failed on it.
**Nearest:** EV122, LK22: never sorted by crowd, always long.

---

## M-05 · Own bad news of every kind, split by crowd

**Story.** M-02 with a known event instead of a large gap. A known seller is worth more where somebody waits to buy from him.

**Rule.** At 09:25, own event since the last close with a gap *above* -4% (so that M-02 isn't counted again):
- offerings that aren't a holder's sale (NE57's events) and convertible launches (CF11's): household name, short open to close;
- downgrades: household name short; *institutional name bought*.

**What we know (counts, small gaps):** others' net flow after offerings is -1.00% (s.e. 0.17) in household and +0.18% in institutional names; *not*
matched to busy days. After downgrades, household names show nothing beyond a busy day; institutional names show buyers (+0.17% against
-0.62%). So the honest bets are offerings short in household names and downgrades *bought* in institutional ones. Sales on
Form 4 and Form 144 are left out: nobody is at work any more when they are filed.

**Control.** The same events in the other third. The split has to be larger for own news than for the peers of that news, where it was zero.

**Variants.** (a) offerings; (b) downgrades, both sides; (c) guidance cuts (EV39); (d) evening news that held to 09:25 (NE42's short side, 70.7).

**Expected** 40-60 for offerings, 10-20 for downgrades bought, cost 4.8. Events 2012-2017, household against institutional: offerings 1,846 / 1,371, downgrades
3,429 / 3,342. **Data:** have. **Probe:** none.

**From** A (turn 13), corrected by B's counts (turns 16, 18). **Nearest:** NE57, CF11, EV122: none was sorted by crowd.

---

## M-06 · Two borders: how the fall came, and in whose stock

**Story.** The question we were given: why do falls at the open go on and falls in the session come back? Not news: both kinds exist with and without it.
Two things add up. A fall that comes step by step contains forced and hurried selling and bounces; a fall made in one print doesn't. And a
household name drifts lower than an institutional one after *either*.

| 2012-2017, seen from the long side | institutional | household |
|---|---|---|
| down 8% in the session, no news, bought (PF45) | **+60.9** (318; t 3.0; 6 of 6 years) | +32.2 (1,712; t 2.5; 9.7 without 6 best days) |
| down 4-8% at the open, news | +28.4 (1,067; t 2.2) | -69.3 (2,250; t -6.0) |
| down over 8% at the open, news | -14.8 (659; t -0.6) | -108.5 (1,416; t -4.5) |

**Rule.** One score per faller: its cell's average in the years before, with the crowd as a continuous rank instead of thirds. New part to trade:
PF45's rule (first touch of -8%, opened above -4%, no news, ranks 1-1000, price over $10, bought five minutes later, out at the close),
sized by the crowd: full in the lower half by retail share, none in the top third.

**Control.** PF45 inside equal volatility and price; a *fixed clock* instead of first touch (down 8% since the open at 12:00 and at 14:00): a first touch picks local lows,
so part of every bounce may be the choice of the moment.

**Variants.** (a) lower half; (b) 6% falls for more events; (c) the untested middle: share of the fall made at the bell between 0.3 and 0.9; (d) fixed clock.

**Expected** 45-60 in the lower half, cost 11. **Thin:** the best cell has 53 trades a year. **Data:** have.

**From** both openings (B7, A6) and the talk (turns 12-14). **Nearest:** PF45, NE68.

---

## M-07 · The lender doesn't ask: pledged shares *(needs a data build)*

**Story.** US companies must disclose in the proxy statement how many shares directors and officers have pledged as security. Behind a margin loan, such a
position has a known owner, a known size and a trigger that is a *price*. Below it the lender sells, without a view and without a choice. The
sale must then be reported on Form 4 within two business days. The market reads "the chief executive sold"; in truth the forced seller is finished.

**Rule.** Pledged shares (last proxy) times price at least half a day's volume.
- *Leg 1, short:* the stock closes 30% or more under its price on the proxy date for the first time (lenders act on loan to value, not on a five-day fall).
  Next opening auction, three sessions, or until the Form 4 appears. Locked names wait for M-01's date.
- *Leg 2, long, the better half:* a Form 4 with code S whose footnote says that the lender or broker sold pledged shares. Buy the next auction, three to
  five sessions.

**Control.** Leg 1: the same falls in companies whose proxy says that nothing is pledged. Leg 2: other sales of that size after the same falls (EV117: they
drift *down*, 13.7 short).

**Variants.** Trigger at 30%, 40%, 50%; or 20% within five sessions (256 to 772 such falls a year in our universe).

**Expected** unknown; perhaps 40-80 events a year. That 10-20% of companies disclose pledges is from memory. **First step: read 200 proxies.** If under 5% pledge half a day's
volume, stop. **Data:** build. 75,148 proxy statements (DEF 14A) are in our filing index, their texts are free on EDGAR; check whether the insider table keeps footnotes.

**From** A (turn 19), the trigger from B (turn 20). **Nearest:** CF25, which guessed margin sales from retail prints (8.3).

---

## M-08 · Bid under the funds *(weakest; lost its visible leg in the final check)*

**Story.** The idea was: in institutional names the funds sell bad news in the auction itself and push the print too far, so name a price below
it. B's figures in turn 8 (prints 26-31 bp under the last pre-market price) were medians of small groups by short crowding, for falls over 8%. **Counted
again for whole thirds, they don't hold:** at falls of 4-8% the median print is 0 bp from the 09:25 price in institutional names and +7 in household ones
(means +14 and +22); over 8% it is -10 against 0. What's left is the return: these names are bought back by day, and a limit gets a better price when
the print happens to be low, for whatever reason.

**Rule.** At 09:25: institutional name, news, down 4-8%. Limit-on-open buy 0.3% under the last pre-market price, only if the limit is still less than 8% under the
previous close. Out in the closing auction; the hedge goes on once the fill is known.

**What we know:** unconditional purchase in the auction +28.4 (t 2.2; 1,067), positive in 4 of 6 years. Over 8% down the sign turns (-14.8), hence the cap.

**Control.** Filled orders must beat the unconditional purchase by 15, otherwise the limit only selects the worst news. The same limit in household names must
lose.

**Variants.** (a) no limit; (b) 0.5%; (c) with a downgrade as the news (M-05).

**Expected** 20-40, cost 4-5. A gave it 20% before the recount. About 180 names a year before the limit, and 38% of the prints are 0.3% or more
under the 09:25 price: about 70 fills, $45,000 a name. **No borrow, no Rule 201,** and it is a natural
hedge for M-02 when both appear on one morning (729 pairs in six years).

**From** the talk: A saw the long side (turn 13), B the limit (turn 14), A the cap (turn 15). **Nearest:** TS27 (F5), limit-on-open for names *without* a story.

---

## A finding for every other family: flow is wrong on locked days

While Rule 201 binds, shorts post offers instead of hitting bids, and the tick rule calls that buying. Net flow of others on d+1, in % of volume: -0.6 and -0.7
for lows of -8 to -10%, **+4.4** for lows of -10 to -11%. The mark for retail trades breaks as well: -0.8 against **-8.8**% net. Every flow or
retail feature is therefore wrong from the trigger to the end of d+1, and so are norms that include those days. Affected: PF39's mirror, CF25, FL34, and anything
that follows flow in big fallers. Leave those sessions out, or treat them as their own state (B, turn 2; confirmed in the short file, turn 6).

## Rejected, and why

| Idea | From | Why |
|---|---|---|
| Two crowds in every gap: buy risers with few households | A1 | Probe 1: 1.1, against 21.1 in household names; wrong sign |
| Buy good news at noon | B1 | 10.1 at a cost of 14.1 |
| Gap risk belongs to the stock, not to the news | A | Same names ten sessions later: -2.4 |
| D-book and P-book, equal drift up and down | A, B | One short diluted by a position that earns nothing; the symmetry was an assumption |
| Owners not finished on d+1, sold on d+2 | B | -8.9 |
| The committee meets tomorrow: session falls on news, sold next morning | B3 | 12.9 against 9.2 without news |
| Nobody with an opinion in the 09:30 print; small against large opening auction | B | 50.6 against 21.4: right sign, no significance; auctions of household names aren't smaller; and falls with a rating change, where the opinion is there, drift more (CF11b, 107 against 50) |
| Crowd as a multiplier for peers' news | A | 18.2 against 19.0 |
| The short who pays: short share on the eve of ex-dates | A11 | 5.2 and -13.8, 19 apart, 20 were asked. The low side (+13.8 long in three sessions, t 3.9) is close to the known effect of low short volume |
| The desk is full: analysts busy with other fallers | A12 | 27 events in six years |
| Shorts blocked in one name sell its twins | B | Short share of peers +0.02 points against +0.10 |
| Route by crowd (auction or offer) | B | 20 bp apart in the first five minutes, 40 were asked; and the low institutional print it rested on fails the recount (M-08) |
| Insiders' window after results, both sides; buy before the Form 4 | A9, B | Risers -22.6 against -24.8; fallers 22.9, but -3.9 without six days |
| The second day belongs to him too | B | 8.5 |
| Risers split by short share | B | Uncovered risers 10.3, not 45. Shorts who add are right (-28.8, t -2.1), a known result |
| Long and short fallers as one book | A | 729 pairs in six years: a hedge, not a book |
| Dull good news drifts up in household stocks | A | Households buy good news too, so no patient seller to walk up through |
| Strangers in a household stock: who made the pre-market move | B | Only 4-20% of news gaps have a marked retail trade before 09:30 |
| See him, then join him: signed flow by 10:00 | B | Signed flow can't tell the seller from a busy day |
| Calendar for longs: out at the close of d+1 | A | The file comes out that evening |
| Shorts crowded, so covering holds the print up | A3, turned round | Opening auctions aren't larger where shorts are crowded |
| Days to sell from 13F, volume clock | A2, B4 | Known and stale; the clock can't be told from days |
| Disposition, first crack, quarter-end dressing | A8, B5, A10 | On any quant's list |

**Parked, never argued:** results released in the morning get their downgrades the *next* morning, so falls after them should have a second leg and evening
ones shouldn't (A4); risk models cut positions after any five-sigma day, so the next day's flow goes against the crowd's position (A5).

## What the conversation found that neither opening contained

Neither opening contained the crowd slope or the evening-file gate. The slope appeared because A's test for *risers* failed with the wrong sign and was then repeated at
another dose; the gate appeared because a data fault that B reported was read by A as a dose, and then by B's count the other way round. Both of us were
wrong about who the seller is, and still don't know: the returns are facts for 2012-2017, the seller is a guess.
