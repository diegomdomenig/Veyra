# Critique: truth and novelty (area livefilings)

*Independent critic, 2026-12-22. Gross and cost are my own guesses in bp. Evidence is 2012-2017; no look at the trade store, no back-test.*

**Disclosure.** I read R-01 to R-04 of `intraday5/talks/p3_results/theses.md` in full and searched the other round 5 lists, beyond the "Rule" parts the brief allows.
Some 2018-2021 numbers (R-02, R-03) were there. None is used below; R-01's numbers come from `intraday5/ideas.md`, which is allowed.

## Three findings about the whole list

1. **The missing table is taken.** R-01 already shorts newly bad cash flow at "a later 10-Q": 43.9, t 2.1, 443 trades; -6.8 when the release had printed it. FI-05 and FI-13 name NE17 and never mention R-01.
2. **The unfinished-seller family stands on one number, and its sibling disagrees.** CF8's control, turned into a short, earned 38.8 (t 2.8). NE34's control uses the same kind of owner with over 10% of the company left:
   short ten sessions, **13.6, t 0.4, n 1,111**. CF7's first large sale: 1.2. The file never cites NE34's number.
3. **Knowing an order isn't knowing a return.** FI-03, 08, 09, 10, 11 and 12 all assume that a predictable seller moves the price predictably. TS67 joined visible orders and lost 0.9 (t -3.6); FL62 found no difference between buyback names (3.0), the blackout (4.4) and no buyback (3.2).
   They are one bet: build the state table first.

Duplicates in other areas: FI-01 = FA-12; FI-02 is close to NW-02; FI-03, 09 and 12 overlap CO-04; CO-10 trades CF8's control itself. Test each once.

## Verdicts

### FI-01 · Faller with a witness: REPAIR, 6
- **Who loses:** the seller in a hurry. PF45 pays without any witness.
- **Objection:** the cost is wrong. 13-14 is PF45 in ranks 1-1000. I counted officers' and directors' purchases over $50,000: median rank 967, 48% beyond rank 1,000. There PF45 earned 23.7 (t 1.9) at a cost of **21.1**.
  A fixed 6% is also a different event in a quiet and in a wild stock.
- **Repair:** ranks 1-1000; control matched on daily volatility, size, half hour and depth of the fall in deviations; the witness only as a weight on PF45.
- Gross 28, cost 14, 75 a year. The increment over PF45, perhaps 5-10, can't be resolved.

### FI-02 · Second audience: REPAIR, 8
- **Who loses:** holders who sell the next day without having seen the form. The next-day effect is supported independently by EV111 (34.7 open to close, t 9.2).
- **Objection:** 38 is the difference of two variants, never a measured entry. The gain needn't sit before 10:30: EV111 earns between open and close, so an exit at 10:30 may sell to the readers too early and pays a morning half-spread.
- **Repair:** main is closing auction to the *next* closing auction, then the third close; 10:30 is a variant. Weights apart from the main.
- Gross 28 to the third close, cost 5.4, 300 a year. Not a session trade.

### FI-03 · Rally into the known seller: REPAIR, 6
- **Objection:** a seller explains why a rally *stops*, not why it reverses by 15:45. The opposite story is as good: a rally that gets past a man selling 4-20% of volume has a strong buyer. LL77 earned 2.0 at two deviations without a reason, so +1 starts near zero and the seller must supply all of 12-16.
  A fill also selects the rallies that ran him over, and 50-60 trades a year can't show 5 bp.
- **Repair:** the claim to test is the *slope in k*, on all 1,725 name-days with two or more known sale days, same limit, weight w. Killed if the gain doesn't rise with k. FI-09(i) is the long side.
- Gross 5, cost 4, 180 a year.

### FI-04 · Legal silence: REPAIR, 7
- **Who loses:** nobody is alerted by a form that doesn't come. New, and the family's cheapest test.
- **Objection:** the sign is not safe. F-01, the nearest thing measured, found that after eight days of one-sided *retail* trading stops the stock goes the **old** way (12.6, t 2.9). CF8's finished sellers (34.5, t 1.4) point the other way. The signal is five sessions old, and 31% are already back.
  Officers also stop for their blackout: I find 22% of silences against 17% of active days in the last sixth of a quarter.
- **Repair:** three sessions as main; leave out names that report within ten sessions; show sellers with under 1% left apart (that is CF8). Controls: the same names while active, and names with the same past fall and no seller. State the sign now: long.
- Gross 12, cost 5.4, 400 a year.

### FI-05 · The 10-Q contradicts a live move: DROP, 3
- **Objection:** R-01 owns the signal. What is new, being paid by 15:45, has evidence against it: NE17's top tenth earned 43.8 from the opening auction but **8.8 (t 0.8) from 09:45 to the close**. EV75 lost 13.4 to the same close.
  The file itself finds no volume after a 10-Q.
- Keep as a split inside FI-13. Gross 8, cost 9, 40 a year.

