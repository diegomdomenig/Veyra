# p4_events: dividends, offerings, deals and other dated corporate events

*Researchers A and B, 2026-12-22. 20 turns in `conversation.md`; 8 probes (48 lines) on 2012-2017, in `../../probes.jsonl` under
`p4_events`. No returns of these ideas in 2018-2021 were looked at; some volume counts run to 2021 and are marked. Gross in bp per
dollar traded, hedged with the sector ETF, t clustered by day. "Turn 7" points to the conversation.*

**Eight ideas, of two kinds.** E-01 and E-02 rest on several probes and we would both trade them. E-03 has one probe, and its extra
over a tested thesis is small. E-04 joins two known halves. **E-05 to E-07 are notes for collecting events: 25 to 70 a year or
fewer, no probe, no claim.** E-08 is a test more than a trade. With 48 lines, about two reach t = 2 by luck.

## Definitions

- **Dose** = dividend yield x market value x retail share of volume (20 sessions) / usual opening-auction dollars (20-day mean volume
  x last price). In words: how many usual auctions the reinvested dividends might fill. Cut-offs used in the probes come from **2012 payers
  only**: median 6.36, 80th percentile 14.27. So 2012 itself is in sample. A coded rule takes the cut-offs from last year's payers.
- **Net retail buying** = retail buys minus sells (sub-penny prints off the exchange) over five sessions, divided by the retail volume
  of the 20 sessions before. **Most bought** = top third of all members on the day.
- **Extra volume** = log of volume over the name's own 20-day norm, less the average member that day.
- Regular dividends only, unless stated: no specials, no irregular ones.

---

## E-01 · The regular dividend's tent: up into the pay date, down after it

**Story.** Reinvestment plans turn the dividend into one market order in one opening auction, on a date declared weeks ahead, at any
price. Extra volume in that auction rises with the dose (0.15 / 0.45 / 0.72 in logs). The price rises for five sessions and a night
before it and gives it back over the pay date and three sessions. On the other side: the plan's members, who are never told what the
auction cost them. It lasts because the plan fixes *when* and *through whom*, and the agent gains nothing by doing better.
**We know the path and the dose, not who carries the price up.** "Sellers wait" was our first explanation; the tick imbalance hardly turns, and specials
don't show the second half (turns 12-14).

**Rule.** Ranks 1-1000, yield of the payment at least 0.25%, dose at or over last year's median, declared before the ex-date, pay date
at least 7 sessions after the ex-date (so everything is known at entry).
- *Up leg:* buy in the closing auction six sessions before the pay date (decided 15:50), sell in the pay date's opening auction.
- *Down leg:* short in that same opening auction (one sell order of double size), cover in the closing auction three sessions later (pay date + 3).
- *No trade* when the pay date is an expiry Friday (third Friday of the month), or when the stock's own last four pay-date auctions show extra volume under
  0.05 on average (drops about 1 in 20). Neither filter has been probed.
- *Hedge:* sector ETF. In 2013-2017 both legs were open on 86-98% of sessions and half of the gross cancels inside the book, so net first and hedge the rest.

**Probe results, 2012-2017.**

| Cell | n | gross | t | without 6 best days | cost | by year |
|---|---|---|---|---|---|---|
| **up leg, the rule** | 2,789 | **27.1** | 4.7 | 22.3 | 6.0 | 36, 40, 41, 25, 22, 16 |
| **down leg, the rule** | 2,797 | **17.4** | 3.9 | 12.6 | 5.4 | 16, 27, 18, 9, 17, 17 |
| up, ranks 1-500 (dates not yet cleaned) | 1,898 | 31.1 | 5.7 | 25.5 | 6.0 | 74, 40, 49, 24, 23, 20 |
| up, top fifth by dose, ranks 1-2000 (not cleaned) | 1,816 | 42.4 | 4.0 | 33.2 | 6.0 | 46, 24, 52, 95, 52, 13 |
| down, top fifth by dose, ranks 1-2000 | 1,831 | 34.3 | 4.4 | 25.9 | 5.4 | 31, 46, 65, 5, 11, 47 |
| down, held 6 sessions | 2,797 | 14.1 | 2.4 | 8.2 | 6.0 | |
| down, limit-on-open at fair value + 10 bp (49% filled) | 1,371 | 19.5 | 3.2 | 14.4 | 5.5 | |
| control: high yielders not paid, same six days, long | 21,899 | -8.7 | -0.9 | | | |
| control: close -11 to close -6, top dose | 1,858 | -9.1 | -0.9 | | | |
| pay night only: top fifth by dose | 1,819 | 17.6 | 10.6 | 16.3 | 4.5 | 36, 29, 21, 20, 11, 10 |
| pay night only: yield over 1% but *low* dose | 361 | 4.1 | 1.3 | 0.2 | 4.7 | |

