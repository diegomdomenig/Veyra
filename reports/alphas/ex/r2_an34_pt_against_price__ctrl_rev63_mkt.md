# r2_an34_pt_against_price__ctrl_rev63_mkt

Control: minus the own 63-session log return through t-1 on the mkt book's names, market + style.

Family AN, catalogue idea AN34; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.36 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 17% / 14% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.29 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.25 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -1.52 |
| annual return, net of 5 bps | 1.30% |
| daily turnover | 15.9% |
| cost-model cost a year | 16.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.98% / 0.55% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 62% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.88.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.38 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.38 |
| residual Sharpe after momentum and reversal | 0.36 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.38 |
| rank IC x 100 | 0.02 | -0.01 |
| IC t-stat | 0.29 | -0.11 |
| P&L t-stat, gross, unsmoothed | 1.25 | 1.24 |
| Sharpe, gross, best-net half-life | 0.40 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.21 |
| best-net half-life | 0 | 0 |
| style R² | 0.15 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.36** | -0.36 | 0.49 | 0.13 |
| unsmoothed (h0) | 0.40 | 0.36 | -0.36 | 0.49 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.17 | -0.03 | -0.05 | 0.02 | 0.07 | -0.20 | -0.25 | -0.00 | -0.16 | 0.12 | 0.15 | 0.10 | 0.08 | -0.05 | 0.15 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.40 | 1.30% | 2.01% | 15.9% |
| 2 | 0.07 | 0.22 | 0.60% | 1.10% | 8.7% |
| 5 | -0.12 | 0.00 | -0.98% | 0.83% | 6.6% |
| 10 | -0.15 | -0.05 | -1.22% | 0.68% | 5.4% |
| 20 | -0.09 | 0.00 | -0.68% | 0.54% | 4.3% |
| 40 | -0.10 | -0.00 | -0.70% | 0.48% | 3.8% |
| 60 | -0.07 | 0.03 | -0.44% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.05 | 0.01 | 0.01 | -0.08 | -0.07 | -0.08 | -0.07 | -0.06 | -0.12 | -0.11 | -0.11 | -0.09 | -0.13 | -0.08 | -0.09 | -0.06 | -0.12 | -0.13 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 2.52 | 2.28 | 2.52 | 2.28 | 2.52 | 2.28 |
| 2013 | -0.11 | -1.09 | -1.50 | -1.09 | -1.50 | -1.09 | -1.50 |
| 2014 | -0.04 | -1.79 | -2.08 | -1.79 | -2.08 | -1.79 | -2.08 |
| 2015 | 0.04 | 1.65 | 1.45 | 1.65 | 1.45 | 1.65 | 1.45 |
| 2016 | 0.56 | -0.00 | -0.18 | -0.00 | -0.18 | -0.00 | -0.18 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.11 | 0.86 | 0.62 | 0.86 | 0.62 | 0.86 | 0.62 |
| 2019 | 0.10 | -0.12 | -0.47 | -0.12 | -0.47 | -0.12 | -0.47 |
| 2020 | -0.10 | 1.38 | 1.14 | 1.38 | 1.14 | 1.38 | 1.14 |
| 2021 | 0.11 | 1.10 | 0.76 | 1.10 | 0.76 | 1.10 | 0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: 48% of the gross P&L (17% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 3.21% against 3.47%).
- Against the market: long side 2.98% a year (Sharpe 0.44), short side 0.55% (Sharpe 0.10; positive = its names lagged the market); long share 84%. Raw: long 9.40%, short -5.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -26% | -0.91% | -0.30 | 0.10 |
| mid | 54% | 1.88% | 0.36 | 0.20 |
| high | 72% | 2.50% | 0.45 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AERI@2013-10-25 | AERI | 1.295% | 37.4% | 145 |
| GDP@2004-01-02 | GDP | -1.020% | -29.4% | 83 |
| AVII@2004-01-02 | SRPT | 0.490% | 14.1% | 269 |
| VIR@2019-10-11 | VIR | 0.401% | 11.6% | 124 |
| SM@2004-01-02 | SM | -0.377% | -10.9% | 176 |
| OAS@2010-06-17 | OAS | 0.375% | 10.8% | 29 |
| OIS@2004-01-02 | OIS | -0.341% | -9.8% | 42 |
| QSC@2004-01-02 | QCOR | -0.338% | -9.8% | 42 |
| CODX@2017-07-12 | CODX | 0.301% | 8.7% | 126 |
| CJES@2011-07-29 | CJES | -0.298% | -8.6% | 42 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-06-16 | AERI@2013-10-25 | AERI | 0.13390 | 50.0% | 6.7001% | 19.3% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | -0.07273 | 44.9% | -3.2645% | -9.4% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | 0.06150 | 45.4% | 2.7909% | 8.1% |  |
| 2015-09-28 | TTPH@2013-03-20 | TTPH | 0.18477 | -13.3% | -2.4539% | -7.1% |  |
| 2015-10-07 | TTPH@2013-03-20 | TTPH | 0.21277 | 11.5% | 2.4521% | 7.1% |  |
| 2015-09-21 | TTPH@2013-03-20 | TTPH | 0.17352 | -13.5% | -2.3386% | -6.8% |  |
| 2015-05-04 | AERI@2013-10-25 | AERI | 0.14045 | 16.5% | 2.3234% | 6.7% |  |
| 2015-08-27 | OAS@2010-06-17 | OAS | 0.15949 | 14.1% | 2.2483% | 6.5% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | 0.03864 | 55.9% | 2.1587% | 6.2% |  |
| 2013-07-31 | QSC@2004-01-02 | QCOR | -0.07274 | 28.4% | -2.0670% | -6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.21 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **92,185**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
