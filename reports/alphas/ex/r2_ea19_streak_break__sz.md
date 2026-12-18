# r2_ea19_streak_break__sz

EA19: the first miss after a run of K >= 4 consensus EPS beats scores -min(K, 8)/8, the first beat after K >= 3 misses +min(K, 8)/8 (K counts at most 16 earlier releases), from the release's known session, against 0 for the rest of the universe; times min(|SZ|, 3) (EA1's scaled surprise); held 42 sessions.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.24** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.19 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.21 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 185% / 32% / 72% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 1.96 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.40 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 0.15% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 70% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.33 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.13 | 0.04 |
| residual Sharpe after momentum and reversal | 0.19 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.28 |
| rank IC x 100 | 0.35 | 0.23 |
| IC t-stat | 1.96 | 1.39 |
| P&L t-stat, gross, unsmoothed | -0.40 | 0.11 |
| Sharpe, gross, best-net half-life | 0.24 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.05 |
| best-net half-life | 20 | 20 |
| style R² | 0.04 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.24 | **0.19** | 0.04 | 0.01 | 0.01 |
| unsmoothed (h0) | -0.13 | -0.20 | 0.01 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | 0.09 | -0.01 | -0.02 | 0.01 | 0.08 | -0.02 | -0.08 | 0.07 | -0.03 | 0.00 | -0.08 | 0.04 | 0.01 | 0.04 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | -0.13 | -1.65% | 1.21% | 9.6% |
| 2 | -0.74 | -0.22 | -1.53% | 0.89% | 7.1% |
| 5 | -0.66 | -0.19 | -1.36% | 0.76% | 6.1% |
| 10 | -0.20 | 0.13 | -0.43% | 0.50% | 4.0% |
| 20 | -0.08 | 0.24 | -0.16% | 0.42% | 3.3% |
| 40 | -0.19 | 0.13 | -0.33% | 0.35% | 2.8% |
| 60 | -0.34 | -0.03 | -0.57% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.32 | 0.35 | 0.35 | 0.40 | 0.39 | 0.28 | 0.33 | 0.45 | 0.45 | 0.38 | 0.36 | 0.27 | 0.32 | 0.24 | 0.26 | 0.24 | 0.24 | 0.10 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.61 | -0.83 | -1.11 | 0.48 | 0.01 | -0.83 | -1.11 |
| 2014 | 0.62 | -0.24 | -0.66 | 0.59 | -0.25 | -0.24 | -0.66 |
| 2015 | -0.19 | -0.83 | -1.14 | 0.60 | -0.08 | -0.83 | -1.14 |
| 2016 | 0.01 | 0.49 | 0.15 | -0.05 | -0.72 | 0.49 | 0.15 |
| 2017 | 0.74 | -0.89 | -1.31 | -0.72 | -1.59 | -0.89 | -1.31 |
| 2018 | 0.55 | 0.55 | 0.24 | -0.52 | -1.23 | 0.55 | 0.24 |
| 2019 | 1.18 | -0.02 | -0.42 | 0.77 | -0.05 | -0.02 | -0.42 |
| 2020 | -0.08 | 0.95 | 0.64 | -1.45 | -2.04 | 0.95 | 0.64 |
| 2021 | 0.43 | 2.00 | 1.70 | -0.10 | -0.85 | 2.00 | 1.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.24

