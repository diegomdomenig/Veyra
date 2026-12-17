# r2_ps11_voltime_rev__bot

PS11 main within the less liquid half.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.04 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 89% / 12% / 4% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.81 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -1.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.67 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.64 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -1.42 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 13.6% |
| cost-model cost a year | 6.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.36% / 0.31% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.63 |
| residual Sharpe after momentum and reversal | -0.04 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.64 |
| rank IC x 100 | -0.08 | -0.04 |
| IC t-stat | -0.81 | -0.32 |
| P&L t-stat, gross, unsmoothed | 1.67 | 1.65 |
| Sharpe, gross, best-net half-life | 0.47 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.52 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.67 | **-0.04** | 0.00 | 0.81 | 0.82 |
| unsmoothed (h0) | 0.67 | -0.04 | 0.00 | 0.81 | 0.82 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.36 | 0.05 | -0.12 | 0.04 | 0.21 | -0.40 | -0.49 | -0.13 | -0.29 | 0.17 | 0.28 | 0.16 | 0.08 | -0.07 | 0.52 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.64 | 0.67 | -5.49% | 7.49% | 59.4% |
| 2 | -0.74 | 0.56 | -2.60% | 4.32% | 34.3% |
| 5 | -0.42 | 0.53 | -1.47% | 3.09% | 24.5% |
| 10 | -0.17 | 0.56 | -0.60% | 2.32% | 18.4% |
| 20 | -0.08 | 0.47 | -0.29% | 1.72% | 13.6% |
| 40 | -0.13 | 0.28 | -0.50% | 1.29% | 10.2% |
| 60 | -0.19 | 0.17 | -0.71% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.13 | -0.18 | -0.29 | -0.25 | -0.16 | -0.15 | -0.10 | -0.06 | 0.03 | 0.13 | 0.11 | 0.02 | -0.09 | -0.05 | -0.02 | -0.06 | -0.04 | -0.07 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 2.55 | -1.92 | 2.55 | -1.92 | 1.54 | 0.67 |
| 2013 | -0.10 | 1.12 | -4.17 | 1.12 | -4.17 | -1.13 | -2.21 |
| 2014 | -0.10 | -0.48 | -4.15 | -0.48 | -4.15 | -0.27 | -0.94 |
| 2015 | -0.18 | 0.44 | -2.78 | 0.44 | -2.78 | -0.61 | -1.19 |
| 2016 | -0.45 | -1.58 | -4.82 | -1.58 | -4.82 | 0.84 | 0.12 |
| 2017 | -0.03 | -0.03 | -3.66 | -0.03 | -3.66 | 0.75 | -0.07 |
| 2018 | 0.13 | 1.35 | -2.19 | 1.35 | -2.19 | -0.25 | -1.00 |
| 2019 | -0.49 | -0.99 | -4.68 | -0.99 | -4.68 | 1.53 | 0.82 |
| 2020 | 0.33 | 2.19 | 1.20 | 2.19 | 1.20 | 0.79 | 0.53 |
| 2021 | -0.14 | 0.48 | -1.64 | 0.48 | -1.64 | 1.24 | 0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.67

- Top 1% of name-days: 89% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 2.17% against 2.25%).
- Against the market: long side 1.43% a year (Sharpe 0.56), short side 0.81% (Sharpe 0.36; positive = its names lagged the market); long share 64%. Raw: long 9.29%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 1.09% | 0.48 | 0.67 |
| mid | 52% | 1.16% | 0.74 | 0.33 |
| high | -0% | -0.00% | -0.29 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.064% | -2.9% | 1190 |
| CENX@2004-01-02 | CENX | 0.057% | 2.5% | 1532 |
| NAHC@2005-04-21 | HOLI | 0.055% | 2.4% | 2390 |
| CSTM@2013-05-23 | CSTM | 0.054% | 2.4% | 1665 |
| GCO@2004-01-02 | GCO | 0.053% | 2.4% | 2257 |
| MXWL@2004-01-02 | MXWL | -0.051% | -2.3% | 901 |
| CVI@2007-10-23 | CVI | -0.049% | -2.2% | 2162 |
| ICPT@2004-01-02 | ICPT | -0.049% | -2.2% | 297 |
| MGNX@2013-10-10 | MGNX | 0.046% | 2.1% | 1651 |
| CHRS@2014-11-06 | CHRS | 0.046% | 2.1% | 1490 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00207 | 171.6% | 0.3555% | 1.6% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00108 | 281.1% | -0.3046% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00144 | 193.5% | 0.2791% | 1.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00232 | 108.0% | -0.2508% | -1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00199 | 119.6% | 0.2384% | 1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00164 | 145.0% | 0.2381% | 1.1% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00217 | 109.7% | 0.2378% | 1.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00212 | 95.1% | -0.2016% | -0.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00225 | -87.3% | -0.1961% | -0.9% | yes |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00256 | -72.0% | -0.1843% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.06 | -1.16 |

## Trials

Trials in this window, every evaluation counted: **4,412**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