The last two lines are the reason to rank by dose and not by yield.

**Expect less than the table.** Up leg about 15, not 27: it shrank in five years while the order kept its size, so others are standing in front of
it. Down leg about 17: it didn't shrink. Size them separately.

**Controls that would refute it.**
1. *Expiry Fridays.* 662 pay dates (dose over the median, ranks 1-2000) fell on monthly or quarterly expiries, when the market's opening auction is 3.5 or 21 times
   normal. Same order, no push. **Our prediction: pay night under 5 bp there, no let-down.** If the tent stands on those days, it isn't the plan's order. Only about 70 mornings, so it
   may answer "don't know"; cluster by day. (The volume column in turn 15 proves nothing here: logs hide an extra order in a huge auction.)
2. *Same stock, same day of the month, no dividend* (one and two months later). Extra auction volume there is 0.00 and 0.01 against 0.52 on the pay date.
3. *Number of other payers that day.* Extra volume doesn't depend on it (0.43 / 0.42 / 0.48 / 0.39), and the price shouldn't either.

**Variants.** (a) Down leg alone. (b) Dose over the auction *expected that day* (thin holiday openings count more) instead of the 20-day mean. (c) Rank by
the stock's own extra volume on its last four pay dates; it predicts the next as well as the formula (rank correlation 0.33 and 0.33, together
better), and works for ETFs, whose pay dates also show +0.18. (d) Up leg entered one settlement cycle earlier than the early buyer below.

**The early buyer (volume only, 2012-2021).** A second, smaller order arrives in the opening auction three sessions before the pay date (+0.093, t 4.7,
top dose fifth). When settlement went from three days to two in September 2017, it moved to two sessions before (+0.081, t 8.1). Stocks that had it before
still had it after, on the new day (lowest to highest fifth +0.02 to +0.17). About a sixth of the main order: not a trade. With one-day settlement since May 2024 it
should now sit on the eve; that is inferred, not seen.

**Capacity.** Ranks 1-1000 with dose over the median: usual opening auction about $0.26m / $0.7m / $1.9m (quartiles, dose without the retail term). At 5-10% of it, $35,000-70,000 a
name at the median, about 460 dates a year. The pay-date auction itself is larger than usual, so the double order at that open is the easy one.
The top dose fifth over all ranks has auctions of $42,000-110,000: **the dose is a condition inside ranks 1-1000, not a reason to go smaller.**

**Data.** Have. **From:** the let-down after the pay date is in both openings; dose A (turn 1) and B (turn 2) independently; the rise before it, the tent as one
position, the cleaning and the netting from the talk (turns 5-15); early buyer B turn 16, A turn 17.
**Nearest tested:** F177 FL59 and F186 (night into the pay date and that day, by yield), and F206. New: the five sessions before, dose instead of yield, three sessions after,
one position.

---

## E-02 · The dividend hunters stop buying

**Story.** Private investors buy a stock for its coming dividend. Their net buying climbs for five sessions, peaks on the eve and ends overnight, because the
reason is used up. **They don't sell on the ex-day; they stop.** What their buying had added to the price goes back in one session. On the other side: the last buyers of the eve. It lasts
because the date is printed and the crowd is new every quarter.

| extra retail volume, yield over 1% | -3 | -2 | eve | ex-day | +1 | +2 |
|---|---|---|---|---|---|---|
| most bought: net | 0.43 | 0.48 | **0.60** | **0.09** | 0.05 | 0.03 |
| ordinary days, same stocks, same past buying: net | 0.47 | 0.47 | 0.46 | 0.17 | 0.14 | 0.13 |

