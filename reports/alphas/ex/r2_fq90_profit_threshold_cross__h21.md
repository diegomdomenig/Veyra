# r2_fq90_profit_threshold_cross__h21

As the catalogue form, decay h = 21 sessions (held 63).

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.01 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.25 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -357% / 47% / 6% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.76 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.48 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 5.6% |
| cost-model cost a year | 3.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / 0.62% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.12 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.16 | 0.12 |
| residual Sharpe after momentum and reversal | 0.01 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.16 |
| rank IC x 100 | -0.16 | 0.14 |
| IC t-stat | -0.76 | 0.84 |
| P&L t-stat, gross, unsmoothed | 0.48 | 0.36 |
| Sharpe, gross, best-net half-life | 0.21 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.07 |
| best-net half-life | 2 | 2 |
| style R² | 0.21 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.21 | **0.01** | 0.39 | 0.04 | 0.20 |
| unsmoothed (h0) | 0.16 | -0.03 | 0.38 | 0.03 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | 0.09 | 0.00 | 0.02 | 0.03 | 0.41 | -0.06 | 0.18 | 0.04 | -0.18 | -0.23 | -0.10 | -0.15 | 0.22 | 0.21 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.16 | -0.60% | 1.00% | 7.9% |
| 2 | -0.03 | 0.21 | -0.10% | 0.70% | 5.6% |
| 5 | -0.03 | 0.19 | -0.10% | 0.62% | 4.9% |
| 10 | -0.12 | 0.08 | -0.48% | 0.55% | 4.4% |
| 20 | -0.22 | -0.03 | -0.82% | 0.47% | 3.7% |
| 40 | -0.30 | -0.11 | -1.03% | 0.41% | 3.3% |
| 60 | -0.35 | -0.15 | -1.10% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.12 | -0.13 | -0.08 | -0.06 | -0.10 | -0.15 | -0.12 | -0.24 | -0.25 | -0.22 | -0.21 | -0.22 | -0.20 | -0.19 | -0.17 | -0.10 | -0.10 | -0.09 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.92 | 1.22 | 1.01 | 0.93 | 0.67 | 1.22 | 1.01 |
| 2013 | -0.07 | 0.10 | -0.22 | -0.21 | -0.66 | 0.10 | -0.22 |
| 2014 | -0.56 | -0.46 | -0.81 | -0.42 | -0.91 | -0.46 | -0.81 |
| 2015 | -1.17 | 0.69 | 0.49 | 0.75 | 0.47 | 0.69 | 0.49 |
| 2016 | 0.09 | -1.81 | -1.99 | -1.82 | -2.06 | -1.81 | -1.99 |
| 2017 | -0.43 | 0.52 | 0.19 | 0.71 | 0.32 | 0.52 | 0.19 |
| 2018 | 0.74 | 1.33 | 1.05 | 1.33 | 0.94 | 1.33 | 1.05 |
| 2019 | -0.44 | 0.50 | 0.27 | 0.69 | 0.37 | 0.50 | 0.27 |
| 2020 | -0.91 | -0.58 | -0.77 | -0.77 | -1.00 | -0.58 | -0.77 |
| 2021 | 2.05 | 1.72 | 1.46 | 1.62 | 1.27 | 1.72 | 1.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.21

