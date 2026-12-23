# Afternoon (AF): critique, lens practice

*2026-12-22. Independent critic. [m] measured in the 2012-2017 table, [c] counted by me from volumes, calendars and prices up to the decision minute (no later return), [g] my guess.
Disclosure: the "From" lines of `intraday3-4/ideas/*.md`, opened for the rules, quote some ten-year numbers; none is used.*

**General**
- *Cost is understated.* Tested trades of the same shape were charged 5.2-5.5 (LL63, PF23) and 6.7 on heavy days (FL82) [m]: the engine adds fees, impact and hedge.
- *Limit-on-close has a floor.* CF38's ordinary days earn 3.3, PF25's unstretched names 2.0 [m]. Such ideas must beat that, not zero.
- I couldn't verify the `loc_hedge` state of the table either: that needs a forbidden file.

| id | verdict | score | gross [g] | cost | trades a year |
|---|---|---|---|---|---|
| AF-01 | keep | 8 | 5.5 | 5.0 | 1,850 |
| AF-04 | repair | 7 | 10 | 5.0 | 430 |
| AF-03 | repair | 6.5 | 6 | 3.8 | 165 |
| AF-08 | repair | 6.5 | 10 | 7.0 | 200 |
| AF-09 | repair | 6 | 6 | 3.6 | 600 |
| AF-13 | keep (filter) | 4 | 0 | 0 | 0 |
| AF-05 | repair | 3.5 | 3 | 1.8 | 27 |
| AF-02 | drop | 3.5 | 4.5 | 4.2 | 100 |
| AF-06 | drop, into AF-01 | 3 | 4 | 5.4 | 1,000 |
| AF-10 | drop | 2.5 | 5 | 6 | 65 |
| AF-12 | drop | 2.5 | 3.5 | 3.7 | 800 |
| AF-07 | drop | 2 | 1 | 2.5 | 45 |
| AF-11 | drop | 2 | 1.5 | 2 | 80 |

## AF-01 · The minute he leaves: KEEP
- **Count [c]:** 1,597-2,167 a year, mean **1,850**, not 2,500 (six years, peers by SIC-2). The busiest 25 days hold 19%; only 6% are "wet" through the opening bucket alone.
- 40% of the trades are in ranks 501-700: a round trip is about 5. Make the closing auction the *main* exit (saves about half a bp).
- The nearest evidence, FL82's heavy days (4.5 against 2.0) [m], is about names that were heavy, *not* names that had stopped. **Add to the kill rule: must beat control (b), still wet, by 1.5.**
- 20% fire at 11:30, where "wet" is only 09:30-10:30, an ordinary busy opening. Report by mark; one variant from 12:30.
- Inputs are known in time; codable (`D.rvol`, `D.linked("corr", 5)`); 11,000 trades decide a difference of 2 bp.

## AF-02 · Toronto shows its hand at 15:40: DROP
- **Its model failed its own control.** PF4 earns 7.3; the same rule on the minutes *before* publication 6.0; at market 1.5 [m]. The money is in the limit, not in the announcement.
- **Count [c]:** 198-310 signals a year (2013-2017) before the peer, fund and news filters. PF4 filled 40%: about **100 fills**, not 200-400. PF4's error is 3.0 on 8,261 trades; on 600 fills it is at least 6, so 7 bp can't be told from zero.
- **Not codable as written:** `sic2` is missing for 78 of the 82 filers and their sector is empty; oil / miners / rest needs a list by hand.
- **Not tradable since 2021** (the thesis says so); today's version is another trade.

## AF-03 · The leveraged fund that is larger than its pond: REPAIR
- **Count [c], real move to 15:30:** 987 fund-days, 165 a year, 59% GDX. Two thirds are already TS2 trades (over 1 sigma), so the comparison is TS2's 4.8, not 8.7.
- **Evidence against, not cited:** FL2 sorted members by a pressure stand-in: -0.1 [m]. Dollar volume isn't assets; it swells with volatility.
- **The clean test is too weak.** TS2's error implies about 52 bp a trade. XBI has 200 trades and 322 placebo days: error of the difference 4.7. "Within 2 bp" is a coin toss.
- **Repaired rule:** same trigger, out in the closing auction. Judge the dose: *all* days over 1.5% in the six funds, thirds of (ratio x move) with cut-offs from the fund's earlier sessions; pooled top less bottom third must exceed 4, positive in GDX and in
  the rest. Show the trades TS2 doesn't have.

## AF-04 · With the seller, never with the buyer: REPAIR
- **Look-ahead.** The 48.0 of the 400/600 leavers rests on a date *found afterwards on the tape* (largest auction within 12 sessions; `r4_index.py` says so). "Known the evening before" is false for that part in our data.
  S&P 500 leavers read from headlines gave 26.4, t 1.4 [m], against the quoted 42.6.
- **Count:** equal-weight sold side 190 a year, momentum 113, share cuts about 125 [g], S&P 500 changes about 20: 430 before the 10% filter. Equal weight and share cuts fall on the *same* four closes: some 36 list dates in six years.
- FL46's 11.1 was long against short, unhedged; the bought side may have earned half of it.
- **Repaired rule:** 14:00 (where FL46 and FL47 were measured) to the closing auction: short the sold side of FL46 (S&P 500), FL47 (momentum) and FL45 (cuts over 1%), one trade per name, sector hedge. S&P 500 leavers and additions short on
  `last_before`, as a separate line. **Leave the 400/600 out** until the effective date is parsed from the announcement. Controls: the bought side; the same names on the next ordinary expiry. Errors by date. Killed if sold less bought is under 5.

