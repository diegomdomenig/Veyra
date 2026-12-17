# r2_pa3_voltime_resid_s

Minus the 60-session OU s-score of the PCA residual (15 frozen eigenportfolios, rebuilt every 21 sessions) of returns in trading time, x min(Vbar10 / dv, 3); bars to t-1.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.06 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.56 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 92% / 14% / -20% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.85 |
| IC t-stat (Newey-West, 10 lags) | -1.32 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0024 / -1.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.64% |
| daily turnover | 6.4% |
| cost-model cost a year | 2.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / 1.63% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.73 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.73 |
| residual Sharpe after momentum and reversal | 1.06 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.61 |
| rank IC x 100 | -0.24 | -0.23 |
| IC t-stat | -1.32 | -1.00 |
| P&L t-stat, gross, unsmoothed | 1.05 | 1.18 |
| Sharpe, gross, best-net half-life | 0.71 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.71 | **1.06** | -0.27 | 0.13 | 0.41 |
| unsmoothed (h0) | 0.66 | 0.75 | -0.02 | 0.27 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.34 | -0.04 | -0.04 | 0.02 | 0.31 | -0.56 | -0.24 | 0.05 | -0.34 | 0.06 | 0.02 | -0.11 | -0.04 | 0.02 | 0.44 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.72 | 0.66 | -3.35% | 4.39% | 34.8% |
| 2 | -0.61 | 0.56 | -1.18% | 2.01% | 16.0% |
| 5 | -0.42 | 0.44 | -0.82% | 1.43% | 11.3% |
| 10 | -0.24 | 0.48 | -0.47% | 1.17% | 9.3% |
| 20 | 0.04 | 0.64 | 0.07% | 1.00% | 7.9% |
| 40 | 0.20 | 0.70 | 0.46% | 0.87% | 6.9% |
| 60 | 0.27 | 0.71 | 0.64% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.12 | -0.12 | -0.10 | -0.02 | -0.09 | -0.17 | -0.10 | -0.12 | -0.06 | -0.12 | -0.16 | -0.21 | -0.15 | -0.22 | -0.20 | -0.23 | -0.21 | -0.15 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.49 | 0.57 | 0.16 | -0.08 | -2.20 | 0.57 | 0.16 |
| 2023 | 0.00 | 0.88 | 0.40 | 1.65 | -1.12 | 0.88 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.71

- Top 1% of name-days: 92% of the gross P&L (14% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.29% against 1.70%).
- Against the market: long side 0.07% a year (Sharpe 0.04), short side 1.63% (Sharpe 1.24; positive = its names lagged the market); long share 4%. Raw: long 0.92%, short 0.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.05% | 0.04 | 0.35 |
| mid | 98% | 1.66% | 1.40 | 0.34 |
| high | -1% | -0.01% | -0.01 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | 0.283% | 16.7% | 81 |
| RXDX@2021-03-12 |  | 0.250% | 14.7% | 187 |
| RNA@2020-06-12 | RNA | -0.185% | -10.9% | 210 |
| NINE@2018-01-19 | NINE | -0.174% | -10.3% | 81 |
| PSAC@2020-09-02 | FFIE | -0.152% | -8.9% | 18 |
| CRTX@2019-05-09 | CRTX | 0.144% | 8.5% | 39 |
| NAKD@2015-12-18 | CENN | -0.131% | -7.7% | 20 |
| SI@2019-11-07 | SI | -0.125% | -7.4% | 314 |
| AAOI@2013-09-26 | AAOI | -0.123% | -7.3% | 82 |
| COIN@2021-04-14 | COIN | -0.123% | -7.3% | 438 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00238 | 259.7% | 0.6182% | 18.3% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00304 | 165.7% | 0.5038% | 14.9% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | 0.00216 | 95.5% | 0.2058% | 6.1% |  |
| 2022-04-26 | PTGX@2016-08-11 | PTGX | -0.00356 | -49.9% | 0.1777% | 5.3% |  |
| 2022-07-25 | HCCHW@2018-07-18 | RDBX | 0.00216 | 82.0% | 0.1771% | 5.2% |  |
| 2023-10-04 | NUVL@2021-07-29 | NUVL | -0.00373 | 35.6% | -0.1328% | -3.9% |  |
| 2023-09-27 | PSAC@2020-09-02 | FFIE | 0.00273 | -44.3% | -0.1211% | -3.6% |  |
| 2023-09-07 | YEXT@2017-04-13 | YEXT | -0.00420 | -27.9% | 0.1170% | 3.5% |  |
| 2023-03-24 | SI@2019-11-07 | SI | 0.00208 | 52.2% | 0.1085% | 3.2% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | 0.00189 | -56.7% | -0.1073% | -3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.66

- Top 1% of name-days: 147% of the gross P&L (10% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.98% against 1.29%).
- Against the market: long side 0.22% a year (Sharpe 0.20), short side 1.06% (Sharpe 1.08; positive = its names lagged the market); long share 17%. Raw: long 1.08%, short 0.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -38% | -0.49% | -0.47 | 0.34 |
| mid | 80% | 1.02% | 1.03 | 0.33 |
| high | 58% | 0.75% | 0.80 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NOVA@2019-07-25 | NOVA | 0.124% | 9.7% | 500 |
| SNTA@2007-02-06 | MDGL | 0.117% | 9.1% | 494 |
| RSVA@2021-01-05 | ENVX | 0.117% | 9.1% | 500 |
| CVNA@2017-04-28 | CVNA | -0.112% | -8.7% | 480 |
| LYFT@2019-03-29 | LYFT | 0.097% | 7.5% | 499 |
| SI@2019-11-07 | SI | -0.096% | -7.5% | 306 |
| RUN@2015-08-05 | RUN | 0.095% | 7.4% | 501 |
| PRVB@2018-07-24 | PRVB | 0.090% | 7.0% | 60 |
| MARA@2014-07-28 | MARA | -0.090% | -7.0% | 478 |
| NNOX@2020-08-21 | NNOX | -0.089% | -7.0% | 500 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00095 | 268.1% | 0.2541% | 9.9% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00072 | 259.7% | 0.1862% | 7.3% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00096 | 165.7% | 0.1591% | 6.2% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00078 | 124.8% | -0.0967% | -3.8% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00043 | 198.9% | -0.0863% | -3.4% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | 0.00119 | 69.4% | 0.0829% | 3.2% |  |
| 2022-07-25 | HCCHW@2018-07-18 | RDBX | 0.00090 | 82.0% | 0.0740% | 2.9% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00071 | 99.7% | -0.0705% | -2.8% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00090 | 67.7% | 0.0612% | 2.4% |  |
| 2022-08-05 | CVNA@2017-04-28 | CVNA | -0.00150 | 40.1% | -0.0600% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.58 | -0.27 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **358**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
