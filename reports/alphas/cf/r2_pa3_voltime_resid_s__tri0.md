# r2_pa3_voltime_resid_s__tri0

Control for __tri: the same kernel on plain returns.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.26** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.40 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.09 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 203% / 14% / -23% |
| rank IC (1 session ahead), mean | -0.0038 |
| IC information ratio, annualised | -1.28 |
| IC t-stat (Newey-West, 10 lags) | -1.95 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0038 / -1.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 6.6% |
| cost-model cost a year | 2.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.38% / 1.02% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.04 | -0.06 |
| residual Sharpe after momentum and reversal | 0.40 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | 0.04 |
| rank IC x 100 | -0.38 | -0.42 |
| IC t-stat | -1.95 | -2.22 |
| P&L t-stat, gross, unsmoothed | -0.06 | -0.09 |
| Sharpe, gross, best-net half-life | 0.26 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.26 | **0.40** | -0.22 | 0.15 | 0.31 |
| unsmoothed (h0) | -0.04 | -0.15 | 0.01 | 0.32 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.31 | -0.03 | -0.01 | 0.03 | 0.32 | -0.46 | -0.24 | 0.02 | -0.35 | 0.02 | -0.02 | -0.11 | -0.09 | 0.03 | 0.35 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.04 | -0.04 | -4.31% | 3.98% | 31.6% |
| 2 | -1.12 | -0.06 | -2.26% | 1.90% | 15.0% |
| 5 | -0.91 | -0.10 | -1.83% | 1.39% | 11.0% |
| 10 | -0.72 | -0.02 | -1.45% | 1.16% | 9.2% |
| 20 | -0.48 | 0.11 | -1.02% | 1.00% | 7.9% |
| 40 | -0.30 | 0.19 | -0.70% | 0.88% | 7.0% |
| 60 | -0.18 | 0.26 | -0.44% | 0.83% | 6.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.38 | -0.27 | -0.28 | -0.25 | -0.19 | -0.14 | -0.16 | -0.10 | -0.10 | -0.03 | -0.09 | -0.17 | -0.21 | -0.17 | -0.24 | -0.29 | -0.26 | -0.27 | -0.22 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.71 | 0.28 | -0.12 | -0.93 | -2.70 | 0.28 | -0.12 |
| 2023 | -0.05 | 0.23 | -0.25 | 1.18 | -1.20 | 0.23 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.26

- Top 1% of name-days: 203% of the gross P&L (14% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.22% against 0.63%).
- Against the market: long side -0.38% a year (Sharpe -0.22), short side 1.02% (Sharpe 0.77; positive = its names lagged the market); long share -59%. Raw: long 0.46%, short 0.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -39% | -0.24% | -0.19 | 0.34 |
| mid | 93% | 0.59% | 0.47 | 0.34 |
| high | 46% | 0.29% | 0.26 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RXDX@2021-03-12 |  | 0.340% | 53.6% | 187 |
| MOTV@2004-06-25 | FRGE | -0.286% | -45.2% | 64 |
| NINE@2018-01-19 | NINE | -0.209% | -33.0% | 81 |
| PSAC@2020-09-02 | FFIE | -0.185% | -29.3% | 18 |
| RNA@2020-06-12 | RNA | -0.175% | -27.7% | 210 |
| CRTX@2019-05-09 | CRTX | 0.155% | 24.4% | 39 |
| NAKD@2015-12-18 | CENN | -0.138% | -21.7% | 20 |
| PRVB@2018-07-24 |  | 0.117% | 18.5% | 81 |
| GCP@2016-02-04 | AMV | 0.117% | 18.5% | 176 |
| SMCI@2007-03-29 | SMCI | 0.117% | 18.4% | 376 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00401 | 165.7% | 0.6646% | 52.8% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | 0.00319 | 95.5% | 0.3047% | 24.2% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00101 | 259.7% | 0.2630% | 20.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00165 | 135.8% | 0.2239% | 17.8% |  |
| 2022-07-25 | HCCHW@2018-07-18 | RDBX | 0.00247 | 82.0% | 0.2026% | 16.1% |  |
| 2023-11-09 | CDLX@2018-02-09 | CDLX | 0.00277 | -54.4% | -0.1508% | -12.0% |  |
| 2023-09-27 | PSAC@2020-09-02 | FFIE | 0.00323 | -44.3% | -0.1433% | -11.4% |  |
| 2022-01-26 | CRTX@2019-05-09 | CRTX | -0.00409 | -31.5% | 0.1287% | 10.2% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | -0.00355 | -35.0% | 0.1243% | 9.9% |  |
| 2022-08-04 | MOTV@2004-06-25 | FRGE | 0.00358 | 33.0% | 0.1181% | 9.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: -1824% of the gross P&L (10% of the absolute contributions); top 10 names: -343%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.31% against -0.09%).
- Against the market: long side -0.24% a year (Sharpe -0.20), short side 0.14% (Sharpe 0.14; positive = its names lagged the market); long share 245%. Raw: long 0.62%, short -0.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 884% | -0.77% | -0.75 | 0.34 |
| mid | -914% | 0.80% | 0.80 | 0.33 |
| high | 130% | -0.11% | -0.11 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | -0.148% | 169.5% | 481 |
| RUN@2015-08-05 | RUN | 0.132% | -151.1% | 501 |
| MARA@2014-07-28 | MARA | -0.110% | 125.3% | 481 |
| RYTM@2017-10-05 | RYTM | -0.107% | 122.6% | 416 |
| RXDX@2021-03-12 | RXDX | 0.106% | -120.8% | 147 |
| RSVA@2021-01-05 | ENVX | 0.093% | -106.8% | 500 |
| NOVA@2019-07-25 | NOVA | 0.088% | -100.1% | 501 |
| FHC@2007-07-09 | VERU | 0.086% | -97.8% | 182 |
| ZYME@2017-04-28 | ZYME | 0.086% | -97.7% | 501 |
| SPT@2019-12-13 | SPT | 0.075% | -86.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00070 | 268.1% | 0.1867% | -107.3% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00112 | 165.7% | 0.1850% | -106.3% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00080 | 198.9% | 0.1582% | -90.9% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00096 | 109.2% | 0.1047% | -60.2% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00128 | 81.8% | -0.1044% | 60.0% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00112 | 87.5% | -0.0981% | 56.4% |  |
| 2022-07-25 | HCCHW@2018-07-18 | RDBX | 0.00119 | 82.0% | 0.0978% | -56.2% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00114 | 75.9% | -0.0864% | 49.6% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | 0.00084 | 95.5% | 0.0806% | -46.3% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00065 | 118.4% | -0.0766% | 44.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.51 | -0.42 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **372**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
