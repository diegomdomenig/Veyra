# outside: facts about companies that are not in their reports or prices

Gross Sharpe, unsmoothed, 2012-2023, neutral to industry, beta, volatility and size, unless said otherwise. "Own" = my own scripts; every cell looked at is counted at the end of each cycle. Book: $1 million (owner's decision of 2027-01-02).

## What I believe now

(after cycle 5; in-sample 2012-2023 only)

1. **Stocks whose Wikipedia page is read more than usual do better for weeks and months** (fairly sure it is there; less sure of the size). Simple form #837, the last 14 days against the 182 before: 1.49 gross, 0.89 net at $1M, positive in every year, 2020-23 1.96, nearly all of it in the two liquid thirds. Its look-ahead check in the lab is still pending; my own rebuild gives the same score.
2. **I had expected the opposite sign.** The direction and the windows were learned from these same years. Count on about 1.2 gross and 0.6 net rather than 1.5 and 0.9 (a guess, not a measurement).
3. **Why: half sure that readers are customers.** For: growth of readers goes with sales reported next, a quarter of the slow gain falls on release days, nothing is given back, it is not volume, news or past returns. Against: the link with the *change* of sales growth is tiny (rank correlation 0.02), and workday readers are no better than weekend readers.
4. It moves with nothing else we have: correlation 0.14 with #395, 0.24 with #484, 0.06 with #501, 0.02 with #476.
5. Fresh crowds are stronger before costs (7 days: 1.56) but turn over 34% a day and don't pay for it unsmoothed.
6. **Dead: patents** (links between companies, output, citations, grants), **money of the state, lobbying.** Nothing tradable seen after approvals, recalls, defense contracts and trades in Congress.
7. Open, weak: drug makers that began a trial of phase 3 (#1043, 0.69, but 85% from ten names); large moves by the number of readers (#1041, 0.58).
8. Not tested: economic series, purchases between industries, side-effect reports (only 11 to 22 stocks a year).

36 tests in the lab, all listed below. Own looks: about 100 scores or parts of scores and about 650 cells of event tables, all on 2012-2023. Three small counts of table rows (no prices) ran outside `own.py` by mistake.

## Cycle 1: what is there, and a first look at the two broad sources

**Before any price** (written 11:05). Of some fifteen sources I expect most from those with a reason, daily or weekly news and many stocks:

| | Source | Reason | Direction | Horizon | What would prove me wrong |
|---|---|---|---|---|---|
| W1 | Wikipedia page views against the same weekday of the 8 weeks before | a sudden crowd of private people buys what it reads about | sell the crowd | 1 to 20 days | news articles above normal do the same |
| W2 | the same, together with the move of the day | a move with a crowd is made by private people | not sure (resid: a move with private buyers stays) | days | no difference |
| W3 | views of a quarter against the year before | customers, not traders: sales to come | buy growth | months, paid on release days | nothing on release days |
| T1 | companies with patents in the same classes | news for one is news for the other, across industries, and nobody reads patents | follow the peers' own moves | weeks | random patent owners do the same, or nothing left after #395 (similar texts) |
| G1 | contracts of the defense department (17:00 each day, until 2021), large against market value | small companies are not followed that evening | buy | days | move over by the next open |
| G2 | federal spending on a company over a year against the year before | sales to come, seen before the report | buy growth | months, paid on release days | nothing on release days |
| E | approvals, recalls, trials, purchases by members of Congress | first look only | see script | | |

**First tests** (close unless said; all 11 sent are shown):

| Test | | Sharpe (t) | 12-17 | 18-23 | 20-23 | turnover |
|---|---|---|---|---|---|---|
| 588 | sell the crowd, latest day | -1.19 (-3.8) | -0.56 | -1.64 | -1.89 | 98% |
| 589 | the same at the open | -0.95 (-3.3) | -0.31 | -1.39 | -1.71 | 99% |
| 590 | sell the crowd, 5 sessions | **-1.54 (-5.1)** | -1.44 | -1.66 | -2.07 | 35% |
| 591 | control: news articles above normal, sold | 0.41 (1.1) | 0.83 | 0.09 | 0.45 | 34% |
| 592 | growth of views in a year, bought | 0.60 (2.1) | 0.46 | 0.72 | 0.82 | 3% |
| 593 | control: few readers for its size, bought | -0.05 | -0.03 | -0.07 | -0.09 | 2% |
| 594 | moves of technology peers | 0.58 (1.7) | 0.43 | 0.69 | 0.92 | 21% |
| 595 | only peers of another industry | 0.52 (1.6) | 0.57 | 0.50 | 0.52 | 21% |
| 596 | only larger peers | 0.95 (2.7) | 0.60 | 1.23 | 1.47 | 21% |
| 597 | control: random patent owners | 0.31 (1.0) | 0.12 | 0.46 | 0.62 | 23% |
| 598 | technology peers, months 2 to 12 | 0.53 (1.8) | 0.81 | 0.31 | 0.25 | 9% |

- **I was wrong on W1, and clearly**: after more readers than usual a stock does *better*, not worse. Negative in no half, 11 of 12 years, and made in the two liquid thirds. News articles don't do it. The side that earns is the crowded one.
- **T1 is refuted**: after the five nearest lab alphas nothing is left (-0.20, -0.06, 0.08). Whom patents tie together similar texts tie as well. Dropped.

## Cycle 2: why do stocks rise after many readers?

Expected before the test (11:10): (1) if it is only the high-volume premium, the control with volume is as good and the rest is nothing; (2) if it is the premium around releases, the quiet weeks show nothing; (3) readers at work against readers at home; (4) if it is growing interest, the slow form holds. I think (3), people at work, 50%; volume 25%.

**Coverage in our universe** (stock-days a year; stocks a year; share of these stocks gone by the end of 2023, against 0.38 of all members in 2012 and 0.13 in 2020):

| Source | Stock-days | Stocks | Gone 2012 / 2020 | Date and holes |
|---|---|---|---|---|
| Wikipedia views | 310,000 | 1,270-1,370 (60% of members) | 0.31 / 0.08-0.10 | posted in the night; the way of counting changes in May 2015 (robots out, phones in): never compare across; 7 days missing |
| patents granted | 26,000 | 950-1,160 | 0.36 / 0.14 | the day itself |
| federal spending | 16,000 | 460-600 | 0.29 / 0.11 | 90 days late for defense; **the table ends in early 2022**; amounts are as corrected later |
| lobbying | 7,000 | 870-980 | 0.33 / 0.13 | good; quarterly |
| Congress trades | 2,000-3,900 | 450-900 | 0.25 / 0.04 | begins in 2014; reports of departed senators are missing |
| trials posted | 1,500-1,900 | 130-210 | 0.47 / 0.19 | most columns are today's |
| DoD contracts | 1,000 | 94-127 | 0.28 / 0.10 | ends December 2021 |
| 510(k) / device recalls / new drugs / first PMA | 440 / 290 / 31 / 12 | 65 / 47 / 20 / 9 | | few; new drugs rest on 102 stocks in 12 years |

**Results of cycle 2** (tests 615-622, buy when many read):

| Test | | Sharpe (t) | 12-17 | 18-23 | 20-23 | turnover | net $1M, best |
|---|---|---|---|---|---|---|---|
| 615 | mean of 7 days | 1.56 (5.2) | 1.44 | 1.69 | 2.07 | 34% | 0.86 (half-life 60) |
| 616 | without volume, news, size of moves | 1.63 (5.4) | 1.64 | 1.67 | 2.23 | 35% | 0.85 |
| 617 | control: dollar volume | -0.42 | -0.53 | -0.38 | -0.73 | 33% | |
| 618 | Monday to Friday only | 1.47 (5.0) | 1.29 | 1.64 | 1.99 | 37% | 0.82 |
| 619 | weekend only | 1.15 (3.8) | 0.94 | 1.33 | 1.75 | 24% | 0.71 |
| 620 | quiet weeks only (6 to 50 sessions after a release) | 0.96 (3.4) | 0.91 | 1.02 | 1.35 | 38% | 0.68 |
| 622 | 28 days against the 182 before | 1.19 (4.1) | 0.92 | 1.41 | 1.61 | 10% | 0.78 |

- **Not volume, not news, not large moves** (616, 617): readers say something of their own. 1.58 after momentum and reversal, 1.57 after styles.
- **Readers at work and at home say about the same** (two days of weekend are as good per day as five of work). My favourite reason, professionals, is not supported.
- **Not only around releases**: the quiet weeks alone have 0.96.
- **Own event table** (`c2_why.py`, 9 ranks x 5 windows and splits, about 130 cells): monotone from rank 0.2 up, the gain goes on for months and is not given back (top tenth against the middle: +5 bp in days 1-5, +15 in 21-63, +25 in 63-126). Private investors buy *before and during* the crowd (their net share is highest 5 to 10 days before the count), not after. So it is not a push that comes back: W1's reason is dead on both counts.

**Dropped** (first looks): new drugs, new uses, generics, devices, recalls, trials, contracts of the defense department, trades in Congress: 20 kinds at both auctions, about 170 cells of own event tables, largest t in the expected direction 3.0 (phase 3 trials posted, days 21-63; without the ten best names nothing). As many cells give that by luck. The reaction to approvals (-114 bp in the session of the news, the larger since 2018) is over when one can trade. Money of the state #661-664: 0.27, 0.11, 0.27, level -0.06; lobbying #665: 0.05. The lists are too slow (90 days for defense) or already in the price.

## Cycle 3: what the readers know

Question: is it trading interest or business interest? If readers are customers, growth of views must go with the sales reported next, and the slow form must earn on release days. Expected: yes for the slow form, no for the week's crowd.

Own scripts `c3_forms`, `c4_where`, `c5_release`, `c7_grid` (12 forms, 11 smoothed or mixed ones, a map of 16 window pairs, 2 x 17 splits, release tables of about 180 cells):

- **The slow form earns on release days**: 1.4% of its gross, 26% of its gain (14 bp a day per unit, Sharpe of this part alone 0.96, both halves 0.94 and 1.00). The week's crowd earns in the five days after a release (9% of gross, 35% of the gain).
- **Readers go with sales to come**: rank correlation of views against a year ago with the growth of sales reported next 0.18 (t 16, 38 quarters), but growth already known has 0.165; of 28 days against 182 with the *change* of growth 0.021 (t 3.0), with the reaction 0.016 (t 3.2). Small, in the right direction. Before a release the upper third of readers' growth is followed by +21 bp on the day, the lowest tenth by -10.
- **Not the season**: last year's pattern says nothing (-0.09, 0.16); scaling by the page's own noise adds nothing.
- **Map of windows** (gross Sharpe; last 7, 14, 28, 56 days against the 56, 91, 182, 364 before):

| | 56 | 91 | 182 | 364 |
|---|---|---|---|---|
| 7 | 1.55 | 1.54 | 1.70 | 1.64 |
| 14 | 1.27 | 1.40 | 1.54 | 1.51 |
| 28 | 1.09 | 1.12 | 1.23 | 1.24 |
| 56 | 0.64 | 0.87 | 1.04 | 1.01 |

Smooth: the fresher the better, the longer the past the better. I take 14 against 182, a middle and not the best.

## Cycle 4: the simple form, its parts and its controls

| Test | | Sharpe (t) | 12-17 | 18-23 | 20-23 | turnover | net $1M, best |
|---|---|---|---|---|---|---|---|
| **837** | **readers of 14 days against 182** | **1.49 (5.1)** | 1.12 | 1.79 | 1.96 | 16% | 0.89 (half-life 20) |
| 838 | without past returns and volume | 1.40 (4.8) | 0.96 | 1.74 | 2.11 | 17% | 0.70 |
| 839 | readers of 20 companies with similar reports, without the own | 0.82 (2.8) | 0.28 | 1.25 | 1.33 | 14% | 0.47 |
| 840 | workdays less weekend | 0.25 | 0.00 | 0.43 | 0.63 | 22% | |
| 847 | own and similar companies' together | 1.25 (4.3) | 0.65 | 1.71 | 1.82 | 15% | 0.81 |
| 848 | 14 against 364 | 1.41 (4.9) | 1.11 | 1.67 | 1.96 | 14% | 0.87 |
| 779-781 | patents per research dollar, citations, grants against the year before | 0.02, -0.48, -0.39 | | | | | |

- #837 is positive in all twelve years (lowest 0.4), 95% of the gain from the two liquid thirds, top ten names 5%, 1.51 after styles. The gain is on the long side (1.73 against 0.09).
- It is not people who saw the price rise (838). Similar companies' readers say something (0.82) but adding them makes it no better.
- **Patents are dead** in all forms: links (#594-598), output, citations, grants. No more of it.
- The date of the views is right (own check): |move| of a session goes with the views of the same calendar day and the next (0.10, 0.07) and hardly with the day before (0.03).

**Trying to break #837** (own, `c8_match`, `c10_gone`: 17 variants of the score, 12 x 4 event cells; gross Sharpe of my copy of the book, which gives 1.53 for the lab's 1.49):

| Variant | Sharpe | 18-23 |
|---|---|---|
| known one session later than assumed | 1.49 | 1.76 |
| known 5 / 21 sessions later | 1.01 / 0.88 | 1.21 / 0.96 |
| only the page itself, without redirects | 1.36 | 1.60 |
| desktop site only (one definition over all years) | 1.38 | 1.62 |
| pages with 50 readers a day and more / fewer | 1.42 / 0.64 | 1.75 / 0.82 |
| matched by CIK or ISIN / by ticker or name | 1.47 / 0.82 | 1.85 / 0.90 |
| pages that existed in early 2012 | 1.11 | 1.23 |
| stocks without a page in the middle instead of left out | 1.47 | 1.71 |
| stocks in a known deal left out | 1.50 | 1.79 |
| companies still there at the end of 2023 / gone | 1.47 / **0.23** | 1.93 / **0.03** |

- The last line looked like a fault of matching with today's knowledge. It is not, as far as I can see: among companies that were *bought*, before the deal, many readers are worth as much as among those still there (days 21-63: 124 bp against 45 for few readers). Only among those that *failed* a crowd means nothing (people read about the trouble), and they fall whatever the readers do.
- What remains open: the map from page to stock was made from Wikidata as it is today. Dates of names and identifiers are respected, but a page that was deleted is missing. I see no way in which that would favour stocks with *growing* readers.

## Cycle 5: large moves, and trials of phase 3

Question: when a stock makes a large move of its own, does it matter how many look it up? Prediction before the table: after falls with many readers a stock recovers more than after falls with few.

Own event table (`c9_crowdfall`, 16 rows x 4 windows), sum of days 2 to 63 in bp, many readers against few:

| | fell 3-5 sd | fell > 5 | rose 3-5 | rose > 5 |
|---|---|---|---|---|
| no release | 144 / 27 | 137 / 68 | 40 / -20 | 69 / -152 |
| release | 74 / 22 | 50 / -6 | 65 / 45 | 191 / 70 |

Eight pairs of eight in the same direction, falls as predicted; single cells have t of 1 to 3.7. So readers count for more where something happened. About 870 such moves a year with many readers, 1,300 with few. As an alpha it is much less than the table promised:

| Test | | Sharpe (t) | 12-17 | 18-23 | 20-23 | turnover | net $1M, best |
|---|---|---|---|---|---|---|---|
| 1041 | large own moves by their readers, held 63 sessions | 0.58 (2.1) | 0.44 | 0.70 | 0.85 | 7% | 0.38 |
| 1042 | control: the same by the sign of the move | -0.20 | 0.31 | -0.49 | -0.72 | 7% | |
| 1043 | drug makers that began a trial of phase 3 in 126 sessions | 0.69 (2.3) | 0.18 | 1.13 | 0.91 | 4% | 0.63 |
| 1044 | control: trials of other phases | 0.29 | 0.54 | 0.04 | 0.04 | 4% | |

- Readers do decide something after large moves, but #837 in all stocks is the better use of them.
- Phase 3 came from the largest t of the first event table, so it is a second look at the same years, and REGN, LLY, VRTX and seven others make 85% of it. Not a candidate.

**Rebuild of #837** (`c11_rebuild`, straight from the clean table, other code, no help of the lab for the dates): correlation 1.0 in every year; tables cut before the day give the same row on 2014-03-12 and 2018-08-09. A third cut (2022-11-02) stopped for lack of memory and is not checked.

## Next questions

1. Pages of *products and brands*, not only of companies: most sales are made under other names. Needs a map from product to company with dates.
2. Readers of the company in other languages, and the same count from a second source (searches), to see whether it is readers or Wikipedia.
3. Does the readers' growth foretell the surprise in cash or only in sales? Then it could be joined to the release alphas.



# Round 2b: more on readers (begun 2027-01-02, 12:15)

## Cycle 6: what exactly do readers know before a release? (written before any look)

| | Question | I expect | Wrong if |
|---|---|---|---|
| a | growth of readers (14 days to 182, day before the release) against: surprise in cash as in #476, surprise in sales (growth of the quarter less the growth of the quarter before), the move | sales yes, small (rank correlation 0.02 to 0.04), **cash no** | cash as strong as sales |
| b | #837 held only from 15 sessions before the release that is due (date of the same release a year ago plus 364 days) until it is out; control: all other days | gain per dollar held about twice that of the other days, but less Sharpe than #837, as most of the gain lies outside | the window alone has the Sharpe of #837 |
| c | #502, from the second session on given up where readers' growth is against it; control: given up where it agrees | no gain over #502: readers and cash are unrelated (0.02) | filter beats #502 and its control by more than 0.2 in both halves |

The yardstick for b and c is always #837 and #502 held side by side.

### What came out

**a. Readers foretell sales, not cash.** Rank of readers' growth on the day before the release against the rank of what the release brings, within the industry, past return and the last known growth of sales held constant (t over quarters):

| Outcome | All | 12-17 | 18-23 | 20-23 |
|---|---|---|---|---|
| growth of sales | 0.017 (4.1) | 0.020 | 0.014 | 0.013 |
| **surprise in sales** | **0.021 (4.5)** | 0.022 (3.0) | 0.020 (3.4) | 0.024 (3.0) |
| **surprise in cash, as in #476** | **-0.001 (-0.2)** | -0.001 | -0.002 | 0.003 |
| change of profit | 0.001 | | | |
| gross profit over assets | 0.009 (1.4) | | | |
| move on the release | 0.009 (2.0) | 0.012 (1.9) | 0.007 (1.0) | 0.012 (1.2) |
| move of the five sessions after | 0.006 (1.2) | | | |

As expected. Not as expected: the link to the surprise in sales is **weaker for consumer companies** (0.013, t 1.0) than for all others (0.023, t 5.1), and weaker for pages with more than 200 readers a day (0.014) than for small ones (0.025). "Readers are customers" is therefore not the reason, or not the only one. All these numbers are small: 0.02 of rank correlation. 7 outcomes in 2 forms and 3 outcomes in 4 groups, 26 rows with 4 periods each.

**b. Only the weeks before a release: adds nothing.**

| Test | | Sharpe (t) | 12-17 | 18-23 | 20-23 | Turnover | Net at $1M, best |
|---|---|---|---|---|---|---|---|
| 1057 | #837 from 21 days before the release that is due until it is out | 0.66 (2.2) | 0.52 | 0.77 | 0.89 | 35% | 0.70 |
| 1058 | control: all other days | 1.26 (4.3) | 0.82 | 1.59 | 1.55 | 22% | 0.71 |
| 837 | both | 1.49 (5.1) | 1.12 | 1.79 | 1.96 | 16% | 0.89 |

A unit of money earns 1.9% a year in the window and 1.8% outside: my "twice as much" was wrong. After #837 the window has 0.06 left. The gain of readers is not a bet on releases.

**c. Readers as a filter on #502: nothing that the two side by side don't give.**

| | Sharpe | 12-17 | 18-23 | 20-23 | Net at $1M, best |
|---|---|---|---|---|---|
| 502 | 3.70 | 4.47 | 3.18 | 2.58 | 1.66 |
| 1059: given up from the second session where readers are against it | 3.94 | 4.70 | 3.39 | 2.77 | 1.49 |
| 1060, control: given up where readers agree | 3.61 | 4.49 | 2.96 | 2.37 | 1.11 |
| **502 and 837 side by side, risk 2 to 1** | **3.96** | 4.59 | 3.61 | 3.16 | |
| 502 and 837 side by side, equal risk | 3.65 | 4.19 | 3.43 | 3.12 | |

The filter beats #502 (0.23 and 0.21 in the halves) and its control (0.21 and 0.43), just over my mark. But after #502 and #837 it has 0.67 left, all of it before 2018 (1.47, then 0.11, and -0.24 in 2020-23), and after costs it is worse than #502 alone. Two weights were tried for the side-by-side book. The two have a correlation of 0.01: **hold both, don't mix them.**

## Cycle 7: how much of #837 rests on companies that left and on pages made later (written before any look)

Split of the daily gain of the real book (weights of all stocks together, not a new ranking in each group as in cycle 4) by fate: still there, bought, failed. Then #837 with only those pages that had readers for 196 days before, and those present from 2012 on: a page is counted from the first day on which it shows views, so a page made later can't count before it was made unless its title had readers as an error page. I look for such starts: few views, then a jump.

### What came out

My own copy of #837 (1.53), its real book with the weights of all stocks together. What became of a company is known only today: this explains, it can't be traded.

| Became of it by the end of 2023 | Share of the money | Share of the gain | 12-17 | 18-23 | 20-23 | Gain per unit held, a year |
|---|---|---|---|---|---|---|
| still there | 83% | 87% | 53% | 100% | 96% | 2.4% (t 5.0) |
| bought | 14% | 14% | 33% | 7% | 9% | 2.3% (t 2.2) |
| gone otherwise (failed, delisted) | 3% | -2% | 14% | -7% | -4% | -1.0% (t -0.4) |

**The gain does not come from companies that left: 12% of it with 17% of the money.** In 2012-2017 it was 47%. Failed companies cost a little since 2018, though they have hardly any weight.

**The map of pages is thinner for companies that left.** Share of the members of the universe with a score: in every year some 62% to 71% of those still there at the end of 2023, and 41% to 52% of those gone by then. The map was made today: a page deleted after the company went is missing. I can't count such pages with what we have on disk (no dates of creation or deletion). The bought companies that are in the map earn per unit what the others earn, so more of them should change little. The failed ones are the real risk: since 2018 they have cost some 14% a year on 2% of the money, 0.3% a year of a gain of about 3%. If the map lacks as many of them as it has, that is another tenth of the gain; this is a guess, not a measurement.

**Pages that were made later:**

| Pages | Stocks with a score, 2013 / 2023 | Sharpe | 12-17 | 18-23 | 20-23 | Net at $1M (copy, no smoothing) |
|---|---|---|---|---|---|---|
| all | 1,256 / 1,218 | 1.53 | 1.15 | 1.83 | 2.09 | 0.79 |
| **only from 196 days after the page came to life** | 1,211 / 1,214 | **1.52** | 1.10 | 1.85 | 2.10 | 0.77 |
| only pages that were there in January 2012 | 1,175 / 847 | 0.97 | 0.86 | 1.08 | 1.46 | 0.16 |
| only pages that came later | 81 / 371 | 1.22 | 0.58 | 1.79 | 1.89 | 0.44 |
| without pages under 5 readers a day | 1,143 / 1,198 | 1.55 | 1.17 | 1.86 | 2.10 | 0.82 |

"Came to life": the first day with views, or a jump from under 4 a day to more than seven times as much that lasted; 121 of 1,847 pages have such a jump, spread evenly over the years. #837 needs 196 days of views anyway, so the rule takes out next to nothing: **no score rests on a page that did not exist.** But the newer pages are worth more per stock: with those of January 2012 alone a third of the Sharpe is lost (fewer stocks, and no young companies). Pages made later belong to companies listed later, where readers say more. That is no look ahead as long as the page is counted from its first day, which it is. 5 books looked at.

## Cycle 8: pages of products and brands (written before any look)

Source: page views by day from July 2015 to December 2023 (public interface of Wikimedia), 150 to 300 consumer companies, client name generic, at most 5 requests a second. Owner only from the day that is documented; what has no date is left out and counted. Coverage and survivorship first, then returns. I expect growth of product readers to go with sales more than growth of the company page does, and to earn something where the company page has few readers. With eight years and about 200 stocks a t of 2 is the most one can hope for: the relation to sales decides more than the Sharpe.

**How it is built (fixed at 12:50, before any sales or return).** 577 consumer companies were in the universe at some time from June 2015 to 2023 (industry code: food, clothes, household goods, cars, toys, shops, restaurants, travel, media, leisure; software and services set apart); 343 have an item in Wikidata. Wikidata links them to 4,948 items with an English page: products, brands, chains, subsidiaries, stations.

- **The owner is dated by the company's own 10-K.** A page counts for a company from the day after a 10-K is known that names it (a one-word name twice, capital letters as written), for 460 days, and not after the end date in Wikidata where there is one. 1,501 of 4,965 pairs are dated this way, another 288 only by a start date in Wikidata; **3,176 pairs have no date and are left out**. Pairs dated by Wikidata alone are left out too: these are mostly television stations and foreign subsidiaries.
- **Which pages:** of each 10-K the three that it names most often. So the choice is made with what was known then. That gives 649 pages of 189 companies.
- The public interface lets a client without contact address have 10 requests a minute, so more pages would have taken hours. Names and links are as Wikidata has them today: a brand that nobody entered, or whose company left, is missing.
- A page counts once it has 196 days of views, with at least 5 a day.
- Three forms, no others: (1) readers of all pages together, last 14 days against the 182 before; (2) the typical page, mean of the logs, same days; (3) all readers, last 28 days against the same days a year before (season). Yardstick: the company's own page (#837) on the same stocks.
