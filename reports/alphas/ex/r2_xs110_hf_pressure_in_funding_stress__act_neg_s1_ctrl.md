# r2_xs110_hf_pressure_in_funding_stress__act_neg_s1_ctrl

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; control: losing ACT holders' pressure (w = 21) on sessions with S > 1 only.

Family XS, catalogue idea XS110; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.10** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.12 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.09 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 16% / 11% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.42 |
| IC t-stat (Newey-West, 10 lags) | 1.46 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0048 / 1.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.63 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.77 |
| Sharpe, net, traded one session later | 0.76 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 1.27% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.96% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 10% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.45 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.66 | 0.06 |
| residual Sharpe after momentum and reversal | 1.12 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.46 |
| rank IC x 100 | 0.48 | -0.05 |
| IC t-stat | 1.46 | -0.10 |
| P&L t-stat, gross, unsmoothed | 1.63 | 0.19 |
| Sharpe, gross, best-net half-life | 1.10 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.77 | 0.24 |
| best-net half-life | 10 | 10 |
| style R² | 0.02 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.10 | **1.12** | -0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.66 | 0.60 | -0.01 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | -0.08 | -0.02 | -0.01 | 0.01 | -0.03 | 0.04 | -0.05 | 0.05 | 0.02 | 0.01 | 0.01 | 0.02 | -0.02 | 0.02 | 0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.66 | -0.19% | 0.94% | 7.5% |
| 2 | 0.40 | 0.86 | 0.54% | 0.55% | 4.4% |
| 5 | 0.63 | 1.02 | 0.91% | 0.48% | 3.8% |
| 10 | 0.77 | 1.10 | 1.27% | 0.45% | 3.6% |
| 20 | 0.36 | 0.66 | 0.67% | 0.42% | 3.3% |
| 40 | 0.22 | 0.49 | 0.47% | 0.39% | 3.1% |
| 60 | 0.30 | 0.55 | 0.64% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.92 | 0.85 | 1.13 | 0.92 | 1.11 | 1.09 | 0.86 | 0.87 | 1.02 | 0.66 | 0.59 | 0.67 | 0.50 | 0.83 | 0.58 | 0.33 | -0.11 | 0.27 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -4.76 | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -1.23 | -0.22 | -0.94 | 0.42 | -2.15 | -0.22 | -0.94 |
| 2014 | 1.38 | 2.03 | 1.51 | 0.78 | -1.10 | 2.03 | 1.51 |
| 2015 | -0.84 | 1.96 | 1.51 | -0.10 | -1.29 | 1.96 | 1.51 |
| 2016 | 1.86 | 2.68 | 2.42 | 1.08 | 0.52 | 2.68 | 2.42 |
| 2017 | 2.18 | 0.54 | 0.14 | 0.42 | -1.48 | 0.54 | 0.14 |
| 2018 | 0.23 | 0.31 | -0.22 | 0.09 | -1.50 | 0.31 | -0.22 |
| 2019 | -1.59 | -0.79 | -1.18 | -1.13 | -1.64 | -0.79 | -1.18 |
| 2020 | 1.79 | 2.23 | 2.06 | 2.64 | 2.31 | 2.23 | 2.06 |
| 2021 | -0.73 | -0.28 | -0.43 | 0.05 | -0.40 | -0.28 | -0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.10

- Top 1% of name-days: 50% of the gross P&L (16% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 1.73% against 1.81%).
- Against the market: long side 0.84% a year (Sharpe 0.87), short side 0.96% (Sharpe 0.68; positive = its names lagged the market); long share 47%. Raw: long 5.23%, short -3.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.71% | 0.76 | 0.13 |
| mid | 35% | 0.62% | 0.68 | 0.12 |
| high | 26% | 0.48% | 0.81 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARWR@2004-09-03 | ARWR | 0.038% | 2.1% | 557 |
| LXU@2004-01-02 | LXU | 0.037% | 2.1% | 619 |
| GPRE@2006-03-15 | GPRE | 0.036% | 2.0% | 799 |
| ECYT@2011-02-04 |  | -0.035% | -2.0% | 413 |
| ZONA@2004-01-02 | RPRX | 0.034% | 1.9% | 316 |
| SAGE@2014-07-18 | SAGE | -0.032% | -1.8% | 596 |
| PUMP@2017-03-17 | PUMP | 0.032% | 1.7% | 246 |
| TDSC@2004-01-02 | DDD | 0.031% | 1.7% | 905 |
| SNTA@2007-02-06 | MDGL | 0.031% | 1.7% | 463 |
| MX@2011-03-11 | MX | 0.030% | 1.7% | 420 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00127 | 230.9% | 0.2939% | 1.6% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00318 | 92.4% | -0.2937% | -1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00203 | 112.4% | -0.2281% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00123 | 170.8% | 0.2100% | 1.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00184 | 108.0% | -0.1982% | -1.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00198 | 92.5% | 0.1835% | 1.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00193 | -89.9% | 0.1738% | 1.0% | yes |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00231 | 75.0% | 0.1731% | 1.0% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.00305 | -49.9% | 0.1523% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00108 | 130.0% | 0.1400% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.66

- Top 1% of name-days: 48% of the gross P&L (16% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 0.70% against 0.78%).
- Against the market: long side 0.63% a year (Sharpe 0.81), short side 0.16% (Sharpe 0.17; positive = its names lagged the market); long share 80%. Raw: long 2.21%, short -1.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 0.54% | 0.85 | 0.04 |
| mid | -0% | -0.00% | -0.00 | 0.04 |
| high | 31% | 0.24% | 0.50 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LPI@2011-12-15 | LPI | -0.037% | -4.7% | 216 |
| TSRO@2012-06-28 | TSRO | -0.036% | -4.6% | 218 |
| OMER@2009-10-08 | OMER | 0.022% | 2.8% | 216 |
| EQT@2004-01-02 | EQT | -0.021% | -2.6% | 280 |
| GHDX@2005-09-29 | GHDX | -0.020% | -2.5% | 232 |
| OSTK@2004-01-02 | OSTK | 0.019% | 2.5% | 262 |
| FRGIV@2012-04-26 | FRGI | 0.019% | 2.4% | 251 |
| CNX@2004-01-02 | CNX | -0.019% | -2.4% | 203 |
| ALLK@2018-07-19 | ALLK | 0.019% | 2.4% | 48 |
| ACAD@2004-05-27 | ACAD | -0.019% | -2.4% | 279 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00185 | 108.0% | -0.2003% | -2.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00194 | -89.9% | 0.1746% | 2.2% | yes |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00225 | 75.0% | 0.1686% | 2.2% |  |
| 2020-03-24 | CHEF@2011-07-28 | CHEF | 0.00265 | 55.2% | 0.1465% | 1.9% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00177 | 81.6% | -0.1442% | -1.8% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | -0.00271 | 50.6% | -0.1372% | -1.8% |  |
| 2018-03-09 | CHRS@2014-11-06 | CHRS | -0.00441 | 30.2% | -0.1332% | -1.7% |  |
| 2020-03-18 | CHEF@2011-07-28 | CHEF | 0.00244 | -53.1% | -0.1293% | -1.7% |  |
| 2020-03-17 | LE@2014-04-07 | LE | 0.00215 | 60.2% | 0.1292% | 1.7% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00155 | 83.0% | 0.1286% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.75 | 0.35 | 0.70 |

## Trials

Trials in this window, every evaluation counted: **72,795**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
