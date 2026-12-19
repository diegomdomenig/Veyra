# r2_fc63_asset_growth_by_funding__dg

-dA among externally funded firms (ext > 0.05); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names (FC63 d).

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.04** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.11 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.13 / -0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -994% / 22% / -197% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.45 |
| IC t-stat (Newey-West, 10 lags) | -1.37 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0023 / -1.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / -0.55% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.04 | 0.11 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.12 | 0.03 |
| residual Sharpe after momentum and reversal | 0.11 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | -0.13 | 0.10 |
| rank IC x 100 | -0.09 | -0.05 |
| IC t-stat | -1.37 | -0.67 |
| P&L t-stat, gross, unsmoothed | -0.38 | 0.08 |
| Sharpe, gross, best-net half-life | -0.04 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.04 | **0.11** | -0.23 | -0.01 | 0.13 |
| unsmoothed (h0) | -0.12 | 0.07 | -0.28 | -0.05 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.02 | -0.15 | -0.00 | 0.01 | -0.13 | -0.38 | 0.01 | -0.40 | 0.06 | 0.21 | 0.19 | 0.09 | 0.21 | -0.31 | 0.28 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | -0.12 | -1.31% | 0.66% | 5.2% |
| 2 | -0.35 | -0.11 | -1.18% | 0.54% | 4.3% |
| 5 | -0.33 | -0.11 | -1.11% | 0.50% | 4.0% |
| 10 | -0.32 | -0.10 | -1.05% | 0.47% | 3.7% |
| 20 | -0.31 | -0.09 | -0.96% | 0.42% | 3.4% |
| 40 | -0.28 | -0.07 | -0.83% | 0.38% | 3.0% |
| 60 | -0.25 | -0.04 | -0.73% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.11 | -0.11 | -0.11 | -0.11 | -0.09 | -0.09 | -0.09 | -0.10 | -0.09 | -0.09 | -0.09 | -0.08 | -0.09 | -0.09 | -0.08 | -0.09 | -0.10 | -0.10 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 1.19 | 0.90 | 0.67 | 0.27 | 1.19 | 0.90 |
| 2013 | -0.15 | 0.72 | 0.45 | -1.28 | -1.62 | 0.72 | 0.45 |
| 2014 | 0.10 | -0.82 | -1.04 | -0.58 | -0.84 | -0.82 | -1.04 |
| 2015 | -0.41 | 0.10 | -0.13 | -0.02 | -0.28 | 0.10 | -0.13 |
| 2016 | 0.29 | 2.02 | 1.80 | 2.34 | 2.06 | 2.02 | 1.80 |
| 2017 | -0.26 | -0.34 | -0.56 | -0.18 | -0.44 | -0.34 | -0.56 |
| 2018 | 0.19 | 0.00 | -0.24 | 0.04 | -0.25 | 0.00 | -0.24 |
| 2019 | -0.18 | -1.20 | -1.44 | -0.73 | -1.00 | -1.20 | -1.44 |
| 2020 | -0.46 | -1.15 | -1.33 | -0.67 | -0.89 | -1.15 | -1.33 |
| 2021 | 0.03 | -0.02 | -0.19 | -0.43 | -0.63 | -0.02 | -0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.04

- Top 1% of name-days: -994% of the gross P&L (22% of the absolute contributions); top 10 names: -197%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.34% against -0.11%).
- Against the market: long side 0.43% a year (Sharpe 0.16), short side -0.55% (Sharpe -0.17; positive = its names lagged the market); long share -382%. Raw: long 8.31%, short -8.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -470% | 0.53% | 0.31 | 0.30 |
| mid | 979% | -1.10% | -0.63 | 0.38 |
| high | -409% | 0.46% | 0.29 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.164% | 146.5% | 2014 |
| NKTR@2004-01-02 | NKTR | 0.135% | -120.9% | 2476 |
| MVIS@2004-01-02 | MVIS | 0.132% | -118.1% | 232 |
| NVAX@2004-01-02 | NVAX | 0.132% | -118.1% | 905 |
| MGNX@2013-10-10 | MGNX | 0.120% | -107.2% | 1742 |
| MARA@2014-07-28 | MARA | -0.118% | 105.8% | 251 |
| ENPH@2012-03-30 | ENPH | -0.108% | 96.5% | 758 |
| PTC@2004-01-02 | PAR | -0.107% | 96.0% | 442 |
| INSM@2004-01-02 | INSM | 0.101% | -90.7% | 1970 |
| DERM@2014-10-03 |  | 0.097% | -86.8% | 755 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00516 | 281.1% | -1.4507% | 129.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00602 | 230.9% | 1.3909% | -124.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00587 | 119.6% | 0.7020% | -62.8% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.01117 | 61.9% | 0.6910% | -61.8% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.00772 | -75.5% | -0.5827% | 52.2% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00723 | 80.4% | 0.5810% | -52.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00639 | -81.2% | -0.5187% | 46.4% | yes |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00559 | 87.0% | 0.4861% | -43.5% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00552 | 87.3% | -0.4817% | 43.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00497 | 95.2% | 0.4735% | -42.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: -177% of the gross P&L (12% of the absolute contributions); top 10 names: 80%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.54% against -0.40%).
- Against the market: long side 0.22% a year (Sharpe 0.07), short side -0.61% (Sharpe -0.16; positive = its names lagged the market); long share -54%. Raw: long 8.08%, short -8.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -152% | 0.62% | 0.30 | 0.30 |
| mid | 310% | -1.26% | -0.58 | 0.38 |
| high | -58% | 0.23% | 0.13 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.228% | 56.4% | 1067 |
| INSM@2004-01-02 | INSM | 0.180% | -44.4% | 1586 |
| TROX@2012-06-18 | TROX | -0.144% | 35.7% | 320 |
| ACAD@2004-05-27 | ACAD | -0.141% | 34.8% | 1597 |
| AM@2014-11-05 | AM | 0.129% | -32.0% | 369 |
| MVIS@2004-01-02 | MVIS | 0.128% | -31.7% | 232 |
| MPET@2004-01-02 | TELL | -0.125% | 30.8% | 419 |
| ERI@2014-09-22 | CZR | -0.123% | 30.4% | 812 |
| DERM@2014-10-03 |  | 0.115% | -28.4% | 551 |
| PLUG@2004-01-02 | PLUG | -0.115% | 28.3% | 341 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00563 | 281.1% | -1.5822% | 39.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00577 | 230.9% | 1.3315% | -33.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00729 | 119.6% | 0.8719% | -21.6% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00850 | 89.7% | 0.7628% | -18.9% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.01122 | 61.9% | 0.6940% | -17.2% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00975 | 68.7% | 0.6698% | -16.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00701 | 84.4% | 0.5913% | -14.6% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.00766 | -75.5% | -0.5784% | 14.3% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | 0.01005 | 57.2% | 0.5750% | -14.2% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00705 | 80.4% | 0.5663% | -14.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.24 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **87,537**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
