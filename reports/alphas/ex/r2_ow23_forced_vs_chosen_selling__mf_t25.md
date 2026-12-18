# r2_ow23_forced_vs_chosen_selling__mf_t25

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, forced at -25%.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 22% / -38% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.61 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.19 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.06% / 0.50% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.48 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.37 | 0.48 |
| residual Sharpe after momentum and reversal | 0.35 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.53 |
| rank IC x 100 | -0.05 | 0.07 |
| IC t-stat | -0.61 | 0.91 |
| P&L t-stat, gross, unsmoothed | 1.19 | 1.56 |
| Sharpe, gross, best-net half-life | 0.27 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | 0.00 |
| best-net half-life | 10 | 2 |
| style R² | 0.04 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.37 | **0.35** | 0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.37 | 0.35 | 0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | -0.13 | -0.00 | 0.04 | -0.04 | -0.03 | 0.03 | -0.10 | 0.04 | 0.12 | 0.06 | 0.08 | 0.07 | -0.09 | 0.04 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.37 | -0.45% | 0.88% | 7.0% |
| 2 | -0.17 | 0.32 | -0.31% | 0.65% | 5.2% |
| 5 | -0.17 | 0.28 | -0.31% | 0.56% | 4.4% |
| 10 | -0.17 | 0.27 | -0.29% | 0.50% | 3.9% |
| 20 | -0.19 | 0.22 | -0.31% | 0.43% | 3.4% |
| 40 | -0.29 | 0.10 | -0.46% | 0.37% | 2.9% |
| 60 | -0.32 | 0.06 | -0.50% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.09 | -0.12 | -0.11 | -0.08 | -0.09 | -0.08 | -0.06 | -0.06 | -0.07 | -0.06 | -0.03 | -0.03 | -0.00 | -0.01 | -0.04 | -0.04 | -0.03 | -0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -0.11 | -0.90 | -0.11 | -0.90 | -0.33 | -0.88 |
| 2013 | 0.01 | 1.16 | 0.37 | 1.16 | 0.37 | 1.16 | 0.64 |
| 2014 | -0.21 | 0.81 | -0.03 | 0.81 | -0.03 | 0.60 | 0.02 |
| 2015 | -0.28 | -0.18 | -0.88 | -0.18 | -0.88 | 0.46 | -0.03 |
| 2016 | 0.21 | -0.28 | -1.00 | -0.28 | -1.00 | -1.47 | -1.98 |
| 2017 | 0.31 | 1.59 | 0.98 | 1.59 | 0.98 | 1.42 | 0.98 |
| 2018 | 0.15 | 0.71 | 0.08 | 0.71 | 0.08 | 0.56 | 0.12 |
| 2019 | -0.04 | 1.35 | 0.71 | 1.35 | 0.71 | 0.69 | 0.24 |
| 2020 | 0.04 | -1.34 | -1.83 | -1.34 | -1.83 | -0.56 | -0.93 |
| 2021 | -0.65 | 0.76 | 0.36 | 0.76 | 0.36 | 0.40 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.37

- Top 1% of name-days: 62% of the gross P&L (22% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.70% against 0.69%).
- Against the market: long side -0.01% a year (Sharpe -0.01), short side 0.69% (Sharpe 0.44; positive = its names lagged the market); long share -1%. Raw: long 7.86%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 0.56% | 0.41 | 0.32 |
| mid | 28% | 0.19% | 0.12 | 0.36 |
| high | -8% | -0.06% | -0.06 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | -0.098% | -14.2% | 1913 |
| AIMT@2015-08-06 |  | -0.067% | -9.8% | 945 |
| RNG@2013-09-27 | RNG | 0.057% | 8.2% | 1616 |
| MGNX@2013-10-10 | MGNX | 0.054% | 7.9% | 1742 |
| KKD@2004-01-02 |  | -0.054% | -7.8% | 1152 |
| CCXI@2012-02-08 | CCXI | -0.053% | -7.6% | 483 |
| NTLA@2016-05-06 | NTLA | -0.052% | -7.6% | 1048 |
| CHGO@2004-01-02 | BJRI | -0.050% | -7.2% | 2517 |
| TTD@2016-09-21 | TTD | -0.049% | -7.2% | 1070 |
| COHR@2004-01-02 | COHR | 0.048% | 7.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00413 | 171.6% | -0.7085% | -10.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00205 | 230.9% | 0.4743% | 6.9% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00386 | 83.4% | -0.3222% | -4.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00318 | 96.0% | -0.3056% | -4.4% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00432 | -69.6% | -0.3009% | -4.4% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00431 | 68.1% | -0.2936% | -4.3% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00443 | -61.8% | 0.2742% | 4.0% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00288 | 92.5% | 0.2660% | 3.9% |  |
| 2016-11-14 | DVAX@2004-02-19 | DVAX | 0.00409 | -64.7% | -0.2643% | -3.8% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00362 | -72.0% | 0.2603% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.06 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **25,636**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
