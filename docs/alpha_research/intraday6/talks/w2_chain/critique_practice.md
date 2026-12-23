# Critique of "w2_chain", lens: practice

*Independent critic, 2026-12-23. "/" = gross / cost in bp. My counts (2012-2017, nothing after the decision) are marked C2.*

**What holds.** 57.5 is a hedge. The quoted table numbers I checked are right; I found no look-ahead.

**Four errors that cut across ideas**

1. **LD-12 isn't a list of wild stocks.** The median daily sigma of its names is **2.0%**, not 4% (C2, before the peer condition); at three fixed clocks only 17% exceed 3%. The 4.28% / 3.63% behind "29.9 x 1.39 = 41.6" comes from +8% touches in ranks 1-1000, another population. CH-02 and CH-10 use the wrong sigma.
2. **XBI isn't cheap.** Its quoted spread at 12:30 was 7.6 / 7.6 / 10.0 / 10.6 / 4.3 / 3.9 in 2012-2017, at 15:30 6.1 / 6.1 / 8.5 / 7.5 / 2.9 / 2.2; IBB 4-7 at midday, USO 2.8 rising to 9.7 (C2).
3. **Shorts have no borrow data.** The model charges 0.5% a year for every name (C2). That hurts CH-02, CH-09, CH-10.
4. **3-digit industry or industry group?** Rules say 3-digit SIC, but some counts fit whole groups (drugs with 8731; 131 with 138). With 3-digit codes I get 2,084 first and 565 later names, F403's 1,977 / 569. CH-03's cells don't.

## CH-01 The bid with the right ruler: REPAIR, 7.5

**Objection.** 50 isn't honest: two changes are booked as one. The own fund as hedge takes away the group part that paid: the swap lowers PF45's falls from 39.3 to 27.8 (F403, trade-weighted). Applied to 47.2 that leaves 34-37 *before* the ruler helps. Cost is nearer 7 with XBI at its real spread.
The cap of five hits the test itself: 36% of drug and 21% of oil touches are sixth or later in their industry-day (C2).

**Repaired rule.** F404's touch governs (opened above -10%, not within 4%). Price a 2 x 2 on the same touches: ruler (sector, own fund) x hedge (sector, own fund). Read control (a) without the cap; the cap is only for the traded version and counts *fills*. The ruler lives if, at equal hedge, it adds 8 bp per fill and the filled-less-unfilled gap shrinks by a third.

**Numbers.** 7,255 silent touches (C2), 60% of them in 2015-16. Expect 37 / 7, about 380 fills a year.

## CH-02 Let the silent riser sleep: REPAIR, 7

**Objection.** The added leg decides, and its kill line (4) is about one standard error. The total can't fail: LD-12 already carries 34. The -9.3 mixes in speakers. The best evidence is missing: PF23, silent by construction, earns 6.4 to the next open against 3.5 to the close on 56,294 trades (F409).

**Corrections.** 86% of the names are still silent and one deviation up at 15:40 (1,812 of 2,107 without the peer condition, C2), not two thirds. With sigma 2.0% a night costs about 130-150 bp of deviation, so the error of the leg is 4-5, not 8.

**Repaired rule.** Judge the *night leg alone* on a pool: every silent name of ranks 1-1500 up 5% and 2 deviations since the open at 15:40, short from the closing to the next opening auction, own fund (3,833 names on 1,120 days; 3,424 as large with an item; C2). Only if the pool pays 4 or more, and 4 more than speakers, extend LD-12.
Fridays apart (three nights of borrow). Reprice at 10% borrow: 3 bp a night, most of the leg.

**Numbers.** 38 / 13 in all, of which the night +4.

## CH-03 Three to a family: REPAIR, 4.5

**Objection.** Outside drugs and oil 1,447 of 1,456 first names have an own part over 5% anyway (C2); the size rule touches only drugs and oil. The rest is F403's "first three", seen at 31.5. The deciding cells are too small: with 3-digit codes 77 later names with a large own part against 169 first names with a small one; error of the difference 40 or more, forecast 15.

**Repaired rule.** No count: own part of 5% or more, else no trade; hedge own fund. One line in F403's table, compared with its first three; the count stays unless this adds 8.

**Numbers.** 30 / 15, about 310 a year, half of them in 2015-16.

## CH-04 Gross or net?: REPAIR, 6.5

