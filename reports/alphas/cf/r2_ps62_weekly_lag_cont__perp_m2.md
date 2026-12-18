# r2_ps62_weekly_lag_cont__perp_m2

__perp with M = 2 (weekly lags 5 and 10).

Family PS, catalogue idea PS62; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.05** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.10 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.04 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -386% / 10% / -43% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 0.70 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.77 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.84 |
| Sharpe, net, traded one session later | -1.62 |
| Sharpe, net of the cost model ($100M) | -5.58 |
| annual return, net of 5 bps | -4.61% |
| daily turnover | 33.8% |
| cost-model cost a year | 14.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.49% / 1.35% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | 0.22 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.05 | -0.19 |
| residual Sharpe after momentum and reversal | 0.10 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | 0.39 |
| rank IC x 100 | 0.14 | -0.11 |
| IC t-stat | 0.70 | -0.27 |
| P&L t-stat, gross, unsmoothed | 0.07 | -0.29 |
| Sharpe, gross, best-net half-life | -0.04 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.77 | -1.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.05 | **0.10** | -0.03 | -0.09 | 0.03 |
| unsmoothed (h0) | 0.05 | 0.10 | -0.03 | -0.09 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.05 | -0.14 | -0.05 | 0.01 | -0.01 | -0.26 | -0.02 | -0.01 | -0.09 | 0.20 | 0.17 | 0.23 | 0.11 | -0.02 | 0.19 | -2.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.84 | 0.05 | -17.98% | 17.85% | 141.6% |
| 2 | -5.59 | -0.50 | -13.50% | 12.04% | 95.5% |
| 5 | -4.02 | -0.38 | -10.22% | 9.01% | 71.5% |
| 10 | -3.21 | -0.29 | -8.35% | 7.34% | 58.3% |
| 20 | -2.64 | -0.24 | -6.83% | 5.95% | 47.3% |
| 40 | -2.12 | -0.15 | -5.43% | 4.79% | 38.0% |
| 60 | -1.77 | -0.04 | -4.61% | 4.25% | 33.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | -0.06 | -0.34 | 0.33 | 0.15 | 0.05 | -0.12 | -0.38 | 0.21 | 0.27 | 0.19 | -0.15 | -0.65 | -0.25 | 0.31 | 0.36 | -0.26 | -0.34 | 0.07 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.14 | -0.96 | -7.74 | -0.96 | -7.74 | 0.04 | -1.70 |
| 2023 | 0.43 | 1.55 | -8.37 | 1.55 | -8.37 | -0.13 | -1.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.05

- Top 1% of name-days: -386% of the gross P&L (10% of the absolute contributions); top 10 names: -43%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.08% against 0.11%).
- Against the market: long side 0.24% a year (Sharpe 0.20), short side -0.10% (Sharpe -0.08; positive = its names lagged the market); long share 168%. Raw: long 1.16%, short -1.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 617% | 0.71% | 0.62 | 0.34 |
| mid | -148% | -0.17% | -0.15 | 0.34 |
| high | -369% | -0.42% | -0.39 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.166% | -144.7% | 501 |
| IMGN@2004-01-02 | IMGN | 0.106% | 92.0% | 210 |
| CHWY@2019-06-14 | CHWY | -0.103% | -89.6% | 501 |
| CVNA@2017-04-28 | CVNA | 0.101% | 88.2% | 481 |
| FATE@2013-10-01 | FATE | 0.091% | 78.9% | 376 |
| OSTK@2004-01-02 | BYON | -0.081% | -70.9% | 501 |
| SI@2019-11-07 | SI | 0.080% | 69.2% | 314 |
| ETSY@2015-04-16 | ETSY | -0.077% | -67.3% | 501 |
| TPIC@2016-07-22 | TPIC | 0.074% | 64.6% | 439 |
| AEHR@2004-01-02 | AEHR | -0.073% | -63.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00092 | 268.1% | -0.2468% | -108.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00081 | 198.9% | 0.1620% | 70.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00074 | 135.8% | 0.1005% | 44.0% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00075 | 124.8% | 0.0940% | 41.2% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | -0.00149 | -61.5% | 0.0916% | 40.1% |  |
| 2023-03-24 | SI@2019-11-07 | SI | 0.00172 | 52.2% | 0.0896% | 39.2% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00095 | 93.9% | 0.0888% | 38.9% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00125 | 69.3% | -0.0868% | -38.0% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00095 | 87.5% | 0.0832% | 36.4% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | 0.00124 | -63.8% | -0.0792% | -34.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | -0.03 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **5,286**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