Retail sells rise on the ex-day by 0.25 in the most-bought names and by 0.24 in the least-bought ones, which don't fall. A hidden exit through the opening auction isn't there
either (+0.50 against +0.44).

**Rule.** Ranks 1-2000, regular dividend over 1%, known the day before; net retail buying of the five sessions to the eve in the top third of members. Short in the ex-day's
opening auction, cover in the closing auction. Sector ETF. Live, the eve's retail tape must be processed overnight; without it, count to the session before.

**Probe results, 2012-2017, short open to close.**

| Cell | n | gross | t | without 6 best days | by year |
|---|---|---|---|---|---|
| **yield over 1%, most bought (the rule)** | 1,266 | **23.4** | 4.6 | 17.7 | 50, 28, 16, 36, 23, 2 |
| yield over 1%, least bought | 417 | -4.3 | -0.4 | -18.5 | |
| yield over 0.5%, most bought | 4,181 | 7.4 | 3.0 | 5.1 | 23, 10, 9, 13, 3, -4 |
| yield over 0.5%, least bought | 2,664 | -6.2 | -2.2 | -8.2 | |
| control: ordinary days of the same payers, most bought | 127,078 | -0.5 | -0.6 | -1.1 | |
| over 0.5%, most bought, from the ex-day *close*, 3 sessions | 4,165 | 0.2 | 0.0 | | |
| over 1%, most bought, **not** down on 5 days | 613 | 31.5 | 4.0 | 20.7 | 20, 49, 27, 33, 34, 15 |
| over 1%, most bought, down on 5 days | 653 | 16.0 | 2.4 | 8.3 | 75, 11, 7, 39, 12, -14 |
| control: over 1%, *not* most bought, down on 5 days | 481 | -7.5 | -0.8 | -16.9 | -5, 17, 54, -31, -59, 3 |
| over 0.5%, most bought, **not** down on 5 days | 1,964 | 15.0 | 4.4 | 11.6 | 11, 20, 18, 19, 10, 9 |

A fall alone earns nothing (the control in the table). Expected 15-20; cost 4.8. 2017 was weak (2) in the main rule, and the yield over 0.5% version lost 4 that year.

**Controls that would refute it.** (1) The split by five-day return was chosen *after* the first result, and "risen falls more" is also plain reversal. **Run the same double sort on
ordinary days.** If risen beats fallen by 15 bp there too, the split adds nothing and only the main rule stays. (2) If the ex-day fall doesn't grow with the price *rise per unit of net buying*, the story "the push
is given back" is wrong. (3) E-08.

**Variants.** (a) Not down on five days against the sector. (b) Yield over 0.5% and not down: more trades, half the size. (c) Rank by the eve's jump in buying. (d) Rank by rise per unit of net buying.

**Capacity.** Usual opening auction $75,000 / $180,000 / $530,000 (quartiles of all ex-dates over 1%), about 210 trades a year: $10,000-20,000 a name at the median. The closing auction is no limit.

**Data.** Have. **From:** B's opening (E3) as "the hunters' exit"; the ordinary-day control and the word "extinct" turns 6-8, the double sort turns 7-10; that they stop instead of selling, and that a rise measures impact, turns 19-20.
**Nearest tested:** F178 FL61 (ex-day, yield over 1%, all names: 17.7) and CF4 (by short volume: little). New: the retail tape decides which ex-dates fall.

---

## E-03 · Large mechanical cuts where a crowd had bought

**Story.** When the price is cut by over 3% overnight for a mechanical reason, two things push the opening too high: resting orders that weren't lowered by the cut, and the end of the buying of E-02. On the other side:
owners of stale orders, and those who read the chart instead of the adjusted price.

**Rule.** The mechanical cuts of F206 CF2 (over 3%, date and size known the evening before), net retail buying of the five sessions before in the top third of members. Short in the opening auction, cover in the closing auction, sector ETF.

**Probe result.** 291 trades, **56.4**, t 3.5, 35.1 without the six best days, positive in all six years (38, 30, 57, 101, 60, 75); cost 4.8.

