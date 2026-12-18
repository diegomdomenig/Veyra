# r2_pm33_hi52_recency__xboth_w504

Recency of the 504-session high with its nearness and plain 12-1 momentum regressed out.

Family PM, catalogue idea PM33; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.89** |
| Sharpe, gross, unsmoothed | -0.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.98 / -0.98 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.61 / -0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 11% / 69% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 0.53 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.40 |
| Sharpe, net, traded one session later | -1.32 |
| Sharpe, net of the cost model ($100M) | -1.61 |
| annual return, net of 5 bps | -2.53% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / -2.50% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.89 | -0.88 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | -0.89 | -1.00 |
| residual Sharpe after momentum and reversal | -0.98 | -1.21 |
| Sharpe, gross, returns clipped at ±30% | -0.61 | -0.81 |
| rank IC x 100 | 0.10 | -0.02 |
| IC t-stat | 0.53 | -0.11 |
| P&L t-stat, gross, unsmoothed | -1.02 | -1.34 |
| Sharpe, gross, best-net half-life | -1.04 | -0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.33 | -1.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.89 | **-0.98** | 0.01 | 0.12 | 0.07 |
| unsmoothed (h0) | -0.89 | -0.98 | 0.01 | 0.12 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.34 | 0.08 | 0.12 | -0.13 | 0.13 | -0.14 | -0.20 | 0.49 | -0.22 | -0.09 | -0.19 | 0.02 | -0.11 | 0.20 | 0.41 | -1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.40 | -0.89 | -2.53% | 0.66% | 5.3% |
| 2 | -1.34 | -0.96 | -2.42% | 0.44% | 3.5% |
| 5 | -1.35 | -1.01 | -2.46% | 0.38% | 3.0% |
| 10 | -1.42 | -1.09 | -2.59% | 0.35% | 2.8% |
| 20 | -1.46 | -1.15 | -2.71% | 0.33% | 2.6% |
| 40 | -1.39 | -1.09 | -2.61% | 0.32% | 2.5% |
| 60 | -1.33 | -1.04 | -2.53% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.10 | 0.12 | 0.14 | 0.13 | 0.14 | 0.16 | 0.15 | 0.16 | 0.16 | 0.12 | 0.12 | 0.09 | 0.08 | 0.09 | 0.07 | 0.07 | 0.05 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.03 | -1.76 | -2.22 | -1.76 | -2.22 | -2.20 | -2.47 |
| 2023 | 0.22 | 0.38 | -0.22 | 0.38 | -0.22 | 0.69 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.89

- Top 1% of name-days: -13% of the gross P&L (11% of the absolute contributions); top 10 names: 69%.
- Returns clipped at ±30%: gross Sharpe -0.61 (return a year -1.07% against -1.62%).
- Against the market: long side 0.11% a year (Sharpe 0.10), short side -1.74% (Sharpe -0.98; positive = its names lagged the market); long share -7%. Raw: long 1.04%, short -2.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | -0.57% | -0.62 | 0.35 |
| mid | 50% | -0.81% | -0.80 | 0.34 |
| high | 15% | -0.24% | -0.25 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | -0.138% | 8.5% | 81 |
| CUTR@2004-03-31 | CUTR | -0.117% | 7.2% | 461 |
| GOSS@2019-02-08 | GOSS | -0.113% | 7.0% | 252 |
| CCXI@2012-02-08 |  | -0.113% | 7.0% | 208 |
| MAXN@2020-08-27 | MAXN | -0.113% | 7.0% | 272 |
| RETA@2016-05-26 |  | -0.108% | 6.7% | 439 |
| EVA@2015-04-29 | EVA | -0.106% | 6.6% | 378 |
| SI@2019-11-07 | SI | -0.103% | 6.4% | 314 |
| FHC@2007-07-09 | VERU | -0.099% | 6.2% | 186 |
| RVNC@2014-02-06 | RVNC | -0.097% | 6.0% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00122 | 259.7% | -0.3168% | 9.9% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00061 | 268.1% | -0.1645% | 5.1% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00098 | 165.7% | 0.1628% | -5.1% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00130 | 109.2% | -0.1418% | 4.4% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00095 | 135.8% | -0.1287% | 4.0% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00098 | 124.8% | -0.1222% | 3.8% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00059 | 198.9% | -0.1169% | 3.6% |  |
| 2022-08-03 | PING@2019-09-19 | PING | -0.00183 | 60.7% | -0.1110% | 3.5% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | 0.00126 | -74.6% | -0.0938% | 2.9% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00113 | -83.1% | 0.0935% | -2.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.00 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **1,968**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