## AF-05 · Three settlements before four o'clock: REPAIR (one market left)
- **Two of three legs have failed relatives:** GLD jumps, GDX follows -3.3; bond shock into rate-sensitive funds 0.1; fading the gold and Treasury settlements 0.9 and -0.2 [m].
- **No room [c]:** the *whole* move TLT implies in XLU and IYR is 0.5-9 bp (median by year), on an unstable beta.
- **Count [c]:** with the lag filter 66 XLE, 41 GDX, 90 XLU and 92 IYR trades in six years: 48 a year, not 80.
- **Repaired rule:** FL89 with the other sign: USO over 1.5 units 14:00-14:30, XLE *with* it at 14:31, out 15:15, no lag filter, no hedge (165 trades in six years); XOP and OIH apart. Control 11:00-11:30 and 12:00-12:30.
  The sign was chosen on 2012-2017, so only 2018-2021 counts. Probably noise.

## AF-06 · The reversal list at each name's own minute: DROP, one line inside AF-01
- **It is a filter that throws out the better part.** Proxy for PF23's list (5% tails of the residual at 13:00, cheap list, no news, 2014 / 2016) [c]: 5% had dried before 13:00; 33% / 31% are wet at 13:00, and only **16%** of those
  dry by 15:00. So about 1,000 trades a year change their minute, not 3,000-5,000, and a quarter of the book is *dropped*: the heavy names, which pay 4.5 against 1.8 on light days in FL82 [m].
- 1.5 bp on a tenth of the trades moves the book by 0.15. In AF-01: names on both lists, own minute against 13:00, paired.

## AF-07 · Wet and dry in the funds: DROP
- **Count [c]:** the ten cheap funds give **34-62 trades a year**, not 150-250; all funds 167.
- Funds don't come back in the afternoon: TS8 -0.7, to the close -2.5, volume control -1.0 [m]. If AF-01 works, run it once on the funds.

## AF-08 · The first print prices the industry: REPAIR
- **The build is smaller than stated [c]:** all 537 offerings have a first-day daily bar whose open is the first print. Only the minute is missing. The offer price is public the evening before.
- **Objection:** only a few percent of the surprise is about the industry: a pop of 20% may be worth 10-20 bp [g]. Peers sit in ranks 500-1500: cost about 7.
- **Repaired rule, stage 1, no minute bars:** enter the five peers at 13:00 (nearly every offering trades by then [g]; later ones are removed at stage 2). Surprise = daily open over offer less the mean of the last ten, beyond 10%. Out in the
  closing auction. One equal basket per offering, errors by day. Stage 2 (vendor minutes) only if stage 1 shows over 5 in either direction. Controls: same peers the day before; offerings without surprise.

## AF-09 · Both sides where the volume is certain: REPAIR
- **Part (b) is dangerous.** Its nearest measured cell, plain days with a large expected auction, *lost* 88.6 on 137 fills [m]; three swollen evenings running may be a deal or a spin-off. I count 6-9 candidates an evening [c], not 13.
- **Part (c)** nearly is CF38, whose expectation already holds the name's own last such dates. Its bar is 9.2, not 3.3.
- **Part (a)** is new and clean, with some 100 fills a year if one name-evening in ten fills [g].
- **Repaired rule:** (a) as written is the main variant; (c) against the *remaining* names of the same dates; (b) only without story or 8-K in ten sessions. Decide at 15:43, not 15:44: the cut-off is 15:45. Report fills with news before the next open.
  Killed if (a) is under 6 on 2018-2021.

## AF-10 · Home is closed: DROP
- About five Canadian-only holidays x 50 names x a third over one unit x no news: **60 trades** a year on 30 evenings in *six* years; HYG and LQD add about five [g]. Not 250.
- With 30 clusters the error is about 7 bp [g]; 8 bp can't be seen. The exit at 10:00 pays the dearest half hour.

## AF-11 · Toronto shows New York's hand: DROP
- 2-3 bp at 1.2-2: at best 1 net. FL9, the same idea with New York's own numbers, pays 0.4 [m]. Energy names just suffice (median 14 in 2012, 8 in 2017 [c]), again by a hand-made list. Dead live since 2021.

## AF-12 · The client who didn't come: DROP
- **Count [c]:** 1,280-1,620 a year after all filters; quantity isn't the problem.
- The parents are weak: FL11 1.6 to the open, 1.1 to the next close [m], and the thesis exits at the close. An honest 3.5 pays 3.7. Revive only if AF-01 beats its controls: it is the same claim over evenings.

## AF-13 · No regular client on the eve of results: KEEP as a filter
- `M.due` is known in time. Test on stored FL7 and PF13 trades; some 8,000 skipped trades can separate 0.7 from 2.2. It is worth about 0.05 bp to its books: a line, not a slot.

## Order
AF-01, AF-04, AF-03, AF-08 (stage 1), AF-09 (a); AF-05 and AF-13 when a run is free.
