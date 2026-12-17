# r2_pa1_etf_resid_s__oos

OU s-score (60 sessions) of the out-of-sample hedged residual: each day's residual under coefficients fitted the day before.

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.12** |
| Sharpe, gross, unsmoothed | -0.61 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.11 / -1.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.07 / -0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 128% / 13% / 469% |
| rank IC (1 session ahead), mean | -0.0034 |
| IC information ratio, annualised | -1.02 |
| IC t-stat (Newey-West, 10 lags) | -1.47 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0034 / -1.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.64 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -1.26 |
| annual return, net of 5 bps | -1.18% |
| daily turnover | 5.6% |
| cost-model cost a year | 1.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.49% / 0.28% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.12 | -0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.61 | -0.35 |
| residual Sharpe after momentum and reversal | -0.11 | -0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | -0.05 |
| rank IC x 100 | -0.34 | -0.30 |
| IC t-stat | -1.47 | -1.16 |
| P&L t-stat, gross, unsmoothed | -0.86 | -0.50 |
| Sharpe, gross, best-net half-life | -0.12 | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 | -0.62 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.12 | **-0.11** | -0.11 | 0.15 | 0.22 |
| unsmoothed (h0) | -0.61 | -1.01 | 0.08 | 0.38 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.32 | 0.03 | 0.03 | -0.04 | 0.31 | -0.30 | -0.25 | 0.19 | -0.31 | -0.03 | -0.03 | -0.09 | -0.03 | 0.12 | 0.27 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.56 | -0.61 | -5.82% | 4.19% | 33.2% |
| 2 | -1.65 | -0.66 | -3.60% | 1.92% | 15.2% |
| 5 | -1.62 | -0.83 | -3.29% | 1.35% | 10.7% |
| 10 | -1.39 | -0.70 | -2.64% | 1.07% | 8.5% |
| 20 | -1.16 | -0.56 | -2.19% | 0.89% | 7.0% |
| 40 | -0.80 | -0.25 | -1.48% | 0.77% | 6.1% |
| 60 | -0.64 | -0.12 | -1.18% | 0.71% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.34 | -0.33 | -0.33 | -0.23 | -0.13 | -0.12 | -0.25 | -0.22 | -0.13 | -0.06 | -0.12 | -0.07 | -0.09 | -0.09 | -0.06 | -0.07 | -0.12 | -0.11 | -0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.71 | -0.32 | -0.79 | -1.49 | -3.19 | -0.32 | -0.79 |
| 2023 | 0.03 | 0.16 | -0.46 | 0.64 | -1.75 | 0.16 | -0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.12

- Top 1% of name-days: 128% of the gross P&L (13% of the absolute contributions); top 10 names: 469%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.12% against -0.22%).
- Against the market: long side -0.49% a year (Sharpe -0.44), short side 0.28% (Sharpe 0.27; positive = its names lagged the market); long share 231%. Raw: long 0.35%, short -0.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 477% | -1.04% | -1.02 | 0.34 |
| mid | -220% | 0.48% | 0.53 | 0.33 |
| high | -156% | 0.34% | 0.35 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VTYX@2021-10-21 | VTYX | 0.221% | -101.6% | 170 |
| CUTR@2004-03-31 | CUTR | -0.156% | 71.6% | 461 |
| STPK@2020-10-08 | STEM | -0.149% | 68.3% | 417 |
| CVNA@2017-04-28 | CVNA | -0.148% | 68.1% | 481 |
| SNTA@2007-02-06 | MDGL | -0.148% | 67.7% | 501 |
| GCP@2016-02-04 | AMV | -0.145% | 66.5% | 162 |
| HSAC@2019-06-21 | IMVT | -0.140% | 64.3% | 189 |
| ROCHW@2020-07-13 | PCT | -0.126% | 57.6% | 46 |
| OM@2020-09-15 | OM | -0.120% | 55.0% | 380 |
| NNOX@2020-08-21 | NNOX | -0.113% | 51.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00111 | 268.1% | -0.2974% | 68.6% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00222 | 97.0% | -0.2158% | 49.8% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00208 | -80.6% | 0.1674% | -38.6% | yes |
| 2023-08-21 | NSSC@2004-02-24 | NSSC | -0.00338 | -45.0% | 0.1521% | -35.1% |  |
| 2022-08-23 | INDO@2019-12-19 | INDO | -0.00286 | 49.4% | -0.1413% | 32.6% |  |
| 2022-05-27 | SWTX@2019-09-13 | SWTX | 0.00298 | -40.4% | -0.1203% | 27.8% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00059 | 198.9% | -0.1167% | 26.9% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00124 | 93.9% | -0.1161% | 26.8% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00161 | 71.8% | 0.1159% | -26.8% |  |
| 2023-03-08 | MAXN@2020-08-27 | MAXN | 0.00254 | 44.0% | 0.1117% | -25.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.61

- Top 1% of name-days: 10% of the gross P&L (10% of the absolute contributions); top 10 names: -43%.
- Returns clipped at ±30%: gross Sharpe -0.71 (return a year -1.59% against -1.39%).
- Against the market: long side -0.81% a year (Sharpe -0.65), short side -0.60% (Sharpe -0.49; positive = its names lagged the market); long share 57%. Raw: long 0.06%, short -1.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | -1.21% | -1.19 | 0.33 |
| mid | -40% | 0.55% | 0.52 | 0.33 |
| high | 53% | -0.73% | -0.65 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | -0.146% | 10.5% | 388 |
| SNTA@2007-02-06 | MDGL | 0.125% | -9.0% | 424 |
| UPST@2020-12-16 | UPST | 0.124% | -8.9% | 420 |
| FVRR@2019-06-13 | FVRR | 0.114% | -8.2% | 495 |
| RETA@2016-05-26 | RETA | 0.112% | -8.1% | 364 |
| SI@2019-11-07 | SI | -0.111% | 8.0% | 242 |
| VRX@2004-01-02 | BHC | 0.104% | -7.5% | 445 |
| RUN@2015-08-05 | RUN | 0.100% | -7.2% | 475 |
| TDOC@2015-07-01 | TDOC | 0.087% | -6.3% | 498 |
| ZYME@2017-04-28 | ZYME | 0.086% | -6.2% | 443 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00103 | 268.1% | 0.2748% | -10.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00127 | 198.9% | 0.2518% | -9.1% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00141 | 81.8% | -0.1154% | 4.2% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00099 | 109.2% | 0.1083% | -3.9% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00150 | 68.5% | 0.1027% | -3.7% |  |
| 2023-05-01 | NNOX@2020-08-21 | NNOX | -0.00136 | 68.4% | -0.0928% | 3.4% |  |
| 2022-11-10 | FHC@2007-07-09 | VERU | -0.00152 | -53.6% | 0.0813% | -2.9% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | 0.00134 | 58.8% | 0.0786% | -2.9% |  |
| 2023-03-09 | SIVB@2004-01-02 | SIVB | 0.00116 | -60.4% | -0.0700% | 2.5% |  |
| 2023-05-05 | PACW@2008-05-14 | PACW | -0.00084 | 81.7% | -0.0690% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | -0.31 | -0.57 |

## Trials

Trials in this window, every evaluation counted: **204**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
