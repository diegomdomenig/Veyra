# r2_pr17_predicted_jump_premium__annual_q12_any

As __annual_q12_w14 on price-volume or volume-only events.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.67** |
| Sharpe, gross, unsmoothed | -0.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.70 / -0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.64 / -0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 9% / -47% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 1.36 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.00 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | -3.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.02 |
| Sharpe, net, traded one session later | -3.61 |
| Sharpe, net of the cost model ($100M) | -6.77 |
| annual return, net of 5 bps | -3.54% |
| daily turnover | 19.9% |
| cost-model cost a year | 7.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / -1.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.23.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.67 | -0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.67 | -0.57 |
| residual Sharpe after momentum and reversal | -0.70 | -0.68 |
| Sharpe, gross, returns clipped at ±30% | -0.64 | -0.60 |
| rank IC x 100 | 0.24 | -0.33 |
| IC t-stat | 1.36 | -1.60 |
| P&L t-stat, gross, unsmoothed | -1.00 | -0.93 |
| Sharpe, gross, best-net half-life | -0.67 | -1.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -3.02 | -1.54 |
| best-net half-life | 0 | 60 |
| style R² | 0.16 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.67 | **-0.70** | 0.03 | 0.01 | 0.01 |
| unsmoothed (h0) | -0.67 | -0.70 | 0.03 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.10 | 0.14 | 0.10 | 0.07 | 0.22 | 0.12 | -0.06 | 0.15 | -0.11 | -0.13 | -0.22 | -0.16 | -0.22 | 0.12 | 0.16 | -3.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.02 | -0.67 | -3.54% | 2.51% | 19.9% |
| 2 | -3.05 | -1.31 | -3.74% | 1.88% | 14.9% |
| 5 | -3.39 | -2.00 | -4.46% | 1.58% | 12.5% |
| 10 | -3.59 | -2.51 | -5.19% | 1.31% | 10.4% |
| 20 | -3.73 | -2.93 | -6.03% | 1.04% | 8.2% |
| 40 | -3.79 | -3.21 | -6.86% | 0.80% | 6.3% |
| 60 | -3.61 | -3.12 | -6.85% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.19 | 0.11 | 0.03 | -0.01 | -0.04 | 0.05 | 0.04 | -0.00 | 0.02 | 0.12 | 0.08 | 0.00 | 0.06 | 0.09 | 0.11 | 0.22 | 0.17 | 0.04 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.51 | -0.26 | -2.41 | -0.26 | -2.41 | -0.26 | -2.41 |
| 2023 | -0.03 | -1.19 | -3.81 | -1.19 | -3.81 | -1.19 | -3.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.67

- Top 1% of name-days: 32% of the gross P&L (9% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe -0.64 (return a year -0.71% against -0.78%).
- Against the market: long side 0.31% a year (Sharpe 0.35), short side -1.09% (Sharpe -1.00; positive = its names lagged the market); long share -39%. Raw: long 1.14%, short -1.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | -0.36% | -0.42 | 0.32 |
| mid | 37% | -0.29% | -0.40 | 0.33 |
| high | 17% | -0.13% | -0.19 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | -0.112% | 14.3% | 81 |
| MARA@2014-07-28 | MARA | 0.108% | -13.9% | 481 |
| SRG@2015-07-06 | SRG | 0.097% | -12.4% | 501 |
| RUBI@2014-04-02 | MGNI | 0.093% | -11.9% | 501 |
| TGTX@2013-05-30 | TGTX | 0.089% | -11.4% | 416 |
| CRNCV@2019-09-16 | CRNC | 0.089% | -11.4% | 501 |
| CENX@2004-01-02 | CENX | 0.082% | -10.5% | 501 |
| MLHR@2004-01-02 | MLKN | -0.079% | 10.2% | 501 |
| ACMR@2017-11-03 | ACMR | 0.079% | -10.1% | 501 |
| SI@2019-11-07 | SI | -0.075% | 9.7% | 314 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00099 | 259.7% | -0.2568% | 16.5% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00086 | 135.8% | -0.1163% | 7.5% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00124 | -83.1% | 0.1027% | -6.6% | yes |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00092 | 109.2% | -0.1009% | 6.5% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00049 | 198.9% | 0.0975% | -6.3% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | -0.00080 | 95.5% | -0.0759% | 4.9% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00079 | 87.5% | -0.0691% | 4.4% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00083 | -80.6% | 0.0668% | -4.3% | yes |
| 2022-04-29 | ACCD@2020-07-02 | ACCD | -0.00128 | -49.7% | 0.0638% | -4.1% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00100 | -60.9% | 0.0610% | -3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.15 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **442**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