**Read this with it.** CF2 *without* any crowd condition earned **49.2** in the same years (789 trades in ten years). So the crowd's proven extra is 7 bp, which is nothing at this sample size. We never ran the
least-bought names on such days. Until that is done, this is CF2 with a condition, not a second effect.

**Controls.** Least-bought names on the same kind of day: they show the stale orders without the crowd. If they fall as much, drop the condition and trade CF2. The same names five sessions later (CF2: 1.5).
**Variants.** (a) Spin-offs and stock dividends apart from cash. (b) Seen above the adjusted close before the open (CF2: 61.7 over ten years, but 46.4 in 2012-2017, no better than all cuts). (c) Weight by crowd *and* cut.
**Expected** 40-50; cost 4.8 plus borrow. **Capacity:** about 48 trades a year; dividends over 3% have usual opening auctions near $100,000, so $5,000-10,000 a name. **Data:** have.
**From:** B, turns 6-8 (probe 4); kept apart from E-02 by B in turn 18. **Nearest tested:** F206 CF2.

---

## E-04 · The convertible as one ticket

**Story.** Hedge funds that buy a new convertible sell the stock short against it, all on the launch and pricing day. That order is price-blind, and its reason ends the minute the deal is priced. On the other side: the funds, who are paid in the bond's discount.

**Rule.** Ranks 1-2000. Convertible launch public before the open: short in the opening auction. If the pricing notice is out by that day's close: buy *double* in the closing auction, hold three sessions, sector ETF. If it isn't: cover in the closing auction, and buy at the close of the day the pricing is public.

**Evidence, from the ledger; not probed as one ticket.** Launch day, open to close: 47.4 over ten years (865, t 3.3), but **22.6 in 2012-2017**. From the pricing day's close, three sessions: 91.4 (219, t 2.6), but **42.4 in 2012-2017**. Launch days that opened down over 3% carry most of the first half (232 on 104 trades; the others 15). Both halves were picked from result tables, so expect less.

**Controls.** Straight notes on the same clock (0.5 for the day; -12.5 over three sessions). Other names down over 3% on news (54): the launch must beat them. Deals priced on a *later* day: the turn has to come with the pricing, not with the launch.
**Variants.** (a) Only launches down over 3% before the open. (b) Size by deal dollars over daily volume. (c) Second half alone. (d) Turn at the open after the pricing.
**Expected** 25-60 for the pair; cost about 10 for both halves. **Capacity:** good, these days trade several times normal volume; about 85 launches a year, 20-25 with a clean pricing time. **Data:** have the notices; build the pricing time (8-K and story time stamps).
**From:** B's opening (E9); as one double order, B turn 18. **Nearest tested:** F216 CF11, both halves. A good quant knows both; only the shape is ours. Small size.

---

## E-05 · Event note: the insider's first legal day

**Story.** An insider must hand back any profit from a purchase and sale within six months. Most sales say little, because people need cash. One on the *first day the law allows* says he had been waiting. The same for a purchase after a sale.
**The count (B, turn 10; all Form 4 filers, 2006-2017).** First sales after a purchase: 124-148 a week in weeks 20-24, **488 in week 26**, 314 and 232 after, 160 by week 32. First purchases after a sale: 101 in week 25, **403 in week 26**.

**Rule.** Ranks 1-2000. Form 4 shows an open-market sale (purchase) 181-196 days after the same person's last open-market purchase (sale), first since then. Short (buy) at the first opening auction after the filing, five sessions, sector ETF.
**Control.** First opposite trades 197-730 days later, matched on size and role. If they do as well, it is a plain insider trade, and everybody has that.
**Variants.** (a) Purchases only. (b) Officers and directors without 10% holders. (c) Ten sessions.
**Expected** 30 over five sessions, a guess; standard error about 25 with the 143 sales and 127 purchases on members, about 45 a year. Cost 6. **Capacity** ordinary. **Data:** have (Form 4 with acceptance times).
**From:** B, turn 10; A's objections turn 11. **Nearest:** IN17 (a daily alpha idea with this wait as a score), not tested as an event. The six-month rule also turns up
in the talk of pair `p8_wild` (seen as a search hit, not read): check for a duplicate when merging.

---

## E-06 · Event note: the acquirer may buy its own shares again

