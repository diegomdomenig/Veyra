# Round 4: what we learned, 2012-2021

204 theses in 27 families, tested in 1,175 variants (with the dividend control F186). Every variant is in
`results.md`, the rules in `src/veyra/research/intraday/rules/f186_*` and `f200_*` to `f227_*`. All figures are
gross bp per trade, hedged with the sector ETF, on 2012-2021. None of this has been confirmed on later data.
With so many variants, some reach t = 3 by luck.

## Leads

| Lead | Rule | Trades | Gross | t | Cost | 2012-17 | 2018-21 | Kind |
|---|---|---|---|---|---|---|---|---|
| Combined peer score | F209 LK48 main | 49,275 | 24.3 | 15.3 | 4.8 | 24.9 | 23.8 | open to close, 20 names a day |
| Three link graphs agree | F209 LK3 main | 11,177 | 21.9 | 10.7 | 4.6 | 22.4 | 20.7 | open to close |
| Peers of overnight guidance | F210 LK20 main | 16,549 | 15.6 | 7.1 | 4.7 | 16.9 | 11.1 | open to close |
| Peers of a downgrade | F210 LK61, text peers | 19,346 | 18.8 | 8.1 | 5.0 | 17.7 | 20.4 | short, open to close |
| Peers of other strong news, small names | F210 LK62 main | 8,511 | 30.6 | 6.9 | 5.0 | 27.1 | 34.7 | open to close; size mask from round 3 |
| Down 8% on news before the open | F204 NE68 | 5,701 | 70.9 | 6.3 | 5.2 | 70.0 | 71.2 | short, open to close |
| Falls 8% during the session | F204 PF45 main | 6,814 | 44.6 | 4.3 | 13.4 | 39.1 | 47.9 | bought, to the close; 20.9 without ten best days |
| Night into the dividend pay date | F206 PF41 | 4,357 | 15.7 | 6.5 | 4.8 | 14.5 | 17.0 | long, close to open |
| Ex-date and pay date by day | F186 PF41 | 8,362 | 16 | 5.0, 4.6 | 4.8 | 13.8, 8.5 | 18.2, 23.7 | short, open to close |
| Retail frenzy without news | F205 PF39 | 3,843 | 24.9 | 5.8 | 5.3 | 21.1 | 30.2 | long, close to open |
| Deal stories over 5% of sales, small gap | F226 NE49 | 2,792 | 28.4 | 5.2 | 4.8 | 28.2 | 28.1 | open to close |
| Broker actions weighted by past record | F212 NE65 main | 39,250 | 24.0 | 9.8 | 4.0 | 31.5 | 14.8 | open to next close |
| Receivables and stock outgrow sales | F226 NE17, any gap | 2,904 | 42.0 | 3.5 | 4.8 | 43.8 | 39.6 | short, open to close; the main variant failed |
| Night book, 2% tails | F201 PF36 | 129,426 | 7.5 | 8.4 | 3.3 | 6.7 | 8.6 | close to open |

Weaker or partly the same as the above: one score for all events (16.2, t 5.4), gaps over twice the expected one
(21.1, t 5.7, shorts carry it), convertible launches short (47.4, t 3.3, 865 trades), short after mechanical price
cuts over 3% (43.9, t 4.0, 789), stretched gaps after results (18.5, t 3.2, shorts only), calls followed to the next
close (19.9, t 4.1, cost 10.6), batches of new coverage (12.3, t 4.2), fades on days when the market moved (9.9 to the
next open, t 6.1), month-end reversal across asset classes (25.9, t 3.3, 112 dates; 8.9 without its ten best days).

## Lessons

1. **Linked companies are the richest area.** The gain rises with the number of link graphs that agree (one 4.6, two
   13.2, three 21.9), with the number of reporters that agree (one-sided 15.2, disagreeing 3.4), and with the number
   of rules that pick the name (10, 21, 30). Unrelated names of the sector earn 1-4.
2. **For peers, speed is the edge.** About half is earned in the first five minutes after the opening print, in
   large auctions as in small ones: a drift, not a bad print. Entry at 09:35 in LK3 leaves 5.4 at a cost of 11.6.
3. **Big falls on news are slow.** Down 8% before the open: nothing in the first five minutes, 32 bp by 10:00, 71 by
   the close, more in auctions above $1m. Falls of 4-8% earn 21.5, over 15% 103.7. The mirror (up 8%, bought) earns 0.8.
4. **Falls that start in the session come back; falls that open do not.** Down 8% after the open: +44.6 bought.
   Opened 8-10% down: -4.6 bought. News or no news hardly matters there.
5. **Dividends act mechanically.** Reinvested cash lifts the pay date's opening auction (volume 1.6-1.7 times normal);
   the stock falls back by day. Ordinary days and nights of the same stocks show nothing.
6. **Netting adds breadth, not size.** The reversal score earns 3.6 at a cost of 5.4: its parts are one number
   (correlations 0.65-0.79). The night book works (5.4, 2% tails 7.5, cost 3.3), the day book barely (3.7 at 3.0).
7. **Retail:** heavy buying at the close is followed by a higher open (24.9 without news); a similar rise with normal
   retail buying earns 1.4. The mirror, heavy selling into a fall, earns 10.9 short.
8. **Text pays where it gives a number.** Dollar amounts over sales, and balance-sheet growth from the release, work;
   phrases, tone, missing sentences and rare filing types do not.
9. **Capacity.** 5% of the opening auction is about $90,000 in ranks 1-500, $18,000 in 501-1000 and $6,000 in
   1001-2000. The largest edges sit in the last group.

## What failed

- Hard-to-borrow names by day (-0.8 on 119,350 trades), known sellers' dates (vesting, one-year mark, merger
  flow-back), shares handed out by funds, unusual or quiet filings, first-time phrases, word bursts.
- Calls: entering 75 minutes in, calls that take back the gap, evening calls (controls disagree). The basic call trade
  faded from 16.4 to 4.8.
- Agreeing figures with a small gap lose (-36, t -3.2): the market is right. A beat of a lowered bar keeps rising.
- Coverage by the same broker, names in other firms' filings, similar releases, old customers: no gain over text peers.
- The next broker to downgrade cannot be predicted from the queue.
- Real but below cost: slow stocks (4.9 at 9.6), heavy closing auctions faded (8.1 at 9.2), the same buyer in every
  closing auction (2.4 at 5.4).
- Untested or unfair: index changes (only 28-56% of known changes found in headlines), spread in after-hours fills,
  convertible hedging, stock-deal flow-back (two deals).

## Before any of this is traded

Borrow for the shorts (big falls, downgrades, convertibles, dividends), our own effect on small opening auctions, and
news timestamps. Rule 201 blocks most short entries after the open in the big falls, so they need the auction.
Signs or subsets taken from the round-3 table (2018-2021 is not a clean judge there): NE68, PF39, LK62, the night book
and day book parts, PF33, dividend shorts. The sign of the expected-gap trade came from this round's own table.
