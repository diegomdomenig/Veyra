# r2_fc8_profit_trend__ols8

Gross-profit / assets[1] slope over 8 quarters without quarter-of-year intercepts (a plain time trend: weights the latest and oldest quarters most).

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.63 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.62 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -61% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0062 |
| IC information ratio, annualised | 1.59 |
| IC t-stat (Newey-West, 10 lags) | 2.25 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0062 / 2.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 1.29% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / 1.71% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 55% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.64 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.57 | 0.47 |
| residual Sharpe after momentum and reversal | 0.63 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.60 |
| rank IC x 100 | 0.62 | 0.71 |
| IC t-stat | 2.25 | 2.39 |
| P&L t-stat, gross, unsmoothed | 0.87 | 0.73 |
| Sharpe, gross, best-net half-life | 0.66 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.66 | **0.63** | 0.34 | 0.09 | 0.37 |
| unsmoothed (h0) | 0.57 | 0.55 | 0.40 | 0.07 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.19 | -0.09 | -0.04 | -0.11 | -0.12 | 0.57 | -0.08 | -0.02 | 0.22 | 0.04 | 0.09 | 0.36 | 0.12 | 0.25 | 0.52 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.32 | 0.57 | 0.94% | 0.46% | 3.6% |
| 2 | 0.31 | 0.54 | 0.91% | 0.40% | 3.1% |
| 5 | 0.30 | 0.51 | 0.86% | 0.38% | 3.0% |
| 10 | 0.23 | 0.44 | 0.67% | 0.36% | 2.9% |
| 20 | 0.25 | 0.45 | 0.71% | 0.35% | 2.8% |
| 40 | 0.35 | 0.56 | 1.00% | 0.34% | 2.7% |
| 60 | 0.46 | 0.66 | 1.29% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.62 | 0.59 | 0.59 | 0.57 | 0.60 | 0.61 | 0.65 | 0.62 | 0.63 | 0.63 | 0.62 | 0.62 | 0.65 | 0.65 | 0.61 | 0.58 | 0.56 | 0.56 | 0.55 | 0.57 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.69 | 0.51 | 0.32 | 0.66 | 0.44 | 0.51 | 0.32 |
| 2023 | 0.56 | 0.88 | 0.65 | 0.45 | 0.17 | 0.88 | 0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.66

- Top 1% of name-days: -61% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.75% against 1.88%).
- Against the market: long side 0.20% a year (Sharpe 0.09), short side 1.71% (Sharpe 0.61; positive = its names lagged the market); long share 10%. Raw: long 1.08%, short 0.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | 1.54% | 1.22 | 0.32 |
| mid | 63% | 1.18% | 0.91 | 0.33 |
| high | -44% | -0.83% | -0.64 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | 0.239% | 12.7% | 378 |
| CUTR@2004-03-31 | CUTR | 0.204% | 10.8% | 461 |
| MARA@2014-07-28 | MARA | -0.184% | -9.8% | 481 |
| ELF@2016-09-22 | ELF | 0.162% | 8.6% | 501 |
| SMCI@2007-03-29 | SMCI | 0.154% | 8.2% | 376 |
| WING@2015-06-12 | WING | -0.152% | -8.1% | 501 |
| SNAP@2017-03-02 | SNAP | -0.141% | -7.5% | 501 |
| BLI@2004-01-02 | BIG | 0.135% | 7.2% | 461 |
| APP@2021-04-15 | APP | -0.135% | -7.2% | 210 |
| APPY@2007-08-28 | RIOT | -0.132% | -7.0% | 211 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00258 | 68.4% | 0.1761% | 4.7% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00196 | -83.1% | 0.1632% | 4.4% | yes |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | -0.00219 | 68.5% | -0.1501% | -4.0% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00222 | -67.2% | 0.1493% | 4.0% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | -0.00194 | 65.6% | -0.1271% | -3.4% |  |
| 2022-08-09 | VTNR@2013-02-13 | VTNR | -0.00287 | -44.2% | 0.1269% | 3.4% |  |
| 2023-11-07 | TMDX@2019-05-02 | TMDX | 0.00246 | 51.2% | 0.1260% | 3.4% |  |
| 2022-08-09 | QTRX@2017-12-07 | QTRX | -0.00206 | -54.8% | 0.1130% | 3.0% |  |
| 2022-11-10 | FHC@2007-07-09 | VERU | -0.00207 | -53.6% | 0.1110% | 3.0% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | 0.00185 | 58.8% | 0.1090% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.57

- Top 1% of name-days: -41% of the gross P&L (11% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.47% against 1.64%).
- Against the market: long side -0.00% a year (Sharpe -0.00), short side 1.66% (Sharpe 0.58; positive = its names lagged the market); long share -0%. Raw: long 0.89%, short 0.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 1.25% | 1.01 | 0.32 |
| mid | 55% | 0.91% | 0.72 | 0.33 |
| high | -32% | -0.52% | -0.37 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.313% | -19.1% | 457 |
| W@2014-10-02 | W | 0.190% | 11.6% | 501 |
| CUTR@2004-03-31 | CUTR | 0.176% | 10.7% | 461 |
| ELF@2016-09-22 | ELF | 0.155% | 9.5% | 501 |
| EVA@2015-04-29 | EVA | 0.150% | 9.1% | 261 |
| SNAP@2017-03-02 | SNAP | -0.148% | -9.0% | 501 |
| ANF@2004-01-02 | ANF | 0.145% | 8.9% | 501 |
| SMCI@2007-03-29 | SMCI | 0.143% | 8.7% | 376 |
| FB@2012-05-18 | META | -0.130% | -7.9% | 501 |
| BLI@2004-01-02 | BIG | 0.122% | 7.4% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00219 | 68.4% | 0.1498% | 4.6% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00157 | -83.1% | 0.1305% | 4.0% | yes |
| 2022-08-09 | VTNR@2013-02-13 | VTNR | -0.00276 | -44.2% | 0.1221% | 3.7% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | -0.00176 | 68.5% | -0.1204% | -3.7% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00167 | -67.2% | 0.1122% | 3.4% |  |
| 2023-11-07 | TMDX@2019-05-02 | TMDX | 0.00214 | 51.2% | 0.1096% | 3.4% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00137 | 79.2% | -0.1084% | -3.3% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | -0.00160 | 65.6% | -0.1046% | -3.2% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | 0.00149 | 69.4% | 0.1038% | 3.2% |  |
| 2022-02-25 | FL@2004-01-02 | FL | -0.00325 | -29.8% | 0.0969% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.93 | 0.60 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **2,836**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