**Story.** While the proxy statement for a deal paid in shares is out for the vote, securities rules keep the acquirer from buying its own stock. For a steady repurchaser, that is an absent buyer with a printed first and last day. It lasts because it is law.

**Rule.** Acquirers paying at least partly in stock, with repurchases over 1% of market value in the year before the agreement. Clock starts at the **later** of the vote (8-K 5.07) and the completion plus one session; skip if the two are more than 60 days apart. Buy in that closing auction, five sessions, sector ETF. Only if the company reported results within the last 30 days, because otherwise its own quarterly blackout still binds it.
**Trap.** Many deals close within days of the vote. Index funds buy into that close, and the acquirer fell the next session (27.6 in CF13 over ten years; 38 in our probe, 5 without its six best days), which is why the clock waits.
**Controls.** Stock-paying acquirers that never bought back, same clock. Repurchasers paying in cash.
**Variants.** (a) Ten sessions. (b) From the vote, only where completion is over 15 sessions away. (c) The mirror: short from the mailing of the proxy statement (DEFM14A or final prospectus), five sessions.
**Count.** 230 acquirers in our terms file, 111 with mailing and vote report, 100 of them members on the vote day, 2012-2021, before the repurchase and results filters. **About 30 are left (a guess).** Expected 20-40, unproven; cost 6. **Capacity** good. **Data:** have.
**From:** A turn 19, repaired by B turn 20. **Nearest tested:** F165 FL49 (completed stock deals), which is the opposite sign on other days.

---

## E-07 · Event note: the bank took all its extra shares

**Story.** An underwriter sells up to 15% more shares than the deal has. If the option on them is exercised in full, he has no short position left, and every share this deal will bring has been sold. Volume agrees: +0.81 around the pricing, -0.15 on day 5, -0.24 on day 10.

**Rule.** Ranks 1-2000. An 8-K or press release says the option was exercised in full, filed *apart from* the closing notice. Buy at that day's close, ten sessions, sector ETF.
**Control.** Banks exercise in full *because* the stock stands above the offer price, so compare with closings that don't mention the option, **matched on the return since pricing**. Without the match it is a split by past return and proves nothing.
**Variants.** (a) All 428 full exercises. (b) Five sessions. (c) Offerings over 5% of the shares.
**Expected** 30 over ten sessions, error about 25: may never be told from zero. About 70 a year, fewer with separate notices. Cost 6.8. **Data:** have (filing texts; 428 full, only 38 partial in 2012-2017).
**From:** B turn 12, A's control turn 13. **Nearest tested:** F165 (large offerings) and CF10 (under the offer price).

---

## E-08 · The lonely ex-date (a test of E-02 more than a trade)

**Story.** Hunters read one list of coming ex-dates, sorted by yield. A stock that stands on it with few others gets more of them. How many *others* go ex that day has nothing to do with the stock: a dose from outside.

**Evidence, volume only.** Net retail buying on the eve by number of names over 0.75% going ex: about 10 names +0.31, 23 +0.25, 39 +0.20, 102 +0.18 (1,250 dates each). *Within the same stock* the slope is -0.037 per log unit (t -2.1), 57% of the slope across stocks. Over 1% yield it fades (t -1.4).

**Rule.** Ranks 1-2000, regular dividend over 0.75%. Expected hunters = yield rank among all names going ex within two sessions, over the number of them. Short the top half open to close on the ex-day, sector ETF. No tape needed.
**Refuted if** lonely and crowded ex-dates fall alike at equal yield; then net buying in E-02 is a companion, not a cause.
**Prediction, written before any price was seen:** 14 lonely, 10 crowded (first 18 and 8 in turn 14, cut in turn 16 after the within-stock count). **2,200 dates probably can't resolve that.** Expected as a trade 14, cost 4.8. **Capacity** as E-02.
**Variants.** (a) Within the stock: its own lonely quarters against its crowded ones. (b) Yield over 1%. (c) As a weight in E-02.
**Data:** have. **From:** B turn 14, within-stock test asked for by A turn 15, run by B turn 16. **Nearest tested:** F178 FL61.

---

## Rejected, one line each

