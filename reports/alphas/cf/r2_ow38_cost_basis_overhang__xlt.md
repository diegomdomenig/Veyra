# r2_ow38_cost_basis_overhang__xlt

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; resid on every price path: as __xpx plus the return t-756 .. t-253 and the 756-session mean-price ratio.

Family OW, catalogue idea OW38; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.38 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.21 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -255% / 16% / 48% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 0.49 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.30 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.17 | 0.30 |
| residual Sharpe after momentum and reversal | 0.38 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.25 |
| rank IC x 100 | 0.12 | 0.51 |
| IC t-stat | 0.49 | 1.87 |
| P&L t-stat, gross, unsmoothed | 0.22 | 0.43 |
| Sharpe, gross, best-net half-life | 0.41 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.38** | 0.03 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.17 | 0.15 | 0.02 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.13 | -0.25 | 0.06 | -0.07 | -0.33 | -0.00 | -0.01 | 0.09 | 0.21 | -0.24 | -0.14 | 0.31 | -0.05 | -0.03 | 0.34 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.17 | -1.29% | 1.44% | 11.4% |
| 2 | -0.27 | 0.13 | -0.64% | 0.71% | 5.6% |
| 5 | -0.15 | 0.18 | -0.35% | 0.53% | 4.2% |
| 10 | -0.10 | 0.19 | -0.25% | 0.45% | 3.6% |
| 20 | -0.04 | 0.24 | -0.09% | 0.40% | 3.2% |
| 40 | 0.06 | 0.33 | 0.15% | 0.37% | 2.9% |
| 60 | 0.14 | 0.41 | 0.33% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.10 | 0.13 | 0.14 | 0.11 | 0.12 | 0.15 | 0.17 | 0.19 | 0.21 | 0.20 | 0.23 | 0.25 | 0.21 | 0.18 | 0.20 | 0.23 | 0.26 | 0.33 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.05 | -0.19 | -0.43 | -0.13 | -0.73 | -0.19 | -0.43 |
| 2023 | 0.29 | 1.17 | 0.88 | 0.55 | -0.30 | 1.17 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: -255% of the gross P&L (16% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.46% against 0.94%).
- Against the market: long side 0.82% a year (Sharpe 0.40), short side 0.10% (Sharpe 0.04; positive = its names lagged the market); long share 89%. Raw: long 1.72%, short -0.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 182% | 1.71% | 1.25 | 0.37 |
| mid | -93% | -0.87% | -0.54 | 0.32 |
| high | 11% | 0.10% | 0.07 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.419% | 44.7% | 439 |
| CVNA@2017-04-28 | CVNA | 0.325% | 34.7% | 481 |
| PRVB@2018-07-24 |  | 0.285% | 30.4% | 81 |
| FRC@2010-12-09 |  | -0.252% | -26.9% | 333 |
| PSAC@2020-09-02 | FFIE | -0.190% | -20.2% | 18 |
| MNDL@2013-06-12 | APPS | 0.176% | 18.8% | 461 |
| BBIO@2019-06-27 | BBIO | -0.161% | -17.2% | 379 |
| VTIQ@2018-06-11 | NKLA | 0.159% | 16.9% | 169 |
| AEHR@2004-01-02 | AEHR | -0.154% | -16.4% | 501 |
| KOD@2018-10-04 | KOD | -0.153% | -16.3% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00246 | 259.7% | 0.6389% | 34.2% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00263 | 198.9% | 0.5223% | 28.0% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00261 | -83.1% | 0.2166% | 11.6% | yes |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00230 | 87.5% | 0.2017% | 10.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00146 | 135.8% | 0.1987% | 10.6% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00072 | 268.1% | -0.1943% | -10.4% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00224 | -80.4% | -0.1799% | -9.6% | yes |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00216 | 75.9% | -0.1638% | -8.8% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | 0.00291 | 56.0% | 0.1630% | 8.7% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00183 | 87.8% | -0.1604% | -8.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: -768% of the gross P&L (16% of the absolute contributions); top 10 names: 161%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.06% against 0.40%).
- Against the market: long side 0.08% a year (Sharpe 0.03), short side 0.33% (Sharpe 0.12; positive = its names lagged the market); long share 19%. Raw: long 1.00%, short -0.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 215% | 0.86% | 0.59 | 0.38 |
| mid | -150% | -0.60% | -0.41 | 0.32 |
| high | 35% | 0.14% | 0.09 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.415% | 104.2% | 434 |
| FRC@2010-12-09 |  | -0.285% | -71.6% | 333 |
| PRVB@2018-07-24 |  | 0.256% | 64.3% | 80 |
| CVNA@2017-04-28 | CVNA | 0.236% | 59.4% | 481 |
| TDOC@2015-07-01 | TDOC | 0.219% | 55.0% | 501 |
| CCXI@2012-02-08 |  | -0.194% | -48.8% | 202 |
| PSAC@2020-09-02 | FFIE | -0.171% | -42.9% | 17 |
| BLI@2004-01-02 | BIG | 0.164% | 41.1% | 461 |
| RAD@2004-01-02 | RAD | -0.158% | -39.8% | 231 |
| IPOA@2017-09-29 | SPCE | 0.158% | 39.7% | 233 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00223 | 259.7% | 0.5791% | 73.2% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00254 | 198.9% | 0.5053% | 63.9% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00241 | 87.8% | -0.2114% | -26.7% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00191 | 109.2% | -0.2080% | -26.3% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00243 | -83.1% | 0.2016% | 25.5% | yes |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00225 | 87.5% | 0.1972% | 24.9% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00237 | 75.9% | -0.1799% | -22.8% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00219 | -80.4% | -0.1758% | -22.2% | yes |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00144 | 118.4% | 0.1698% | 21.5% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | 0.00297 | 56.0% | 0.1666% | 21.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | -0.01 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **2,570**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
