# r2_ea19_streak_break__ed30

EA19 DIAGNOSTIC (decision 2, not tradable: the edit lag is known only today): the catalogue form on records last edited within 30 days of the release.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.43** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.39 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.39 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 92% / 35% / 51% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.79 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.19 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / 0.48% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 63% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.51 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.06 | 0.12 |
| residual Sharpe after momentum and reversal | 0.39 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.46 |
| rank IC x 100 | 0.35 | 0.33 |
| IC t-stat | 1.79 | 1.82 |
| P&L t-stat, gross, unsmoothed | -0.19 | 0.38 |
| Sharpe, gross, best-net half-life | 0.43 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.26 |
| best-net half-life | 20 | 20 |
| style R² | 0.03 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.43 | **0.39** | 0.04 | 0.01 | 0.01 |
| unsmoothed (h0) | -0.06 | -0.11 | 0.01 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | 0.06 | -0.00 | -0.02 | -0.02 | 0.07 | -0.02 | -0.08 | 0.05 | 0.01 | 0.01 | -0.04 | 0.06 | -0.00 | 0.03 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | -0.06 | -1.35% | 1.06% | 8.4% |
| 2 | -0.37 | 0.08 | -0.79% | 0.79% | 6.3% |
| 5 | -0.26 | 0.15 | -0.54% | 0.68% | 5.4% |
| 10 | -0.18 | 0.13 | -0.41% | 0.52% | 4.1% |
| 20 | 0.15 | 0.43 | 0.32% | 0.41% | 3.3% |
| 40 | 0.08 | 0.37 | 0.16% | 0.35% | 2.8% |
| 60 | -0.10 | 0.18 | -0.18% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.35 | 0.37 | 0.36 | 0.37 | 0.41 | 0.37 | 0.41 | 0.53 | 0.54 | 0.47 | 0.43 | 0.35 | 0.40 | 0.32 | 0.24 | 0.22 | 0.29 | 0.27 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.94 | -0.27 | -0.44 | 0.25 | 0.08 | -0.27 | -0.44 |
| 2014 | 1.04 | 1.00 | 0.71 | 2.04 | 1.49 | 1.00 | 0.71 |
| 2015 | -0.36 | -1.04 | -1.33 | -0.93 | -1.58 | -1.04 | -1.33 |
| 2016 | -0.33 | 0.96 | 0.65 | -0.03 | -0.61 | 0.96 | 0.65 |
| 2017 | 0.70 | -0.77 | -1.17 | -0.48 | -1.29 | -0.77 | -1.17 |
| 2018 | 0.43 | 1.05 | 0.76 | -0.31 | -0.97 | 1.05 | 0.76 |
| 2019 | 1.27 | -0.33 | -0.70 | 0.83 | 0.06 | -0.33 | -0.70 |
| 2020 | -0.11 | 0.64 | 0.34 | -1.26 | -1.81 | 0.64 | 0.34 |
| 2021 | 0.52 | 2.20 | 1.91 | -0.06 | -0.72 | 2.20 | 1.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.43

- Top 1% of name-days: 92% of the gross P&L (35% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.83% against 0.93%).
- Against the market: long side 0.45% a year (Sharpe 0.27), short side 0.48% (Sharpe 0.26; positive = its names lagged the market); long share 48%. Raw: long 6.07%, short -5.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -51% | -0.47% | -0.32 | 0.28 |
| mid | 53% | 0.49% | 0.32 | 0.28 |
| high | 98% | 0.91% | 0.83 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | 0.164% | 17.6% | 588 |
| BCEI@2011-12-15 |  | -0.136% | -14.6% | 1356 |
| X@2004-01-02 | X | 0.124% | 13.4% | 2052 |
| TTPH@2013-03-20 | TTPH | 0.123% | 13.2% | 328 |
| ABX@2004-01-02 | GOLD | 0.115% | 12.3% | 2052 |
| GPAC@2015-10-29 | PRPL | -0.115% | -12.3% | 442 |
| BWLD@2004-01-02 |  | 0.111% | 11.9% | 1085 |
| AVM@2004-01-02 |  | 0.103% | 11.1% | 1779 |
| OSUR@2004-01-02 | OSUR | -0.101% | -10.8% | 1177 |
| PCR@2004-01-02 | TPC | 0.086% | 9.2% | 2052 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00928 | 65.4% | -0.6069% | -6.5% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | 0.00972 | 50.9% | 0.4946% | 5.3% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.00955 | -49.7% | -0.4745% | -5.1% |  |
| 2018-02-02 | PI@2016-07-21 | PI | -0.00978 | -46.8% | 0.4578% | 4.9% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | -0.01266 | -34.0% | 0.4302% | 4.6% |  |
| 2019-10-30 | QUAD@2010-07-06 | QUAD | 0.00716 | -57.0% | -0.4077% | -4.4% |  |
| 2021-02-09 | TLRY@2018-07-19 | TLRY | 0.00983 | 40.7% | 0.4007% | 4.3% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00529 | -75.5% | 0.3997% | 4.3% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00531 | 74.1% | -0.3935% | -4.2% |  |
| 2013-11-05 | BGC@2004-01-02 | BGC | 0.02230 | -17.3% | -0.3855% | -4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 76% of the gross P&L (43% of the absolute contributions); top 10 names: 129%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.08% against -0.13%).
- Against the market: long side 0.18% a year (Sharpe 0.10), short side -0.30% (Sharpe -0.16; positive = its names lagged the market); long share -154%. Raw: long 4.43%, short -4.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 611% | -0.81% | -0.54 | 0.21 |
| mid | -20% | 0.03% | 0.02 | 0.22 |
| high | -491% | 0.65% | 0.62 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NKTR@2004-01-02 | NKTR | 0.123% | -93.2% | 1588 |
| CVT@2013-08-09 |  | -0.119% | 90.6% | 224 |
| GPAC@2015-10-29 | PRPL | -0.119% | 90.1% | 364 |
| TTPH@2013-03-20 | TTPH | 0.112% | -84.7% | 237 |
| AGIO@2013-07-24 | AGIO | 0.107% | -81.3% | 1474 |
| X@2004-01-02 | X | 0.099% | -75.0% | 1588 |
| BCEI@2011-12-15 |  | -0.098% | 74.5% | 1033 |
| ACAD@2004-05-27 | ACAD | -0.096% | 72.5% | 1588 |
| SN@2011-12-14 | SN | -0.090% | 68.4% | 687 |
| OSUR@2004-01-02 | OSUR | -0.089% | 67.2% | 958 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.01629 | 65.4% | -1.0653% | 80.9% |  |
| 2019-10-04 | AVYA@2018-01-17 | AVYA | 0.02510 | 30.7% | 0.7713% | -58.5% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00877 | 74.1% | -0.6506% | 49.4% |  |
| 2014-11-28 | SN@2011-12-14 | SN | 0.02003 | -29.5% | -0.5906% | 44.8% |  |
| 2014-12-17 | SN@2011-12-14 | SN | 0.02010 | 28.0% | 0.5621% | -42.7% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00737 | 65.2% | 0.4801% | -36.4% |  |
| 2016-03-28 | ALDR@2014-05-08 | ALDR | 0.00936 | 49.6% | 0.4641% | -35.2% |  |
| 2018-01-09 | NKTR@2004-01-02 | NKTR | 0.02467 | 18.5% | 0.4568% | -34.7% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | -0.01031 | 44.1% | -0.4544% | 34.5% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00575 | 78.7% | 0.4526% | -34.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.21 | 0.61 |

## Trials

Trials in this window, every evaluation counted: **49,618**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
