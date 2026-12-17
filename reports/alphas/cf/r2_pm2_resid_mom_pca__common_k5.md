# r2_pm2_resid_mom_pca__common_k5

PCA factor part (lr - residual), 12-1 T-stat, 5 factors.

Family PM, catalogue idea PM2; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.35** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.30 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.42 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -47% / 12% / -60% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 1.16 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0048 / 1.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.95% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.28% / 1.79% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.35 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.05 | 0.27 |
| residual Sharpe after momentum and reversal | 0.30 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.40 |
| rank IC x 100 | 0.48 | 1.34 |
| IC t-stat | 1.16 | 1.84 |
| P&L t-stat, gross, unsmoothed | -0.07 | 0.46 |
| Sharpe, gross, best-net half-life | 0.35 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.67 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.35 | **0.30** | 0.20 | 0.06 | 0.05 |
| unsmoothed (h0) | -0.05 | -0.11 | 0.21 | 0.01 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.25 | -0.31 | -0.12 | -0.18 | -0.27 | 0.26 | -0.07 | -0.10 | 0.29 | 0.25 | 0.63 | 0.51 | 0.65 | -0.22 | 0.67 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | -0.05 | -1.94% | 1.47% | 11.7% |
| 2 | -0.26 | -0.04 | -1.11% | 0.71% | 5.6% |
| 5 | -0.15 | 0.03 | -0.63% | 0.52% | 4.2% |
| 10 | -0.06 | 0.10 | -0.27% | 0.44% | 3.5% |
| 20 | 0.02 | 0.17 | 0.08% | 0.39% | 3.1% |
| 40 | 0.12 | 0.26 | 0.53% | 0.37% | 2.9% |
| 60 | 0.22 | 0.35 | 0.95% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.37 | 0.33 | 0.26 | 0.28 | 0.32 | 0.38 | 0.35 | 0.27 | 0.31 | 0.27 | 0.26 | 0.20 | 0.31 | 0.36 | 0.26 | 0.34 | 0.32 | 0.28 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.14 | 1.45 | 1.33 | 0.96 | 0.68 | 1.45 | 1.33 |
| 2023 | -0.19 | -1.15 | -1.31 | -1.52 | -2.11 | -1.15 | -1.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.35

- Top 1% of name-days: -47% of the gross P&L (12% of the absolute contributions); top 10 names: -60%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.83% against 1.57%).
- Against the market: long side -0.28% a year (Sharpe -0.14), short side 1.79% (Sharpe 0.64; positive = its names lagged the market); long share -18%. Raw: long 0.57%, short 1.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.08% | -0.05 | 0.33 |
| mid | 69% | 1.08% | 0.65 | 0.34 |
| high | 36% | 0.57% | 0.30 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MAXN@2020-08-27 | MAXN | -0.157% | -10.0% | 272 |
| PRVB@2018-07-24 |  | -0.134% | -8.5% | 81 |
| BHVN@2017-05-04 | BHVN | -0.131% | -8.3% | 439 |
| TSE@2014-06-12 | TSE | -0.126% | -8.0% | 501 |
| RYTM@2017-10-05 | RYTM | -0.107% | -6.8% | 416 |
| VTYX@2021-10-21 | VTYX | -0.101% | -6.4% | 116 |
| SVFC@2021-03-09 | SYM | -0.099% | -6.3% | 146 |
| PSAC@2020-09-02 | FFIE | 0.098% | 6.2% | 20 |
| RETA@2016-05-26 |  | -0.096% | -6.1% | 439 |
| CDLX@2018-02-09 | CDLX | -0.096% | -6.1% | 293 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00113 | 259.7% | -0.2927% | -9.4% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00061 | 268.1% | -0.1623% | -5.2% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | -0.00307 | 50.6% | -0.1552% | -5.0% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00091 | 165.7% | 0.1512% | 4.9% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00157 | -83.1% | 0.1304% | 4.2% | yes |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00139 | 93.9% | 0.1302% | 4.2% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00063 | 198.9% | -0.1259% | -4.0% |  |
| 2022-10-17 | RICE@2020-12-14 | LFG | -0.00229 | 54.1% | -0.1239% | -4.0% |  |
| 2022-07-25 | HCCHW@2018-07-18 | RDBX | -0.00139 | 82.0% | -0.1136% | -3.6% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00137 | 82.8% | -0.1134% | -3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: 884% of the gross P&L (12% of the absolute contributions); top 10 names: 452%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.36% against -0.22%).
- Against the market: long side -1.38% a year (Sharpe -0.62), short side 1.16% (Sharpe 0.47; positive = its names lagged the market); long share 625%. Raw: long -0.55%, short 0.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 283% | -0.62% | -0.35 | 0.34 |
| mid | -117% | 0.26% | 0.16 | 0.34 |
| high | -66% | 0.14% | 0.08 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | -0.154% | 70.3% | 81 |
| MAXN@2020-08-27 | MAXN | -0.144% | 66.0% | 272 |
| TSE@2014-06-12 | TSE | -0.132% | 60.4% | 501 |
| RETA@2016-05-26 |  | -0.125% | 57.1% | 439 |
| IMGN@2004-01-02 | IMGN | -0.119% | 54.6% | 210 |
| SVFC@2021-03-09 | SYM | -0.113% | 51.9% | 146 |
| BHVN@2017-05-04 | BHVN | -0.108% | 49.4% | 439 |
| NAKD@2015-12-18 | CENN | 0.104% | -47.5% | 20 |
| HMST@2012-02-10 | HMST | -0.100% | 45.9% | 461 |
| CDLX@2018-02-09 | CDLX | -0.095% | 43.5% | 293 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00129 | 259.7% | -0.3359% | 77.3% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00074 | 268.1% | -0.1982% | 45.6% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00098 | 198.9% | -0.1955% | 45.0% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00195 | 75.9% | -0.1482% | 34.1% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00100 | 135.8% | -0.1358% | 31.3% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | -0.00262 | 50.6% | -0.1328% | 30.6% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00146 | -83.1% | 0.1211% | -27.9% | yes |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00143 | 82.8% | -0.1184% | 27.2% |  |
| 2022-10-17 | RICE@2020-12-14 | LFG | -0.00216 | 54.1% | -0.1170% | 26.9% |  |
| 2022-07-25 | HCCHW@2018-07-18 | RDBX | -0.00142 | 82.0% | -0.1166% | 26.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.62 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **386**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
