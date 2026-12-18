# r2_pa26_sparse_basket_coint__d10_1530

__d5_1530 over 10 sessions (9 full sessions and the partial day).

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.45** |
| Sharpe, gross, unsmoothed | 1.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.35 / 1.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.58 / 1.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 2.41 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 2.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.47 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.99 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 10.0% |
| cost-model cost a year | 3.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.85% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.45 | 1.29 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.45 | 1.29 |
| residual Sharpe after momentum and reversal | 1.35 | 1.20 |
| Sharpe, gross, returns clipped at ±30% | 1.58 | 1.40 |
| rank IC x 100 | 0.27 | 0.26 |
| IC t-stat | 2.41 | 2.24 |
| P&L t-stat, gross, unsmoothed | 3.47 | 3.25 |
| Sharpe, gross, best-net half-life | 0.87 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.17 |
| best-net half-life | 20 | 20 |
| style R² | 0.49 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.45 | **1.35** | -0.03 | 0.47 | 0.57 |
| unsmoothed (h0) | 1.45 | 1.35 | -0.03 | 0.47 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.30 | -0.02 | -0.12 | 0.09 | 0.21 | -0.47 | -0.34 | -0.11 | -0.36 | 0.20 | 0.26 | 0.19 | 0.19 | -0.10 | 0.49 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.99 | 1.45 | -2.32% | 5.49% | 43.6% |
| 2 | -0.21 | 1.28 | -0.44% | 2.87% | 22.8% |
| 5 | -0.01 | 1.23 | -0.02% | 2.17% | 17.2% |
| 10 | 0.08 | 1.10 | 0.15% | 1.75% | 13.9% |
| 20 | 0.13 | 0.87 | 0.26% | 1.26% | 10.0% |
| 40 | -0.05 | 0.48 | -0.11% | 0.92% | 7.3% |
| 60 | -0.05 | 0.38 | -0.12% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.00 | 0.02 | 0.02 | -0.02 | -0.01 | 0.01 | 0.03 | 0.02 | 0.00 | -0.00 | 0.03 | -0.10 | -0.13 | -0.12 | -0.11 | -0.10 | -0.15 | -0.15 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 2.56 | -2.24 | 2.56 | -2.24 | 2.47 | 1.59 |
| 2013 | 0.10 | 1.07 | -4.99 | 1.07 | -4.99 | 0.42 | -0.78 |
| 2014 | 0.47 | 1.98 | -2.05 | 1.98 | -2.05 | 0.58 | -0.33 |
| 2015 | 0.31 | 0.99 | -3.26 | 0.99 | -3.26 | -0.30 | -1.19 |
| 2016 | 0.35 | 2.41 | -1.83 | 2.41 | -1.83 | 2.25 | 1.26 |
| 2017 | 0.56 | 2.82 | -2.90 | 2.82 | -2.90 | -0.23 | -1.33 |
| 2018 | 0.06 | 2.12 | -2.44 | 2.12 | -2.44 | -0.99 | -1.99 |
| 2019 | -0.04 | -0.21 | -4.20 | -0.21 | -4.20 | 0.40 | -0.42 |
| 2020 | 0.56 | 2.26 | 1.25 | 2.26 | 1.25 | 1.74 | 1.35 |
| 2021 | -0.02 | 1.51 | -0.56 | 1.51 | -0.56 | 1.32 | 0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.45

- Top 1% of name-days: 48% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.58 (return a year 3.50% against 3.42%).
- Against the market: long side 1.87% a year (Sharpe 1.31), short side 1.55% (Sharpe 1.34; positive = its names lagged the market); long share 55%. Raw: long 9.75%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.22% | 1.23 | 0.30 |
| mid | 26% | 0.89% | 0.82 | 0.34 |
| high | 38% | 1.31% | 1.40 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CSTM@2013-05-23 | CSTM | 0.035% | 1.0% | 1509 |
| NVAX@2004-01-02 | NVAX | 0.034% | 1.0% | 866 |
| MGNX@2013-10-10 | MGNX | 0.034% | 1.0% | 1235 |
| ICPT@2012-10-11 | ICPT | -0.031% | -0.9% | 1716 |
| DSW@2005-06-29 | DBI | 0.031% | 0.9% | 2012 |
| HRTX@2014-01-23 | HRTX | 0.031% | 0.9% | 1551 |
| HOLI@2008-08-01 | HOLI | 0.030% | 0.9% | 1888 |
| ASPS@2009-08-10 | ASPS | -0.029% | -0.9% | 1408 |
| CODX@2017-07-12 | CODX | 0.029% | 0.8% | 417 |
| SAH@2004-01-02 | SAH | 0.029% | 0.8% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00127 | 281.1% | -0.3562% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 230.9% | 0.2086% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00104 | 168.1% | -0.1748% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00090 | 193.5% | -0.1746% | -0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00124 | 124.5% | 0.1538% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00136 | 112.4% | -0.1534% | -0.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00098 | 146.0% | 0.1438% | 0.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00143 | -84.5% | 0.1208% | 0.4% | yes |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00148 | -73.9% | 0.1095% | 0.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00116 | -92.8% | 0.1077% | 0.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.07 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **60,902**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