- Top 1% of name-days: 185% of the gross P&L (32% of the absolute contributions); top 10 names: 72%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.40% against 0.47%).
- Against the market: long side 0.32% a year (Sharpe 0.21), short side 0.15% (Sharpe 0.09; positive = its names lagged the market); long share 68%. Raw: long 6.25%, short -5.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -90% | -0.42% | -0.32 | 0.28 |
| mid | 52% | 0.25% | 0.17 | 0.29 |
| high | 138% | 0.65% | 0.59 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | 0.151% | 32.0% | 588 |
| BCEI@2011-12-15 |  | -0.110% | -23.4% | 1428 |
| X@2004-01-02 | X | 0.108% | 22.8% | 2124 |
| GPAC@2015-10-29 | PRPL | -0.098% | -20.8% | 442 |
| OSUR@2004-01-02 | OSUR | -0.083% | -17.7% | 1177 |
| TSLA@2010-06-29 | TSLA | 0.079% | 16.8% | 2124 |
| ABX@2004-01-02 | GOLD | 0.077% | 16.4% | 2124 |
| AVM@2004-01-02 |  | 0.076% | 16.2% | 1851 |
| PCR@2004-01-02 | TPC | 0.074% | 15.7% | 2124 |
| BWLD@2004-01-02 |  | 0.067% | 14.3% | 1157 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00740 | 65.4% | -0.4837% | -10.3% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00629 | -72.3% | -0.4550% | -9.7% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | 0.00865 | 50.9% | 0.4402% | 9.3% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.00848 | -49.7% | -0.4211% | -8.9% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | -0.00824 | -45.4% | 0.3743% | 8.0% |  |
| 2018-02-02 | PI@2016-07-21 | PI | -0.00793 | -46.8% | 0.3713% | 7.9% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00484 | -75.5% | 0.3654% | 7.8% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | -0.00719 | 50.1% | -0.3602% | -7.7% |  |
| 2021-02-09 | TLRY@2018-07-19 | TLRY | 0.00880 | 40.7% | 0.3584% | 7.6% |  |
| 2015-02-06 | RENT@2004-01-02 | RENT | -0.01207 | -29.7% | 0.3582% | 7.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.13

- Top 1% of name-days: 141% of the gross P&L (40% of the absolute contributions); top 10 names: -66%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.21% against -0.27%).
- Against the market: long side 0.46% a year (Sharpe 0.26), short side -0.72% (Sharpe -0.39; positive = its names lagged the market); long share -178%. Raw: long 5.49%, short -5.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 284% | -0.75% | -0.52 | 0.23 |
| mid | 75% | -0.20% | -0.13 | 0.24 |
| high | -259% | 0.69% | 0.61 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | 0.104% | -39.2% | 1770 |
| NKTR@2004-01-02 | NKTR | 0.100% | -37.8% | 1770 |
| GPAC@2015-10-29 | PRPL | -0.100% | 37.7% | 377 |
| CVT@2013-08-09 |  | -0.099% | 37.4% | 239 |
| RRGB@2004-01-02 | RRGB | 0.092% | -34.7% | 1770 |
| AGIO@2013-07-24 | AGIO | 0.082% | -30.7% | 1564 |
| BCEI@2011-12-15 |  | -0.081% | 30.4% | 1184 |
| MU@2004-01-02 | MU | 0.080% | -30.3% | 1770 |
| ACAD@2004-05-27 | ACAD | -0.080% | 30.2% | 1770 |
| TTPH@2013-03-20 | TTPH | 0.077% | -28.8% | 270 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.01353 | 65.4% | -0.8850% | 33.4% |  |
| 2019-10-04 | AVYA@2018-01-17 | AVYA | 0.02014 | 30.7% | 0.6189% | -23.4% |  |
| 2015-07-07 | DEPO@2004-01-02 | DEPO | -0.01546 | 38.7% | -0.5977% | 22.6% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00643 | 74.1% | -0.4766% | 18.0% |  |
| 2018-04-23 | AKN@2004-11-24 | AKRX | 0.01412 | -33.8% | -0.4765% | 18.0% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00661 | 65.2% | 0.4307% | -16.3% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00653 | 60.8% | 0.3970% | -15.0% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | -0.00886 | 44.1% | -0.3902% | 14.7% |  |
| 2017-02-02 | MJN@2009-02-11 | MJN | -0.01817 | 21.4% | -0.3890% | 14.7% |  |
| 2018-01-09 | NKTR@2004-01-02 | NKTR | 0.02050 | 18.5% | 0.3796% | -14.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.25 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **48,610**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
