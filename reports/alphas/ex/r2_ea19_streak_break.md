# r2_ea19_streak_break

EA19: the first miss after a run of K >= 4 consensus EPS beats scores -min(K, 8)/8, the first beat after K >= 3 misses +min(K, 8)/8 (K counts at most 16 earlier releases), from the release's known session, against 0 for the rest of the universe; held 42 sessions (catalogue form).

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.24** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.19 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.21 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 196% / 32% / 73% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 1.99 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.09 |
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
| rank IC x 100 | 0.36 | 0.31 |
| IC t-stat | 1.99 | 1.87 |
| P&L t-stat, gross, unsmoothed | -0.40 | 0.11 |
| Sharpe, gross, best-net half-life | 0.24 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.05 |
| best-net half-life | 20 | 20 |
| style R² | 0.04 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.24 | **0.19** | 0.04 | 0.01 | 0.01 |
| unsmoothed (h0) | -0.13 | -0.19 | 0.01 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | 0.09 | -0.01 | -0.02 | 0.01 | 0.08 | -0.02 | -0.08 | 0.07 | -0.03 | 0.01 | -0.08 | 0.04 | 0.01 | 0.04 | -0.05 |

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
| IC x 100 | 0.36 | 0.32 | 0.35 | 0.35 | 0.41 | 0.39 | 0.29 | 0.33 | 0.45 | 0.46 | 0.39 | 0.37 | 0.27 | 0.33 | 0.25 | 0.26 | 0.24 | 0.25 | 0.11 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.59 | -0.84 | -1.12 | 0.47 | 0.00 | -0.84 | -1.12 |
| 2014 | 0.63 | -0.23 | -0.65 | 0.61 | -0.23 | -0.23 | -0.65 |
| 2015 | -0.18 | -0.83 | -1.14 | 0.60 | -0.09 | -0.83 | -1.14 |
| 2016 | -0.00 | 0.49 | 0.14 | -0.05 | -0.72 | 0.49 | 0.14 |
| 2017 | 0.74 | -0.93 | -1.35 | -0.77 | -1.63 | -0.93 | -1.35 |
| 2018 | 0.56 | 0.55 | 0.24 | -0.52 | -1.22 | 0.55 | 0.24 |
| 2019 | 1.18 | -0.01 | -0.41 | 0.77 | -0.04 | -0.01 | -0.41 |
| 2020 | -0.06 | 0.96 | 0.65 | -1.45 | -2.04 | 0.96 | 0.65 |
| 2021 | 0.43 | 2.00 | 1.70 | -0.09 | -0.84 | 2.00 | 1.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.24

- Top 1% of name-days: 196% of the gross P&L (32% of the absolute contributions); top 10 names: 73%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.40% against 0.47%).
- Against the market: long side 0.32% a year (Sharpe 0.22), short side 0.15% (Sharpe 0.09; positive = its names lagged the market); long share 69%. Raw: long 6.26%, short -5.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -91% | -0.43% | -0.32 | 0.28 |
| mid | 54% | 0.25% | 0.18 | 0.29 |
| high | 138% | 0.65% | 0.58 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | 0.153% | 32.4% | 588 |
| BCEI@2011-12-15 |  | -0.109% | -23.1% | 1428 |
| X@2004-01-02 | X | 0.108% | 22.8% | 2124 |
| GPAC@2015-10-29 | PRPL | -0.098% | -20.8% | 442 |
| OSUR@2004-01-02 | OSUR | -0.085% | -18.0% | 1177 |
| TSLA@2010-06-29 | TSLA | 0.079% | 16.8% | 2124 |
| ABX@2004-01-02 | GOLD | 0.077% | 16.4% | 2124 |
| AVM@2004-01-02 |  | 0.076% | 16.1% | 1851 |
| PCR@2004-01-02 | TPC | 0.073% | 15.5% | 2124 |
| BWLD@2004-01-02 |  | 0.067% | 14.2% | 1157 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00739 | 65.4% | -0.4832% | -10.3% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00634 | -72.3% | -0.4582% | -9.7% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | 0.00877 | 50.9% | 0.4467% | 9.5% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.00860 | -49.7% | -0.4274% | -9.1% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | -0.00804 | -45.4% | 0.3652% | 7.8% |  |
| 2018-02-02 | PI@2016-07-21 | PI | -0.00778 | -46.8% | 0.3642% | 7.7% |  |
| 2021-02-09 | TLRY@2018-07-19 | TLRY | 0.00893 | 40.7% | 0.3637% | 7.7% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00478 | -75.5% | 0.3609% | 7.7% |  |
| 2015-02-06 | RENT@2004-01-02 | RENT | -0.01206 | -29.7% | 0.3581% | 7.6% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | -0.00711 | 50.1% | -0.3561% | -7.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.13

- Top 1% of name-days: 163% of the gross P&L (40% of the absolute contributions); top 10 names: -66%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.21% against -0.27%).
- Against the market: long side 0.47% a year (Sharpe 0.27), short side -0.73% (Sharpe -0.39; positive = its names lagged the market); long share -180%. Raw: long 5.50%, short -5.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 283% | -0.75% | -0.52 | 0.23 |
| mid | 75% | -0.20% | -0.13 | 0.24 |
| high | -258% | 0.69% | 0.60 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | 0.103% | -38.9% | 1770 |
| GPAC@2015-10-29 | PRPL | -0.100% | 37.7% | 377 |
| CVT@2013-08-09 |  | -0.099% | 37.3% | 239 |
| NKTR@2004-01-02 | NKTR | 0.099% | -37.2% | 1770 |
| RRGB@2004-01-02 | RRGB | 0.092% | -34.4% | 1770 |
| MU@2004-01-02 | MU | 0.081% | -30.4% | 1770 |
| AGIO@2013-07-24 | AGIO | 0.080% | -30.3% | 1564 |
| BCEI@2011-12-15 |  | -0.080% | 30.1% | 1184 |
| ACAD@2004-05-27 | ACAD | -0.080% | 29.9% | 1770 |
| TTPH@2013-03-20 | TTPH | 0.078% | -29.4% | 270 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.01352 | 65.4% | -0.8841% | 33.3% |  |
| 2019-10-04 | AVYA@2018-01-17 | AVYA | 0.01997 | 30.7% | 0.6136% | -23.1% |  |
| 2015-07-07 | DEPO@2004-01-02 | DEPO | -0.01561 | 38.7% | -0.6034% | 22.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00664 | 74.1% | -0.4924% | 18.5% |  |
| 2018-04-23 | AKN@2004-11-24 | AKRX | 0.01411 | -33.8% | -0.4764% | 17.9% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00647 | 65.2% | 0.4214% | -15.9% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | -0.00905 | 44.1% | -0.3990% | 15.0% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00638 | 60.8% | 0.3883% | -14.6% |  |
| 2017-02-02 | MJN@2009-02-11 | MJN | -0.01809 | 21.4% | -0.3873% | 14.6% |  |
| 2018-01-09 | NKTR@2004-01-02 | NKTR | 0.02039 | 18.5% | 0.3775% | -14.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.26 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **48,372**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
