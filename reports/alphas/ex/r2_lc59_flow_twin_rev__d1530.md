# r2_lc59_flow_twin_rev__d1530

Minus today's close(t-1)->15:30 residual move vs the twins' same move.

Family LC, catalogue idea LC59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.34** |
| Sharpe, gross, unsmoothed | 1.19 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.14 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.44 / 1.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 13% / -3% |
| rank IC (1 session ahead), mean | 0.0062 |
| IC information ratio, annualised | 2.11 |
| IC t-stat (Newey-West, 10 lags) | 4.56 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0062 / 4.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.14 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.96 |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -2.56 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 29.2% |
| cost-model cost a year | 10.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.75% / 1.45% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.34 | 1.13 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.19 | 1.00 |
| residual Sharpe after momentum and reversal | 1.14 | 0.96 |
| Sharpe, gross, returns clipped at ±30% | 1.44 | 1.22 |
| rank IC x 100 | 0.62 | 0.60 |
| IC t-stat | 4.56 | 4.26 |
| P&L t-stat, gross, unsmoothed | 3.14 | 2.75 |
| Sharpe, gross, best-net half-life | 1.07 | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.12 |
| best-net half-life | 20 | 20 |
| style R² | 0.65 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.34 | **1.14** | 0.00 | 0.59 | 0.50 |
| unsmoothed (h0) | 1.19 | 0.96 | 0.01 | 0.26 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.35 | -0.00 | -0.08 | 0.07 | 0.22 | -0.31 | -0.67 | -0.02 | -0.30 | 0.14 | 0.23 | 0.13 | 0.06 | -0.02 | 0.65 | -1.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.93 | 1.19 | -14.26% | 16.88% | 134.0% |
| 2 | -1.96 | 1.34 | -6.12% | 10.07% | 80.0% |
| 5 | -0.88 | 1.34 | -2.84% | 6.90% | 54.7% |
| 10 | -0.44 | 1.26 | -1.37% | 5.05% | 40.1% |
| 20 | -0.25 | 1.07 | -0.73% | 3.68% | 29.2% |
| 40 | -0.31 | 0.69 | -0.92% | 2.71% | 21.5% |
| 60 | -0.34 | 0.50 | -1.03% | 2.30% | 18.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.62 | -0.02 | -0.05 | -0.02 | -0.14 | -0.12 | 0.02 | 0.05 | -0.03 | -0.01 | -0.12 | 0.09 | 0.06 | 0.03 | -0.06 | 0.00 | 0.05 | 0.05 | -0.12 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 2.43 | -4.36 | 0.22 | -12.10 | 2.81 | 0.72 |
| 2013 | 0.58 | 1.85 | -5.68 | 1.12 | -11.91 | 1.81 | -0.70 |
| 2014 | 0.71 | 1.42 | -4.42 | 1.61 | -10.10 | 0.42 | -1.78 |
| 2015 | 0.86 | 1.64 | -4.44 | 1.77 | -9.57 | 0.06 | -1.94 |
| 2016 | 1.40 | 3.33 | -2.02 | 4.20 | -5.52 | 2.06 | 0.15 |
| 2017 | 0.82 | 2.61 | -4.75 | 3.03 | -10.74 | 0.42 | -1.92 |
| 2018 | 0.20 | 2.47 | -3.52 | 1.10 | -10.49 | 0.44 | -1.35 |
| 2019 | 0.51 | -0.04 | -5.68 | 0.86 | -10.05 | 0.68 | -1.20 |
| 2020 | 1.00 | 1.67 | 0.32 | 1.21 | -1.87 | 1.56 | 0.97 |
| 2021 | 0.23 | 0.82 | -1.86 | 0.28 | -5.47 | 1.41 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.34

- Top 1% of name-days: 42% of the gross P&L (13% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.44 (return a year 4.31% against 4.20%).
- Against the market: long side 2.24% a year (Sharpe 1.26), short side 1.97% (Sharpe 1.22; positive = its names lagged the market); long share 53%. Raw: long 10.08%, short -5.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 1.82% | 1.44 | 0.34 |
| mid | 32% | 1.34% | 1.03 | 0.33 |
| high | 25% | 1.04% | 0.86 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LCI@2004-01-02 | LCI | 0.038% | 0.9% | 1525 |
| MBI@2004-01-02 | MBI | -0.037% | -0.9% | 2517 |
| KRA@2009-12-17 | KRA | -0.036% | -0.9% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.035% | -0.8% | 2517 |
| ASPS@2009-08-10 | ASPS | -0.034% | -0.8% | 2166 |
| EPZM@2013-05-31 | EPZM | 0.031% | 0.7% | 1083 |
| OSG@2004-01-02 | OSG | -0.031% | -0.7% | 210 |
| GME@2004-01-02 | GME | -0.030% | -0.7% | 2249 |
| CD@2004-01-02 | CAR | -0.030% | -0.7% | 2517 |
| SEDG@2015-03-26 | SEDG | 0.030% | 0.7% | 1368 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00138 | 130.0% | -0.1798% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00123 | 145.0% | 0.1784% | 0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00058 | 295.4% | 0.1727% | 0.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00225 | 67.9% | -0.1529% | -0.4% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00165 | 89.7% | -0.1478% | -0.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00107 | 134.8% | -0.1449% | -0.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00108 | 130.4% | 0.1407% | 0.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00144 | 96.0% | -0.1385% | -0.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00145 | 95.2% | -0.1383% | -0.3% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00235 | -58.4% | -0.1373% | -0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.19

- Top 1% of name-days: 2% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 3.03% against 2.87%).
- Against the market: long side 1.31% a year (Sharpe 0.96), short side 1.55% (Sharpe 1.19; positive = its names lagged the market); long share 46%. Raw: long 9.17%, short -6.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 1.78% | 1.60 | 0.34 |
| mid | 23% | 0.67% | 0.63 | 0.33 |
| high | 15% | 0.42% | 0.45 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | 0.037% | 1.3% | 2517 |
| TMSTw@2014-06-19 | TMST | 0.030% | 1.1% | 1136 |
| SEDG@2015-03-26 | SEDG | 0.030% | 1.1% | 1368 |
| Z@2011-07-20 | Z | -0.030% | -1.0% | 2292 |
| ASPS@2009-08-10 | ASPS | -0.029% | -1.0% | 2166 |
| MBI@2004-01-02 | MBI | -0.028% | -1.0% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.027% | 1.0% | 1127 |
| METH@2004-01-09 | MEI | 0.026% | 0.9% | 2040 |
| ITRI@2004-01-02 | ITRI | 0.026% | 0.9% | 2517 |
| WRLD@2004-01-02 | WRLD | -0.025% | -0.9% | 2475 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00084 | 230.9% | -0.1951% | -0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00114 | 168.1% | -0.1924% | -0.7% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00138 | 101.1% | -0.1398% | -0.5% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00201 | 65.2% | -0.1311% | -0.5% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00068 | 188.8% | -0.1290% | -0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00099 | 124.5% | 0.1228% | 0.4% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00132 | 92.4% | -0.1216% | -0.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00135 | 87.7% | -0.1189% | -0.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00122 | 96.0% | -0.1172% | -0.4% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00048 | 229.0% | -0.1101% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.84 | 0.39 | 0.65 |

## Trials

Trials in this window, every evaluation counted: **366**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
