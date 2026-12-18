# r2_pm33_hi52_recency__xnear_w504

__xnear on the 504-session high.

Family PM, catalogue idea PM33; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.56** |
| Sharpe, gross, unsmoothed | -0.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.78 / -0.78 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.39 / -0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -34% / 11% / 57% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 0.93 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 0.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.61 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.92 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.99 |
| Sharpe, net, traded one session later | -0.92 |
| Sharpe, net of the cost model ($100M) | -1.25 |
| annual return, net of 5 bps | -1.79% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / -1.42% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.56 | -0.66 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | -0.56 | -0.66 |
| residual Sharpe after momentum and reversal | -0.78 | -0.99 |
| Sharpe, gross, returns clipped at ±30% | -0.39 | -0.56 |
| rank IC x 100 | 0.19 | 0.02 |
| IC t-stat | 0.93 | 0.07 |
| P&L t-stat, gross, unsmoothed | -0.61 | -0.87 |
| Sharpe, gross, best-net half-life | -0.58 | -0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.92 | -0.85 |
| best-net half-life | 2 | 60 |
| style R² | 0.40 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.56 | **-0.78** | 0.14 | 0.14 | 0.20 |
| unsmoothed (h0) | -0.56 | -0.78 | 0.14 | 0.14 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.29 | 0.23 | 0.06 | -0.11 | 0.17 | 0.29 | -0.15 | 0.38 | -0.15 | -0.07 | -0.15 | -0.05 | -0.13 | 0.31 | 0.40 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.99 | -0.56 | -1.93% | 0.59% | 4.7% |
| 2 | -0.92 | -0.58 | -1.79% | 0.41% | 3.3% |
| 5 | -0.93 | -0.61 | -1.80% | 0.37% | 2.9% |
| 10 | -0.98 | -0.68 | -1.89% | 0.34% | 2.7% |
| 20 | -1.05 | -0.75 | -2.03% | 0.33% | 2.6% |
| 40 | -1.08 | -0.79 | -2.11% | 0.32% | 2.5% |
| 60 | -1.11 | -0.83 | -2.21% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.20 | 0.22 | 0.23 | 0.25 | 0.26 | 0.27 | 0.27 | 0.27 | 0.30 | 0.29 | 0.25 | 0.25 | 0.24 | 0.23 | 0.25 | 0.22 | 0.22 | 0.20 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.15 | -1.19 | -1.56 | -1.19 | -1.56 | -1.16 | -1.46 |
| 2023 | 0.24 | 0.36 | -0.18 | 0.36 | -0.18 | 0.26 | -0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.56

- Top 1% of name-days: -34% of the gross P&L (11% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe -0.39 (return a year -0.74% against -1.09%).
- Against the market: long side 0.33% a year (Sharpe 0.24), short side -1.43% (Sharpe -0.78; positive = its names lagged the market); long share -30%. Raw: long 1.26%, short -2.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | -0.59% | -0.66 | 0.35 |
| mid | 36% | -0.39% | -0.39 | 0.34 |
| high | 10% | -0.11% | -0.11 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RXDX@2021-03-12 |  | 0.127% | -11.7% | 167 |
| PRVB@2018-07-24 |  | -0.121% | 11.1% | 81 |
| SI@2019-11-07 | SI | -0.111% | 10.1% | 314 |
| GOSS@2019-02-08 | GOSS | -0.110% | 10.1% | 252 |
| RVNC@2014-02-06 | RVNC | -0.110% | 10.1% | 501 |
| CUTR@2004-03-31 | CUTR | -0.109% | 9.9% | 461 |
| MAXN@2020-08-27 | MAXN | -0.101% | 9.2% | 272 |
| EVA@2015-04-29 | EVA | -0.098% | 9.0% | 378 |
| SMCI@2007-03-29 | SMCI | 0.096% | -8.8% | 376 |
| SFIX@2017-11-17 | SFIX | -0.084% | 7.7% | 188 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00108 | 259.7% | -0.2805% | 12.9% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00121 | 165.7% | 0.2004% | -9.2% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00055 | 268.1% | -0.1472% | 6.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00104 | 135.8% | -0.1415% | 6.5% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00083 | 124.8% | -0.1035% | 4.8% |  |
| 2022-08-03 | PING@2019-09-19 | PING | -0.00160 | 60.7% | -0.0973% | 4.5% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | 0.00126 | -74.6% | -0.0942% | 4.3% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00104 | -83.1% | 0.0862% | -4.0% | yes |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00084 | 92.9% | -0.0779% | 3.6% |  |
| 2023-07-28 | RETA@2016-05-26 | RETA | -0.00143 | 54.0% | -0.0773% | 3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.12 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **1,940**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
