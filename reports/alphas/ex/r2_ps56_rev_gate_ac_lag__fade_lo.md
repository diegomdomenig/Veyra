# r2_ps56_rev_gate_ac_lag__fade_lo

-z(t-1) only in the bottom third of mean(rho_2, rho_3).

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.43 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.91 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 22% / 9% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.81 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.75 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.25 |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -1.99 |
| annual return, net of 5 bps | -1.56% |
| daily turnover | 18.1% |
| cost-model cost a year | 7.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.46% / 0.52% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.65 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.58 | 0.28 |
| residual Sharpe after momentum and reversal | 0.43 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.69 |
| rank IC x 100 | 0.06 | 0.06 |
| IC t-stat | 0.81 | 0.57 |
| P&L t-stat, gross, unsmoothed | 1.75 | 0.91 |
| Sharpe, gross, best-net half-life | 0.29 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.39 |
| best-net half-life | 40 | 40 |
| style R² | 0.65 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.86 | **0.43** | -0.04 | 0.72 | 0.66 |
| unsmoothed (h0) | 0.58 | 0.19 | 0.02 | 0.40 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.29 | -0.02 | -0.11 | 0.07 | 0.19 | -0.60 | -0.42 | -0.24 | -0.29 | 0.26 | 0.33 | 0.23 | 0.24 | -0.15 | 0.65 | -1.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.47 | 0.58 | -16.02% | 17.45% | 138.5% |
| 2 | -2.25 | 0.86 | -7.48% | 10.10% | 80.1% |
| 5 | -1.25 | 0.83 | -4.15% | 6.67% | 53.0% |
| 10 | -0.74 | 0.77 | -2.42% | 4.68% | 37.2% |
| 20 | -0.53 | 0.55 | -1.71% | 3.24% | 25.7% |
| 40 | -0.48 | 0.29 | -1.56% | 2.27% | 18.1% |
| 60 | -0.49 | 0.16 | -1.63% | 1.90% | 15.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.02 | 0.17 | -0.05 | -0.13 | -0.03 | -0.07 | -0.03 | -0.06 | -0.04 | 0.03 | 0.06 | 0.11 | -0.07 | -0.05 | -0.00 | -0.04 | -0.02 | 0.00 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 2.80 | -2.71 | 2.29 | -6.79 | 1.87 | 0.75 |
| 2013 | 0.15 | 2.26 | -3.73 | 1.30 | -9.71 | 0.25 | -0.98 |
| 2014 | -0.08 | -0.02 | -4.73 | -1.04 | -10.52 | -0.70 | -1.77 |
| 2015 | -0.02 | 0.49 | -3.49 | 0.00 | -7.36 | -1.02 | -1.75 |
| 2016 | 0.04 | 0.66 | -3.47 | 1.08 | -6.39 | 1.20 | 0.11 |
| 2017 | -0.16 | -0.19 | -5.58 | -0.17 | -9.23 | -0.64 | -1.66 |
| 2018 | 0.47 | 2.26 | -1.91 | 3.29 | -4.72 | -0.42 | -1.30 |
| 2019 | -0.21 | -0.89 | -5.18 | -1.19 | -9.65 | 1.36 | 0.49 |
| 2020 | 0.30 | 1.91 | 0.44 | 0.85 | -2.19 | 0.76 | 0.36 |
| 2021 | -0.15 | 0.00 | -2.30 | 0.08 | -4.22 | 0.27 | -0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.86

- Top 1% of name-days: 79% of the gross P&L (22% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 2.97% against 2.87%).
- Against the market: long side 1.45% a year (Sharpe 0.74), short side 1.43% (Sharpe 0.79; positive = its names lagged the market); long share 50%. Raw: long 9.32%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 1.07% | 0.73 | 0.34 |
| mid | 30% | 0.86% | 0.58 | 0.33 |
| high | 33% | 0.94% | 0.63 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SLCA@2012-02-01 | SLCA | 0.064% | 2.2% | 1722 |
| CAKE@2004-01-02 | CAKE | 0.063% | 2.2% | 2276 |
| HYH@2014-11-03 | AVNS | 0.060% | 2.1% | 1485 |
| HOLI@2008-08-01 | HOLI | 0.051% | 1.8% | 2303 |
| CRZO@2004-01-02 |  | 0.048% | 1.7% | 2013 |
| BAS@2005-12-09 | BAS | 0.047% | 1.6% | 1241 |
| SNTA@2007-02-06 | MDGL | 0.046% | 1.6% | 973 |
| SGMS@2004-01-02 | SGMS | -0.044% | -1.5% | 2321 |
| IMMU@2004-01-02 |  | -0.043% | -1.5% | 891 |
| BCEI@2011-12-15 |  | -0.043% | -1.5% | 785 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00309 | 145.0% | 0.4473% | 1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00294 | 112.4% | -0.3299% | -1.2% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00431 | 65.5% | -0.2822% | -1.0% |  |
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.00353 | -65.9% | -0.2325% | -0.8% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00259 | 86.9% | 0.2254% | 0.8% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00264 | 83.9% | -0.2211% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00170 | 130.0% | -0.2210% | -0.8% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00307 | -72.0% | -0.2208% | -0.8% |  |
| 2019-11-25 | LJPC@2004-01-02 | LJPC | 0.00392 | -53.6% | -0.2103% | -0.7% |  |
| 2018-08-29 | GKOS@2015-06-25 | GKOS | -0.00469 | 40.3% | -0.1889% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: 11% of the gross P&L (12% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.70% against 1.68%).
- Against the market: long side 0.69% a year (Sharpe 0.39), short side 1.00% (Sharpe 0.59; positive = its names lagged the market); long share 41%. Raw: long 8.57%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.91% | 0.63 | 0.34 |
| mid | 19% | 0.33% | 0.23 | 0.33 |
| high | 26% | 0.44% | 0.33 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | 0.056% | 3.3% | 599 |
| TEX@2004-01-02 | TEX | 0.055% | 3.3% | 1177 |
| HOLI@2008-08-01 | HOLI | 0.054% | 3.2% | 1313 |
| HTI@2004-11-01 | HALO | -0.054% | -3.2% | 947 |
| OVAS@2013-04-30 | OVAS | -0.053% | -3.2% | 327 |
| MDCA@2004-01-02 | MDCA | 0.051% | 3.0% | 353 |
| CSTM@2013-05-23 | CSTM | 0.051% | 3.0% | 959 |
| CVNA@2017-04-28 | CVNA | 0.050% | 3.0% | 523 |
| BMRN@2004-01-02 | BMRN | 0.049% | 2.9% | 1488 |
| CIE@2009-12-16 | CIE | -0.048% | -2.9% | 281 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00251 | 145.0% | 0.3642% | 2.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00251 | 130.0% | -0.3263% | -1.9% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00355 | 76.2% | 0.2704% | 1.6% |  |
| 2019-10-29 | PCG@2004-01-02 | PCG | 0.00758 | 32.4% | 0.2454% | 1.5% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00333 | -72.0% | -0.2395% | -1.4% |  |
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.00340 | -65.9% | -0.2240% | -1.3% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00322 | -69.4% | 0.2235% | 1.3% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00250 | 86.9% | 0.2175% | 1.3% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00364 | -59.5% | 0.2166% | 1.3% |  |
| 2013-01-02 | ZIP@2011-04-14 | ZIP | 0.00433 | 47.8% | 0.2071% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.01 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **66,271**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
