# r2_fq86_fscore__c7

Control (one check alone): equity issued (TTM) under 1% of assets.

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.41** |
| Sharpe, gross, unsmoothed | -0.42 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.29 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.31 / -0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 364% / 23% / 122% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.81 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 7% |
| event IC (scored names only), mean / t-stat | -0.0025 / -1.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.23 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.61 |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -1.84% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.01% / -1.25% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.41 | -0.32 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | -0.42 | -0.32 |
| residual Sharpe after momentum and reversal | -0.29 | -0.20 |
| Sharpe, gross, returns clipped at ±30% | -0.31 | -0.19 |
| rank IC x 100 | -0.13 | 0.14 |
| IC t-stat | -0.81 | 0.99 |
| P&L t-stat, gross, unsmoothed | -1.23 | -0.96 |
| Sharpe, gross, best-net half-life | -0.42 | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 | -0.48 |
| best-net half-life | 10 | 2 |
| style R² | 0.39 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.41 | **-0.29** | -0.27 | 0.01 | 0.17 |
| unsmoothed (h0) | -0.42 | -0.30 | -0.26 | 0.01 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.05 | -0.30 | 0.04 | -0.02 | -0.15 | -0.41 | 0.00 | -0.34 | 0.10 | 0.30 | 0.35 | 0.42 | 0.40 | -0.26 | 0.39 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | -0.42 | -1.95% | 0.45% | 3.5% |
| 2 | -0.63 | -0.42 | -1.88% | 0.38% | 3.0% |
| 5 | -0.61 | -0.41 | -1.84% | 0.36% | 2.9% |
| 10 | -0.61 | -0.42 | -1.84% | 0.35% | 2.7% |
| 20 | -0.63 | -0.43 | -1.87% | 0.33% | 2.6% |
| 40 | -0.64 | -0.44 | -1.88% | 0.32% | 2.5% |
| 60 | -0.64 | -0.45 | -1.88% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.12 | -0.13 | -0.13 | -0.13 | -0.12 | -0.13 | -0.12 | -0.12 | -0.13 | -0.14 | -0.14 | -0.13 | -0.14 | -0.13 | -0.14 | -0.14 | -0.13 | -0.14 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.91 | -0.49 | -0.79 | -0.33 | -0.67 | -0.57 | -0.86 |
| 2013 | -0.24 | -0.88 | -1.18 | -0.97 | -1.31 | -0.81 | -1.11 |
| 2014 | 0.50 | -1.31 | -1.52 | -1.02 | -1.26 | -1.39 | -1.59 |
| 2015 | -0.05 | -1.17 | -1.36 | -1.19 | -1.40 | -1.13 | -1.32 |
| 2016 | 0.14 | 1.23 | 1.02 | 1.34 | 1.12 | 1.18 | 0.98 |
| 2017 | -0.14 | -0.19 | -0.44 | -0.12 | -0.40 | -0.31 | -0.56 |
| 2018 | 0.14 | 0.08 | -0.14 | -0.02 | -0.28 | 0.17 | -0.05 |
| 2019 | 0.41 | -0.16 | -0.37 | -0.20 | -0.43 | -0.15 | -0.36 |
| 2020 | 0.19 | -1.42 | -1.57 | -1.65 | -1.83 | -1.36 | -1.51 |
| 2021 | -1.30 | 0.22 | 0.04 | 0.18 | -0.04 | 0.19 | 0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.41

- Top 1% of name-days: 364% of the gross P&L (23% of the absolute contributions); top 10 names: 122%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -0.87% against -1.23%).
- Against the market: long side 0.02% a year (Sharpe 0.01), short side -1.27% (Sharpe -0.30; positive = its names lagged the market); long share -2%. Raw: long 7.89%, short -9.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -26% | 0.32% | 0.21 | 0.30 |
| mid | 112% | -1.38% | -0.74 | 0.34 |
| high | 14% | -0.17% | -0.12 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| QDEL@2004-01-02 | QDEL | -0.180% | 14.6% | 2473 |
| NVAX@2004-01-02 | NVAX | -0.170% | 13.8% | 985 |
| CDN@2004-01-02 | CDNS | -0.164% | 13.3% | 2517 |
| REGN@2004-01-02 | REGN | -0.150% | 12.1% | 2517 |
| ACAD@2004-05-27 | ACAD | -0.150% | 12.1% | 2245 |
| ADSK@2004-01-02 | ADSK | -0.147% | 11.9% | 2517 |
| LSCC@2004-01-02 | LSCC | -0.140% | 11.4% | 1884 |
| ILMN@2004-01-02 | ILMN | -0.138% | 11.2% | 2517 |
| AXSM@2015-11-19 | AXSM | -0.135% | 11.0% | 695 |
| DXCM@2005-04-14 | DXCM | -0.132% | 10.7% | 2480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00372 | 295.4% | -1.0983% | 8.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00390 | 281.1% | -1.0957% | 8.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00277 | 230.9% | -0.6408% | 5.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00466 | 121.7% | -0.5669% | 4.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00522 | 87.3% | -0.4558% | 3.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00529 | -84.5% | 0.4471% | -3.6% | yes |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00575 | -75.9% | 0.4363% | -3.5% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00606 | 68.7% | -0.4161% | 3.4% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00569 | 72.5% | -0.4129% | 3.4% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00498 | 80.4% | -0.4004% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.42

- Top 1% of name-days: 375% of the gross P&L (24% of the absolute contributions); top 10 names: 124%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -0.88% against -1.26%).
- Against the market: long side 0.04% a year (Sharpe 0.02), short side -1.31% (Sharpe -0.30; positive = its names lagged the market); long share -3%. Raw: long 7.91%, short -9.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | 0.36% | 0.23 | 0.30 |
| mid | 115% | -1.45% | -0.77 | 0.34 |
| high | 13% | -0.16% | -0.11 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.194% | 15.5% | 985 |
| QDEL@2004-01-02 | QDEL | -0.181% | 14.4% | 2473 |
| CDN@2004-01-02 | CDNS | -0.166% | 13.2% | 2517 |
| ACAD@2004-05-27 | ACAD | -0.157% | 12.5% | 2245 |
| ADSK@2004-01-02 | ADSK | -0.150% | 12.0% | 2517 |
| REGN@2004-01-02 | REGN | -0.149% | 11.9% | 2517 |
| LSCC@2004-01-02 | LSCC | -0.145% | 11.5% | 1884 |
| AXSM@2015-11-19 | AXSM | -0.142% | 11.3% | 695 |
| ILMN@2004-01-02 | ILMN | -0.137% | 10.9% | 2517 |
| DXCM@2005-04-14 | DXCM | -0.130% | 10.4% | 2480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00395 | 281.1% | -1.1092% | 8.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00374 | 295.4% | -1.1035% | 8.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00296 | 230.9% | -0.6838% | 5.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00453 | 121.7% | -0.5505% | 4.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00525 | 87.3% | -0.4586% | 3.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00532 | -84.5% | 0.4496% | -3.6% | yes |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00559 | -75.9% | 0.4244% | -3.4% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00572 | 72.5% | -0.4150% | 3.3% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00585 | 68.7% | -0.4017% | 3.2% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00494 | 80.4% | -0.3972% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.21 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **83,337**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
