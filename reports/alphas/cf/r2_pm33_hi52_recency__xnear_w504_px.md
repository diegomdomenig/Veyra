# r2_pm33_hi52_recency__xnear_w504_px

__xnear on the 504-session price-only closing high.

Family PM, catalogue idea PM33; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.68** |
| Sharpe, gross, unsmoothed | -0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.94 / -0.94 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.51 / -0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -9% / 11% / 35% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 0.90 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 0.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.75 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.11 |
| Sharpe, net, traded one session later | -1.02 |
| Sharpe, net of the cost model ($100M) | -1.34 |
| annual return, net of 5 bps | -1.99% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / -1.65% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.61.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.68 | -0.66 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | -0.68 | -0.71 |
| residual Sharpe after momentum and reversal | -0.94 | -1.03 |
| Sharpe, gross, returns clipped at ±30% | -0.51 | -0.65 |
| rank IC x 100 | 0.18 | -0.01 |
| IC t-stat | 0.90 | -0.05 |
| P&L t-stat, gross, unsmoothed | -0.75 | -0.94 |
| Sharpe, gross, best-net half-life | -0.69 | -0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.02 | -0.80 |
| best-net half-life | 2 | 60 |
| style R² | 0.41 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.68 | **-0.94** | 0.15 | 0.15 | 0.22 |
| unsmoothed (h0) | -0.68 | -0.94 | 0.15 | 0.15 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.26 | 0.22 | 0.07 | -0.13 | 0.12 | 0.32 | -0.16 | 0.39 | -0.13 | -0.10 | -0.14 | -0.02 | -0.12 | 0.31 | 0.41 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.11 | -0.68 | -2.16% | 0.58% | 4.6% |
| 2 | -1.02 | -0.69 | -1.99% | 0.41% | 3.2% |
| 5 | -1.03 | -0.71 | -1.99% | 0.36% | 2.9% |
| 10 | -1.05 | -0.75 | -2.03% | 0.34% | 2.7% |
| 20 | -1.08 | -0.79 | -2.09% | 0.32% | 2.6% |
| 40 | -1.07 | -0.78 | -2.09% | 0.31% | 2.5% |
| 60 | -1.07 | -0.79 | -2.12% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.20 | 0.21 | 0.22 | 0.23 | 0.24 | 0.25 | 0.23 | 0.25 | 0.27 | 0.27 | 0.24 | 0.24 | 0.23 | 0.23 | 0.24 | 0.22 | 0.23 | 0.21 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.12 | -1.31 | -1.67 | -1.31 | -1.67 | -1.27 | -1.56 |
| 2023 | 0.24 | 0.24 | -0.30 | 0.24 | -0.30 | 0.16 | -0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.68

- Top 1% of name-days: -9% of the gross P&L (11% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe -0.51 (return a year -0.98% against -1.33%).
- Against the market: long side 0.34% a year (Sharpe 0.22), short side -1.68% (Sharpe -0.84; positive = its names lagged the market); long share -25%. Raw: long 1.27%, short -2.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | -0.81% | -0.92 | 0.35 |
| mid | 24% | -0.32% | -0.32 | 0.34 |
| high | 15% | -0.20% | -0.20 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RXDX@2021-03-12 |  | 0.135% | -10.1% | 167 |
| PRVB@2018-07-24 |  | -0.123% | 9.2% | 81 |
| SI@2019-11-07 | SI | -0.122% | 9.1% | 314 |
| EVA@2015-04-29 | EVA | -0.117% | 8.7% | 378 |
| GOSS@2019-02-08 | GOSS | -0.113% | 8.5% | 252 |
| CUTR@2004-03-31 | CUTR | -0.106% | 8.0% | 461 |
| RVNC@2014-02-06 | RVNC | -0.106% | 8.0% | 501 |
| MAXN@2020-08-27 | MAXN | -0.102% | 7.6% | 272 |
| SMCI@2007-03-29 | SMCI | 0.099% | -7.4% | 376 |
| TREE@2008-08-21 | TREE | 0.086% | -6.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00110 | 259.7% | -0.2852% | 10.8% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00129 | 165.7% | 0.2129% | -8.0% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00108 | 135.8% | -0.1469% | 5.5% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00054 | 268.1% | -0.1438% | 5.4% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00084 | 124.8% | -0.1046% | 3.9% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | 0.00133 | -74.6% | -0.0993% | 3.7% |  |
| 2022-08-03 | PING@2019-09-19 | PING | -0.00152 | 60.7% | -0.0925% | 3.5% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00106 | -83.1% | 0.0885% | -3.3% | yes |
| 2023-07-28 | RETA@2016-05-26 | RETA | -0.00147 | 54.0% | -0.0792% | 3.0% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00084 | 92.9% | -0.0777% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.15 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **3,158**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