**Objection.** The best test here, with a trap. Outside XBI and XOP the hedge is the sector fund, so an industry that moved is *in* the residual. "One-sided" then pays whenever industries revert against their sector: SH-02's artefact again. The parent finding (62.9 against 25.3) uses the sector fund too and shrinks to a difference of 15.6, t 1.2, without three days (F449). PF26 (11.0 / 2.6), LD-05 (22.8 / 18.7) and PF7 all speak against *net*. SIC lists are missing for six of eight funds.

**Repaired rule.** SIC lists of F126 (`BY_SIC`: KRE, XBI, SMH, XOP, OIH, ITB, XRT; no GDX); names of an industry with a fund are hedged with *that* fund. The verdict is read only there; the 3-digit industries are a second row, hedged with the equal-weighted other members (at least five). "Equal sigma" = five bands, cell means weighted by the pooled band counts. Entry two minutes from 13:01. Kill line 3, not 2.

**Numbers.** 4 / 5.5: no trade. Error of one-sided less alone about 2 (my guess).

## CH-05 The book's debt, paid in the fund: REPAIR, 5.5

**Objection.** 5 is too much beside LL67 (industries go *on*, 1.5) and LL82 (2.0); I guess 2.5. By quoted spreads with the auction exit: XOP/XLE 4.5, XRT/XLY 4.2, KRE/XLF 6 (against SPY 4), XBI/XLV about 8 before 2016. "Book" and "distance" are the same move counted twice, so the distance bands carry the whole proof.

**Repaired rule.** Members as in F126. Traded: XOP, KRE (against SPY), XRT, each weighted by inverse deviation; XBI is a test row, a trade only from 2016. Main: distance over 1 and book of three or more, against distance over 1 and book of at most one (0.5-1 is noise). Kill as written. Add CH-06's rungs as columns.

**Numbers.** 2.5 / 4.7, perhaps 120 a year.

## CH-06 The ladder: DROP, 2.5

**Objection.** Error 15-20, forecast 20: "none differs from zero, so the chain is closed" is a false inference. The rungs with power are the chainless days, i.e. a fund behind its parent, faded: CH-05. The cost of XBI over IBB is about 9, not 6; USO costs up to 9.7 a round trip.

## CH-07 Born on 28 May 2015: REPAIR, 4.5

**Objection.** Right date, wrong pond. Weighted leveraged volume over the fund's own (6 x bull + 12 x bear, June 2015 / 2016 / 2017; C2): XBI 1.4 / 3.6 / 3.2, **XOP 0.07 / 0.40 / 0.61**, XLE 0.84 / 0.91 / 0.55. In 2015-16 XOP's pressure is far *below* its own control's, in 2017 level with it: no step is due there. XBI's step is already inside AF-03: its table gives unlisted products zero volume, and the high-less-low gap falls from 4.6 to 3.1 without XBI.

**Repaired rule.** XBI is the treated fund, **XOP the placebo with the same birthday**, IBB and XLE as before. Moves in deviations, over 1.25. Prediction: XBI steps up, XOP doesn't. If XOP steps too, it was volatility. Drop the overnight variant.

**Numbers.** XBI 172 days after the date, 66 a year; 6 / 4.4 (nearer 7 in 2015). Error of the step about 5: only a large one shows.

## CH-08 The faller nobody can see: DROP, 3

**Objection.** No power. 386 hidden falls against 197 visible with the same own part, sigma near 4.5%: the error of the difference is about 25-30, the difference forecast 20 or less. The store showed 8.8 and 8.3 for its cousins. Neither outcome gives a trade. Keep it as a column of CH-03.

## CH-09 Leader and follower, both ways: DROP, 2.5

**Objection.** The authors refuted it: retail share 0.99 of the norm, four joint stories in 300. 299 and 330 events with an error of 20 a side can't meet a kill line of 10. NE48 made -2.4.

## CH-10 The wild riser at a fixed clock: REPAIR, 5.5

**Objection.** Good question, wrong population. LD-12's names have sigma 2.0% and moved three deviations; this takes sigma over 3% and 1.5 deviations. Neither outcome speaks about LD-12's first crossing. As a trade it is PF23's wild tail, already seen. Midday spreads over 3% sigma are 7.0 / 10.5 / 14.8 in ranks 1-500 / 501-1000 / 1001-1500 (C2), so 12 is fair.

**Repaired rule.** LD-12 with one change: its condition is read only at 11:00, 13:00 and 15:00, first time per name and session. Everything else as F450. If the fixed clocks earn under half of 34.2, the first crossing was the edge.

**Numbers.** 1,186 names before the peer condition (C2), about 800 after it, 130 a year. Expect 24 / 13.

**Order:** CH-01, CH-02 with CH-10, CH-04, CH-05, CH-07, CH-03.
