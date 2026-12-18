# r2_pa5_two_level_resid__1530_e

Control for __1530_l0: minus the whole PCA residual over the last 4 full sessions plus the partial day t, over sd (no split).

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.26** |
| Sharpe, gross, unsmoothed | 1.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.09 / 1.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.31 / 1.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 2.47 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 2.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.08 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.33 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | 1.12% |
| daily turnover | 18.0% |
| cost-model cost a year | 5.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.07% / 1.57% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.26 | 1.11 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.26 | 1.11 |
| residual Sharpe after momentum and reversal | 1.09 | 1.00 |
| Sharpe, gross, returns clipped at ±30% | 1.31 | 1.17 |
| rank IC x 100 | 0.34 | 0.35 |
| IC t-stat | 2.47 | 2.40 |
| P&L t-stat, gross, unsmoothed | 3.08 | 2.79 |
| Sharpe, gross, best-net half-life | 1.17 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.33 |
| best-net half-life | 10 | 20 |
| style R² | 0.66 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.26 | **1.09** | 0.00 | 0.66 | 0.69 |
| unsmoothed (h0) | 1.26 | 1.09 | 0.00 | 0.66 | 0.69 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.37 | -0.00 | -0.10 | 0.08 | 0.27 | -0.25 | -0.68 | -0.02 | -0.28 | 0.13 | 0.26 | 0.15 | 0.19 | -0.01 | 0.66 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.33 | 1.26 | -3.96% | 7.48% | 59.3% |
| 2 | -0.25 | 1.22 | -0.75% | 4.19% | 33.2% |
| 5 | 0.15 | 1.21 | 0.47% | 3.00% | 23.8% |
| 10 | 0.36 | 1.17 | 1.12% | 2.26% | 18.0% |
| 20 | 0.34 | 0.95 | 1.09% | 1.68% | 13.3% |
| 40 | 0.19 | 0.64 | 0.64% | 1.26% | 10.0% |
| 60 | 0.08 | 0.47 | 0.29% | 1.09% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | -0.01 | -0.01 | 0.04 | 0.01 | -0.04 | -0.07 | 0.02 | 0.03 | 0.09 | 0.07 | 0.05 | 0.01 | -0.02 | -0.06 | -0.09 | -0.04 | -0.14 | -0.21 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 2.20 | -3.17 | 2.20 | -3.17 | 2.31 | 0.99 |
| 2013 | 0.26 | 1.50 | -4.85 | 1.50 | -4.85 | 0.82 | -0.76 |
| 2014 | 0.31 | 1.13 | -3.39 | 1.13 | -3.39 | 1.26 | -0.08 |
| 2015 | 0.42 | 1.61 | -2.84 | 1.61 | -2.84 | 0.00 | -1.12 |
| 2016 | 0.09 | 1.27 | -2.63 | 1.27 | -2.63 | 2.33 | 1.11 |
| 2017 | 0.78 | 2.12 | -4.08 | 2.12 | -4.08 | 1.17 | -0.40 |
| 2018 | 0.39 | 2.43 | -2.27 | 2.43 | -2.27 | 0.15 | -1.11 |
| 2019 | -0.08 | 0.13 | -4.43 | 0.13 | -4.43 | 1.41 | 0.16 |
| 2020 | 0.86 | 2.07 | 1.00 | 2.07 | 1.00 | 1.65 | 1.30 |
| 2021 | 0.07 | 0.86 | -1.27 | 0.86 | -1.27 | 1.85 | 1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.26

- Top 1% of name-days: 41% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 3.76% against 3.76%).
- Against the market: long side 1.93% a year (Sharpe 1.20), short side 1.84% (Sharpe 1.23; positive = its names lagged the market); long share 51%. Raw: long 9.81%, short -6.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 1.54% | 1.33 | 0.32 |
| mid | 34% | 1.27% | 0.97 | 0.34 |
| high | 26% | 0.96% | 0.80 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KOP@2006-02-01 | KOP | 0.039% | 1.0% | 2501 |
| GCO@2004-01-02 | GCO | 0.034% | 0.9% | 2475 |
| CWEI@2004-01-02 |  | -0.033% | -0.9% | 1336 |
| SGMS@2004-01-02 | SGMS | -0.026% | -0.7% | 2517 |
| BTE@2006-03-27 | BTE | -0.026% | -0.7% | 943 |
| CSTM@2013-05-23 | CSTM | 0.024% | 0.6% | 1611 |
| KRYS@2017-09-20 | KRYS | 0.024% | 0.6% | 503 |
| WNC@2004-01-02 | WNC | 0.023% | 0.6% | 2477 |
| INSM@2004-01-02 | INSM | 0.023% | 0.6% | 1988 |
| HOLI@2008-08-01 | HOLI | 0.023% | 0.6% | 2369 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00086 | 193.5% | 0.1670% | 0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00052 | 295.4% | 0.1535% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00088 | 145.0% | 0.1280% | 0.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00101 | 121.7% | 0.1234% | 0.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00102 | 119.6% | 0.1219% | 0.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00070 | 170.8% | 0.1201% | 0.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00117 | 99.8% | 0.1169% | 0.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00088 | 130.4% | 0.1144% | 0.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00120 | 89.7% | -0.1077% | -0.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00096 | 109.7% | 0.1058% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.21 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **12,840**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