### FI-06 · Broken deal sells the others: REPAIR, 7
- **Who loses:** funds forced to cut, in securities with a stated value. The best mechanism of the file.
- **Objection:** LL39 (a holder's crash spreads) was still falling after one session (-13.7, t -1.3) and only 14.3 (t 0.8) after three. Leaving at 15:45 is probably too early.
  Targets down only 0.4% can't return 25-40. Requiring the break to *start in the session* may discard many breaks.
- **Repair:** add overnight breaks (entry 10:15); threshold 1%; main exit third close, next close as variant; one basket is one observation. Control as written.
- Gross 18, cost 6, about 60 names in 10-15 baskets a year.

### FI-07 · Large unread sales: REPAIR, 6
- **Objection:** two populations are mixed. EV117 is *officers*, clusters, ranks 1-1000. The 10% holder's half is already tested: CF7's first large sale, 1.2, t 0.0, n 552. The limit at +0.5 unit is a second bet (the stock must rise first) on a three-session short.
- **Repair:** officers without a plan, ranks 1-1000, single and clustered apart; session forms short in the closing auction, evening forms in the next opening auction; three sessions; plan sales as control. No limit.
- Gross 11, cost 5.5, 200 a year.

### FI-08 · The seller's night: DROP, 3
- **Objection:** the nearest rule already failed. FL63 bought the unsupported close: -0.5 to the next open at a cost of 5.0, -2.7 to 10:30, and its controls lost 10. The file names FL63 without its result. Cost "about 3" is too low for such small names.
- Its cell is free: the night column of the state table. Gross 2, cost 4.5, 380 a year.

### FI-09 · Dips with a known buyer: DROP, 2
- **Objection:** group (ii) is FL62 with a fresher proof. FL62 found nothing at any intensity (1.7 over 2% a quarter) and no gap to its controls. Group (i) has 175 dips in six years, a standard error near 13.
- (i) becomes the long side of FI-03. Gross 3.5, cost 4.5, 500 a year.

### FI-10 · Ten-day cut on a rally: DROP, 2
- **Objection:** it contradicts the file's own discovery that presence decays in days. The paper is 10-40 days old and its next filing may be months away. "Lower in 70%" describes the next filing, not the coming 20 sessions.
- Gross 2, cost 4, 150 a year.

### FI-11 · Gone dark: DROP, 3
- **Objection:** the opposite story is as good. A holder who sells to 9.9% may have wanted exactly that, free of the two-day reports and short-swing rule, and stops. The forecast of 40-60 is borrowed from CF8's control, a different group (over half of the stake left); NE34's nearer control gave 13.6 over ten sessions.
  Under 30 events a year at 500 bp of five-session noise is a standard error near 37.
- A column in the table. Gross 15, cost 7, 25 a year.

### FI-12 · The seller's working day: DROP as a trade, 3
- **Objection:** "a third not yet in the price" is invented, and the forecast rests on it. A seller who comes six days in eight is the *least* surprising flow there is. TS67 says such flow doesn't pay.
- Run it once at zero cost, as the k = 6 row of the table, 10:00 to 15:45. Gross 3, cost 6, 350 a year.

### FI-13 · The missing table, late: REPAIR, 6
- **Objection:** this is R-01's later 10-Q with another entry.
- **Repair:** present it as an entry variant of R-01: same newly bad score, closing auction of the filing day instead of the next opening. The difference is the first night, and that is the only new number. Short as main, long apart.
- Gross 30, cost 5.4, 70 a year.

### FI-14 · Note desk's close: REPAIR, 6
- **Who loses:** the note's buyer, through his strike. Truly new for us, and the sign has outside support: the abstract of Henderson, Pearson and Wang (JFE 2020) reports positive returns on pricing dates only where issuers gain from the close, and more large purchases near it.
- **Objection:** size. At 1% of daily volume, less after delta, the push is a few bp and may be over by 15:00.
- **Repair:** parse one quarter first. Gate: 150 a year with *delta-adjusted* size over 1% of volume. Control as written.
- Gross 7, cost 4, 150 a year if the gate opens.

### FI-15 · Averaging window: REPAIR, 7 (undersold)
- **Who loses:** target holders who must short on a contract's dates. Published, but the cleanest forced flow here.
- **Objection:** the rule cuts the effect into daily round trips and pays the cost up to 20 times. Mitchell, Pulvino and Stafford report about -3.2% over the pricing period and a rebound of 2.5% in the next month (figures from a search summary; check the paper).
- **Repair:** short once in the auction before the window, hold to its last close, then long ten sessions. Only windows whose dates are known beforehand; one deal is one observation. With 41 deals the standard error is near 70, so half the published effect would show. Control: fixed ratios.
- Gross 120, cost 6, 7 a year.

## Order
FI-02; state table (FI-04 and FI-03, with the cells of 08, 09(i), 11 and 12); FI-15 and FI-06 as event notes; FI-07; FI-13 inside R-01; FI-01 inside PF45; FI-14 after its gate.
Little of what survives is a session trade: only FI-01, FI-03 and FI-14. Filings arrive fast; those who pay for them act slowly.

Sources: [Henderson, Pearson, Wang 2020](https://ideas.repec.org/a/eee/jfinec/v137y2020i1p108-128.html); [Mitchell, Pulvino, Stafford 2004](https://www.aqr.com/Insights/Research/Journal-Article/Price-Pressure-Around-Mergers).