- Top 1% of name-days: -357% of the gross P&L (47% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.94% against 0.83%).
- Against the market: long side 0.19% a year (Sharpe 0.07), short side 0.62% (Sharpe 0.14; positive = its names lagged the market); long share 24%. Raw: long 6.73%, short -5.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.11% | -0.05 | 0.33 |
| mid | 35% | 0.29% | 0.12 | 0.30 |
| high | 79% | 0.66% | 0.34 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | 0.227% | 27.5% | 483 |
| FSLR@2006-11-17 | FSLR | 0.208% | 25.1% | 2308 |
| MFRM@2011-11-18 |  | -0.203% | -24.5% | 931 |
| CVI@2007-10-23 | CVI | -0.175% | -21.2% | 2308 |
| BCEI@2011-12-15 |  | 0.166% | 20.0% | 1503 |
| PCR@2004-01-02 | TPC | -0.164% | -19.8% | 2308 |
| SM@2004-01-02 | SM | -0.149% | -18.0% | 2098 |
| LE@2014-04-07 | LE | 0.142% | 17.2% | 1646 |
| VRTX@2004-01-02 | VRTX | 0.142% | 17.1% | 2308 |
| VIRT@2015-04-16 | VIRT | -0.140% | -16.9% | 1166 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.01865 | 114.4% | -2.1322% | -25.8% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.02272 | -44.4% | 1.0080% | 12.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.01180 | 83.0% | -0.9785% | -11.8% |  |
| 2015-07-21 | LOCK@2012-10-03 | LOCK | -0.01789 | -49.3% | 0.8811% | 10.7% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.01472 | 55.4% | 0.8149% | 9.9% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.01085 | 75.0% | -0.8130% | -9.8% |  |
| 2014-07-31 | EHTH@2006-10-13 | EHTH | -0.02170 | -34.6% | 0.7508% | 9.1% |  |
| 2020-03-19 | RRR@2016-04-27 | RRR | -0.01361 | 53.7% | -0.7314% | -8.8% |  |
| 2015-07-22 | CZR@2012-02-08 | CZR | 0.01694 | -40.6% | -0.6884% | -8.3% |  |
| 2019-07-31 | QUAD@2010-07-06 | QUAD | -0.02070 | 31.2% | -0.6461% | -7.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: -440% of the gross P&L (48% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.83% against 0.62%).
- Against the market: long side 0.09% a year (Sharpe 0.03), short side 0.51% (Sharpe 0.12; positive = its names lagged the market); long share 14%. Raw: long 5.75%, short -5.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.05% | -0.02 | 0.32 |
| mid | 38% | 0.24% | 0.10 | 0.30 |
| high | 69% | 0.43% | 0.23 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MFRM@2011-11-18 |  | -0.248% | -40.2% | 914 |
| MRNA@2018-12-07 | MRNA | 0.220% | 35.7% | 473 |
| BCEI@2011-12-15 |  | 0.187% | 30.3% | 1462 |
| CVI@2007-10-23 | CVI | -0.178% | -28.8% | 2252 |
| FSLR@2006-11-17 | FSLR | 0.167% | 27.0% | 2252 |
| EXTN@2015-11-04 | EXTN | 0.160% | 25.9% | 750 |
| AM@2014-11-05 | AM | 0.153% | 24.8% | 534 |
| LE@2014-04-07 | LE | 0.152% | 24.7% | 1615 |
| SM@2004-01-02 | SM | -0.149% | -24.2% | 2042 |
| PCR@2004-01-02 | TPC | -0.148% | -24.0% | 2252 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.02192 | 114.4% | -2.5071% | -40.7% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.01172 | 83.0% | -0.9727% | -15.8% |  |
| 2015-07-21 | LOCK@2012-10-03 | LOCK | -0.01776 | -49.3% | 0.8747% | 14.2% |  |
| 2014-07-31 | EHTH@2006-10-13 | EHTH | -0.02347 | -34.6% | 0.8119% | 13.2% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.01039 | 75.0% | -0.7787% | -12.6% |  |
| 2020-03-19 | RRR@2016-04-27 | RRR | -0.01312 | 53.7% | -0.7051% | -11.4% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.01335 | -50.5% | 0.6739% | 10.9% |  |
| 2015-07-22 | CZR@2012-02-08 | CZR | 0.01646 | -40.6% | -0.6692% | -10.9% |  |
| 2021-12-07 | AVAV@2007-01-23 | AVAV | -0.02335 | -27.5% | 0.6418% | 10.4% |  |
| 2019-07-31 | QUAD@2010-07-06 | QUAD | -0.02015 | 31.2% | -0.6290% | -10.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.15 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **90,778**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
