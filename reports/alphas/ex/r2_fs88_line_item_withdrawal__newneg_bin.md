# r2_fs88_line_item_withdrawal__newneg_bin

As __newneg, every new line -1 (no weights).

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.79 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.91 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -63% / 20% / -39% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.29 |
| IC t-stat (Newey-West, 10 lags) | -0.92 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.49 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 0.74% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.11% / 1.29% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.80 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.67 | 0.60 |
| residual Sharpe after momentum and reversal | 0.79 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.93 |
| rank IC x 100 | -0.15 | -0.08 |
| IC t-stat | -0.92 | -0.52 |
| P&L t-stat, gross, unsmoothed | 2.05 | 1.87 |
| Sharpe, gross, best-net half-life | 0.79 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.53 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.79 | **0.79** | 0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.67 | 0.71 | 0.00 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | -0.04 | 0.00 | -0.00 | -0.09 | 0.07 | 0.01 | 0.07 | 0.04 | -0.04 | -0.04 | 0.03 | -0.04 | -0.09 | 0.04 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.31 | 0.67 | 0.55% | 0.44% | 3.5% |
| 2 | 0.30 | 0.61 | 0.53% | 0.35% | 2.8% |
| 5 | 0.31 | 0.61 | 0.55% | 0.32% | 2.5% |
| 10 | 0.35 | 0.63 | 0.60% | 0.30% | 2.4% |
| 20 | 0.39 | 0.68 | 0.66% | 0.28% | 2.2% |
| 40 | 0.46 | 0.75 | 0.71% | 0.25% | 2.0% |
| 60 | 0.49 | 0.79 | 0.74% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.17 | -0.17 | -0.19 | -0.20 | -0.21 | -0.21 | -0.20 | -0.27 | -0.30 | -0.29 | -0.27 | -0.26 | -0.24 | -0.26 | -0.26 | -0.26 | -0.26 | -0.27 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.13 | 0.70 | 0.32 | 0.73 | 0.20 | 0.70 | 0.32 |
| 2015 | -0.29 | 2.64 | 2.28 | 2.28 | 1.83 | 2.64 | 2.28 |
| 2016 | -0.04 | -0.23 | -0.58 | -0.88 | -1.26 | -0.23 | -0.58 |
| 2017 | 0.27 | 1.37 | 1.03 | 1.12 | 0.68 | 1.37 | 1.03 |
| 2018 | -0.03 | 1.80 | 1.47 | 1.57 | 1.19 | 1.80 | 1.47 |
| 2019 | -0.44 | -1.13 | -1.44 | -0.95 | -1.37 | -1.13 | -1.44 |
| 2020 | -0.19 | 0.93 | 0.61 | 1.01 | 0.67 | 0.93 | 0.61 |
| 2021 | -0.60 | 1.25 | 0.96 | 1.27 | 0.88 | 1.25 | 0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.79

- Top 1% of name-days: -63% of the gross P&L (20% of the absolute contributions); top 10 names: -39%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 1.28% against 1.18%).
- Against the market: long side -0.11% a year (Sharpe -0.12), short side 1.29% (Sharpe 0.81; positive = its names lagged the market); long share -9%. Raw: long 5.48%, short -4.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 0.98% | 0.91 | 0.25 |
| mid | -2% | -0.02% | -0.02 | 0.27 |
| high | 19% | 0.22% | 0.28 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSRO@2012-06-28 |  | -0.112% | -9.5% | 1255 |
| PTCT@2013-06-20 | PTCT | -0.110% | -9.4% | 1826 |
| FRX@2004-01-02 |  | -0.099% | -8.4% | 122 |
| KERX@2004-01-02 | KERX | 0.079% | 6.7% | 755 |
| ESPR@2013-06-26 | ESPR | 0.061% | 5.2% | 1762 |
| TNET@2014-03-27 | TNET | -0.056% | -4.8% | 1701 |
| FOLD@2007-05-31 | FOLD | -0.056% | -4.7% | 1783 |
| MYOK@2015-10-29 |  | -0.056% | -4.7% | 797 |
| ENPH@2012-03-30 | ENPH | -0.053% | -4.5% | 989 |
| ONCE@2015-01-30 |  | -0.052% | -4.4% | 987 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-18 | FRX@2004-01-02 | FRX | -0.02673 | 27.5% | -0.7357% | -6.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00534 | 120.1% | -0.6410% | -5.4% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00649 | 84.4% | -0.5476% | -4.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00449 | 108.0% | -0.4845% | -4.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00454 | 92.5% | -0.4202% | -3.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00223 | 171.6% | -0.3822% | -3.2% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00357 | 69.6% | -0.2485% | -2.1% |  |
| 2020-05-11 | MYOK@2015-10-29 | MYOK | -0.00402 | 58.6% | -0.2359% | -2.0% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00322 | -72.0% | 0.2320% | 2.0% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00257 | 88.3% | -0.2266% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: -138% of the gross P&L (25% of the absolute contributions); top 10 names: -39%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.34% against 1.19%).
- Against the market: long side 0.06% a year (Sharpe 0.06), short side 1.13% (Sharpe 0.58; positive = its names lagged the market); long share 5%. Raw: long 5.64%, short -4.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 1.13% | 0.93 | 0.25 |
| mid | -14% | -0.16% | -0.12 | 0.27 |
| high | 19% | 0.22% | 0.24 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.160% | -13.5% | 1826 |
| TSRO@2012-06-28 |  | -0.147% | -12.4% | 1255 |
| FRX@2004-01-02 |  | -0.091% | -7.6% | 122 |
| CRK@2004-01-02 | CRK | 0.072% | 6.0% | 312 |
| ANAC@2010-11-24 |  | -0.070% | -5.9% | 568 |
| LL@2007-11-09 | LL | 0.069% | 5.8% | 1548 |
| AMCXV@2011-06-16 | AMCX | -0.069% | -5.8% | 1990 |
| CHEF@2011-07-28 | CHEF | -0.065% | -5.5% | 796 |
| BWS@2004-01-02 | CAL | -0.063% | -5.3% | 1990 |
| KERX@2004-01-02 | KERX | 0.062% | 5.2% | 755 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00400 | 171.6% | -0.6865% | -5.8% |  |
| 2014-02-18 | FRX@2004-01-02 | FRX | -0.02437 | 27.5% | -0.6707% | -5.7% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00691 | 88.3% | -0.6106% | -5.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00667 | 83.0% | -0.5530% | -4.7% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00671 | 71.9% | -0.4830% | -4.1% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00545 | 84.4% | -0.4599% | -3.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00306 | 146.0% | -0.4472% | -3.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00445 | 98.0% | -0.4357% | -3.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00400 | 108.0% | -0.4319% | -3.6% |  |
| 2019-12-05 | SAGE@2014-07-18 | SAGE | -0.00705 | -59.7% | 0.4209% | 3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.01 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **49,870**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