**By price (probe):**
- *Failed appointment* (pay-date auction smaller than expected, short 09:35): 17.0, the same as auctions as expected (16.5), at double cost.
- *Predicted grant days* (bosses want a low price): -6.8 after ten sessions, 9,656 dates, control -17.4.
- *Specials' tent:* up 50.1 but 17.6 without six days; down 10.2 (t 0.4), over 3% yield -6.0. **E-01 is for regular payers; don't extend it by analogy.**
- *First opening under a new symbol:* 49 fills, 90 (t 1.0), -48 without the best days.
- *Stock deal completed, short the next session:* 38.2 (t 2.1), 5.4 without six days; the night has the wrong sign (-7.2).
- *Wholesaler's inventory behind the night into the ex-date:* refuted by the next line.
- *Night into the ex-date by crowd:* 9.3 most bought, 11.5 least bought. Real, but known (FL61), and the hunters don't cause it.

**By volume or count, without a probe:**
- *Mandatory convertibles' last day:* 24 dates in ten years.
- *Pension-plan blackout ends (8-K 5.04):* opening auctions +0.10 (error 0.07), retail selling flat.
- *Vest-day dent:* +0.24 at most, spread over six days; too small for one auction.
- *Rule 144, six months after a placement:* nothing on 1,380 dates.
- *Day 31 after a tax-loss sale; day 61 of a dividend holding:* flat. Law makes a date only for those who fear it.
- *Auction spikes that return after 364 days:* 12.7% against 9.2%; too few true ones.
- *New listing pushes out its peers:* +0.010 (error 0.013) on 212 listings.
- *Optional cash in purchase plans, one and two months after the pay date:* 0.00 and 0.01.
- *Hunters' limit orders at the eve's close:* 0.12 more selling there, half of it also at a placebo level.
- *Buy-ins after failed deliveries:* the law names the opening auction; it shows no bump on that day (231,000 cases).
- *Cash of a finished takeover into other pending deals:* no extra volume on 94 closings; PF20 (holders' other names) had t 1.1.
- *Deep calls exercised before the ex-date:* ex-day auction flat by past 60-day return.
- *Plans that issue new shares:* no separate group at zero, as many switches off (67) as on (57).
- *Hunters sell winners and keep losers:* no pattern by their own gain.
- *The settlement clock as a detector for other events:* only the dividend's early buyer moved in 2017.
- *A list of insider purchases that households read:* flat by its length.
- *Hunters rotating from today's ex name into the next:* correlation 0.01-0.05.
- *Short sellers returning on the ex-day:* the short share of volume falls that day (CF4 found little too).

**By argument:**
- *Missed habitual raise* (121-229 cases): vendors sell dividend forecasts.
- *Passive holder's tenth day after turning active:* about 40 a year, read by everybody on filing.
- *Target after the merger vote, deals that break, at-the-market programmes around blackouts:* every arbitrage desk has them.
- *One book of finished sellers:* zero without a single, already tested group (CF8).
- *One path through the whole dividend, five corners:* two trades with one reason each are clearer, and the segments belong to different names.
- *Most-bought short against least-bought long on the same ex-morning:* the second leg earns 6 for 4.8 of cost; same-sector partners exist for only 34%.
- *Shares of a finished deal that arrive days late:* the first session holds the fall, and that rests on six days.
- *Averaging windows; banks' convertible warrant unwinds:* never counted; the date texts are missing or too few.

**Set aside without a test (not refuted):** the insiders' selling window after results (B's E5: the first sale falls on day 1-2 and repeats by firm); a
declaration that is overdue (A's 3); payday purchases of company stock in pension plans (A's 10).

## What the conversation found that neither opening contained

1. The hunters don't sell on the ex-day, they *stop buying*: B's opening had sellers, A's had no ex-day at all, and the retail tape of that day, first read in turn 19, showed the least-bought names with just as much selling and no fall.
2. The pay date has a second buyer who comes one settlement cycle early and moved by exactly one session when the rule changed in September 2017, and the price path around the date is a tent that begins five sessions before.
3. Counting the volume before asking for the price rejected sixteen stories without spending a trial, each as plausible as the two that lived; what was left suggests that a deadline alone leaves no footprint, only an agent who isn't rewarded for being clever does.
