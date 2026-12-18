# r2_pa26_sparse_basket_coint__d5_1530_lag

__d5_1530 with the coefficients of the previous rebuild (every spread value at least 21 sessions out of sample).

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.68** |
| Sharpe, gross, unsmoothed | 1.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.65 / 1.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.73 / 1.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 3.27 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 3.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.22 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.70 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -1.20 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 14.0% |
| cost-model cost a year | 4.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.25% / 0.95% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.68 | 1.54 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.68 | 1.54 |
| residual Sharpe after momentum and reversal | 1.65 | 1.56 |
| Sharpe, gross, returns clipped at ±30% | 1.73 | 1.59 |
| rank IC x 100 | 0.36 | 0.35 |
| IC t-stat | 3.27 | 3.07 |
| P&L t-stat, gross, unsmoothed | 4.22 | 4.00 |
| Sharpe, gross, best-net half-life | 1.01 | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.13 |
| best-net half-life | 20 | 20 |
| style R² | 0.52 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.68 | **1.65** | 0.01 | 0.47 | 0.57 |
| unsmoothed (h0) | 1.68 | 1.65 | 0.01 | 0.47 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.33 | -0.04 | -0.09 | 0.10 | 0.24 | -0.39 | -0.48 | -0.06 | -0.32 | 0.15 | 0.25 | 0.18 | 0.20 | -0.05 | 0.52 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.70 | 1.68 | -3.94% | 7.61% | 60.4% |
| 2 | -0.51 | 1.48 | -1.17% | 4.31% | 34.2% |
| 5 | -0.13 | 1.40 | -0.30% | 3.16% | 25.1% |
| 10 | 0.04 | 1.29 | 0.08% | 2.45% | 19.5% |
| 20 | 0.09 | 1.01 | 0.20% | 1.77% | 14.0% |
| 40 | -0.02 | 0.64 | -0.05% | 1.26% | 10.0% |
| 60 | -0.05 | 0.49 | -0.13% | 1.05% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | -0.05 | 0.01 | 0.04 | 0.03 | 0.01 | -0.06 | -0.06 | -0.09 | -0.03 | 0.02 | 0.05 | 0.03 | 0.04 | 0.00 | 0.01 | 0.06 | -0.10 | -0.15 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 3.09 | -3.29 | 3.09 | -3.29 | 2.33 | 1.18 |
| 2013 | 0.43 | 2.79 | -4.83 | 2.79 | -4.83 | 0.71 | -0.92 |
| 2014 | 0.34 | 1.83 | -3.97 | 1.83 | -3.97 | 0.97 | -0.53 |
| 2015 | 0.60 | 2.72 | -3.04 | 2.72 | -3.04 | 0.02 | -1.13 |
| 2016 | 0.13 | 1.67 | -3.37 | 1.67 | -3.37 | 1.78 | 0.65 |
| 2017 | 0.68 | 4.32 | -3.51 | 4.32 | -3.51 | 0.23 | -1.18 |
| 2018 | 0.35 | 2.99 | -2.59 | 2.99 | -2.59 | -0.50 | -1.76 |
| 2019 | -0.10 | -0.18 | -5.57 | -0.18 | -5.57 | -0.41 | -1.45 |
| 2020 | 0.79 | 2.31 | 0.89 | 2.31 | 0.89 | 2.15 | 1.69 |
| 2021 | -0.12 | 0.82 | -1.95 | 0.82 | -1.95 | 1.61 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.68

- Top 1% of name-days: 44% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.73 (return a year 3.86% against 3.92%).
- Against the market: long side 2.23% a year (Sharpe 1.64), short side 1.69% (Sharpe 1.40; positive = its names lagged the market); long share 57%. Raw: long 10.11%, short -6.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 1.65% | 1.63 | 0.29 |
| mid | 32% | 1.27% | 1.23 | 0.34 |
| high | 26% | 1.00% | 1.06 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.037% | 0.9% | 2248 |
| CSTM@2013-05-23 | CSTM | 0.036% | 0.9% | 1471 |
| CHRS@2014-11-06 | CHRS | 0.034% | 0.9% | 1251 |
| SAVE@2011-05-26 | SAVE | -0.030% | -0.8% | 1811 |
| AER@2006-11-21 | AER | -0.029% | -0.7% | 2097 |
| CWEI@2004-01-02 |  | -0.028% | -0.7% | 800 |
| HOLI@2008-08-01 | HOLI | 0.028% | 0.7% | 1880 |
| SAH@2004-01-02 | SAH | 0.028% | 0.7% | 2269 |
| GCA@2005-09-23 | EVRI | 0.027% | 0.7% | 730 |
| KOP@2006-02-01 | KOP | 0.027% | 0.7% | 2196 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00116 | 130.4% | 0.1510% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00118 | 119.6% | 0.1411% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00130 | 99.8% | 0.1293% | 0.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00070 | 170.8% | 0.1195% | 0.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00133 | -89.9% | -0.1194% | -0.3% | yes |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00112 | 103.9% | -0.1165% | -0.3% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00133 | -86.4% | 0.1147% | 0.3% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00104 | 108.0% | 0.1122% | 0.3% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00128 | 85.2% | 0.1092% | 0.3% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00148 | -73.9% | 0.1091% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.20 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **61,560**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
