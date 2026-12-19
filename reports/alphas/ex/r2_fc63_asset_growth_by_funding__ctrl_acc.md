# r2_fc63_asset_growth_by_funding__ctrl_acc

Control: accruals on the same book, -(net_income_ttm - cfo_ttm) / AX[4] (__cfo minus the catalogue main); growers only (SD4(AX) / AX[4] > 0.05); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.57 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 13% / 4% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 2.35 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 2.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.08 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.35% / 0.15% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.53 |
| residual Sharpe after momentum and reversal | 0.57 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.49 |
| rank IC x 100 | 0.18 | 0.11 |
| IC t-stat | 2.35 | 1.22 |
| P&L t-stat, gross, unsmoothed | 2.08 | 1.69 |
| Sharpe, gross, best-net half-life | 0.66 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.29 |
| best-net half-life | 0 | 0 |
| style R² | 0.26 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.57** | 0.16 | -0.00 | 0.10 |
| unsmoothed (h0) | 0.66 | 0.57 | 0.16 | -0.00 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.00 | 0.30 | -0.05 | -0.04 | 0.13 | 0.26 | -0.01 | 0.15 | -0.06 | -0.25 | -0.29 | -0.36 | -0.28 | 0.21 | 0.26 | 0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.31 | 0.66 | 0.71% | 0.52% | 4.1% |
| 2 | 0.23 | 0.53 | 0.51% | 0.43% | 3.4% |
| 5 | 0.19 | 0.48 | 0.43% | 0.40% | 3.1% |
| 10 | 0.19 | 0.47 | 0.42% | 0.37% | 2.9% |
| 20 | 0.21 | 0.48 | 0.46% | 0.34% | 2.7% |
| 40 | 0.19 | 0.46 | 0.40% | 0.32% | 2.5% |
| 60 | 0.16 | 0.43 | 0.34% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.16 | 0.14 | 0.13 | 0.13 | 0.12 | 0.12 | 0.12 | 0.13 | 0.12 | 0.12 | 0.11 | 0.12 | 0.11 | 0.11 | 0.11 | 0.10 | 0.10 | 0.08 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -0.28 | -0.76 | -0.28 | -0.76 | -0.28 | -0.76 |
| 2013 | 0.14 | 1.04 | 0.55 | 1.04 | 0.55 | 1.04 | 0.55 |
| 2014 | 0.16 | 0.82 | 0.44 | 0.82 | 0.44 | 0.82 | 0.44 |
| 2015 | 0.08 | -0.10 | -0.44 | -0.10 | -0.44 | -0.10 | -0.44 |
| 2016 | -0.07 | 0.67 | 0.37 | 0.67 | 0.37 | 0.67 | 0.37 |
| 2017 | 0.48 | 1.19 | 0.83 | 1.19 | 0.83 | 1.19 | 0.83 |
| 2018 | 0.71 | 1.38 | 1.09 | 1.38 | 1.09 | 1.38 | 1.09 |
| 2019 | -0.11 | -0.56 | -0.92 | -0.56 | -0.92 | -0.56 | -0.92 |
| 2020 | 0.38 | 0.99 | 0.73 | 0.99 | 0.73 | 0.99 | 0.73 |
| 2021 | 0.09 | 1.33 | 0.94 | 1.33 | 0.94 | 1.33 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: 32% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.38% against 1.48%).
- Against the market: long side 1.35% a year (Sharpe 0.46), short side 0.15% (Sharpe 0.07; positive = its names lagged the market); long share 90%. Raw: long 9.21%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.17% | 0.14 | 0.31 |
| mid | 56% | 0.83% | 0.64 | 0.36 |
| high | 33% | 0.49% | 0.45 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.141% | 9.5% | 2238 |
| ADPT@2014-06-25 | ADPT | 0.098% | 6.6% | 420 |
| TTD@2016-09-21 | TTD | -0.094% | -6.3% | 1039 |
| PBYI@2012-10-19 | PBYI | -0.087% | -5.9% | 1239 |
| ICPT@2012-10-11 | ICPT | 0.081% | 5.5% | 1269 |
| RUN@2015-08-05 | RUN | -0.079% | -5.4% | 1300 |
| PANW@2012-07-20 | PANW | 0.075% | 5.1% | 2008 |
| BLUE@2013-06-19 | BLUE | -0.072% | -4.8% | 1051 |
| AMD@2004-01-02 | AMD | -0.066% | -4.4% | 1199 |
| AMZN@2004-01-02 | AMZN | 0.064% | 4.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00237 | 281.1% | 0.6659% | 4.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00285 | 171.6% | -0.4886% | -3.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00391 | 114.4% | 0.4474% | 3.0% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | -0.00424 | 72.9% | -0.3091% | -2.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00301 | 91.1% | -0.2746% | -1.9% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00311 | 72.4% | -0.2248% | -1.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00217 | 99.8% | 0.2162% | 1.5% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00315 | -68.0% | 0.2143% | 1.5% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00303 | 70.5% | -0.2139% | -1.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00218 | 98.0% | 0.2134% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.23 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **88,937**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
