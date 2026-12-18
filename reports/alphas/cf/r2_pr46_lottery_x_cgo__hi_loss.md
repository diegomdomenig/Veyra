# r2_pr46_lottery_x_cgo__hi_loss

Lot x min(xr(gain against the 252-session high), 0): far from the high.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.23** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.21 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.34 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -42% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0066 |
| IC information ratio, annualised | 2.15 |
| IC t-stat (Newey-West, 10 lags) | 2.88 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0066 / 2.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.93 |
| Sharpe, net, traded one session later | 0.94 |
| Sharpe, net of the cost model ($100M) | 0.57 |
| annual return, net of 5 bps | 2.13% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.46% / 1.37% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.52.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.23 | 0.53 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.09 | 0.39 |
| residual Sharpe after momentum and reversal | 1.21 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 1.34 | 0.59 |
| rank IC x 100 | 0.66 | 1.16 |
| IC t-stat | 2.88 | 3.27 |
| P&L t-stat, gross, unsmoothed | 0.11 | 0.63 |
| Sharpe, gross, best-net half-life | 1.23 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.93 | 0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.55 | 0.95 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.23 | **1.21** | 0.02 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.09 | 0.01 | 0.07 | 0.12 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.22 | -0.44 | -0.03 | -0.18 | -0.29 | 0.06 | -0.05 | 0.12 | 0.21 | 0.22 | 0.29 | 0.61 | 0.29 | -0.10 | 0.55 | 0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.22 | 0.09 | -2.51% | 2.45% | 19.4% |
| 2 | -0.13 | 0.60 | -0.28% | 1.32% | 10.5% |
| 5 | 0.33 | 0.88 | 0.73% | 0.95% | 7.5% |
| 10 | 0.54 | 0.98 | 1.19% | 0.74% | 5.8% |
| 20 | 0.68 | 1.05 | 1.51% | 0.58% | 4.6% |
| 40 | 0.84 | 1.16 | 1.90% | 0.47% | 3.7% |
| 60 | 0.93 | 1.23 | 2.13% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.66 | 0.71 | 0.80 | 0.79 | 0.82 | 0.80 | 0.76 | 0.77 | 0.77 | 0.78 | 0.75 | 0.80 | 0.82 | 0.81 | 0.79 | 0.84 | 0.90 | 0.78 | 0.70 | 0.72 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.66 | 1.12 | 0.85 | -0.22 | -1.35 | 1.12 | 0.85 |
| 2023 | 0.66 | 1.40 | 1.06 | 0.59 | -1.08 | 1.40 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.23

- Top 1% of name-days: -42% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 3.02% against 2.81%).
- Against the market: long side 1.46% a year (Sharpe 0.60), short side 1.37% (Sharpe 0.49; positive = its names lagged the market); long share 51%. Raw: long 2.36%, short 0.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.02% | 0.77 | 0.36 |
| mid | 26% | 0.73% | 0.60 | 0.32 |
| high | 38% | 1.07% | 0.89 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.170% | -6.0% | 501 |
| NVCR@2015-10-02 | NVCR | -0.149% | -5.3% | 501 |
| SI@2019-11-07 | SI | 0.144% | 5.1% | 314 |
| CDLX@2018-02-09 | CDLX | 0.124% | 4.4% | 293 |
| CUTR@2004-03-31 | CUTR | -0.120% | -4.3% | 461 |
| LESL@2020-10-29 | LESL | -0.116% | -4.1% | 321 |
| AVYA@2018-01-17 | AVYA | 0.114% | 4.0% | 104 |
| DISH@2004-01-02 | DISH | 0.112% | 4.0% | 461 |
| KOD@2018-10-04 | KOD | -0.111% | -3.9% | 40 |
| GMHI@2019-03-25 | LAZR | 0.108% | 3.8% | 400 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00096 | 268.1% | -0.2587% | -4.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00143 | 124.8% | -0.1782% | -3.2% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00141 | 118.4% | -0.1674% | -3.0% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00140 | 93.9% | 0.1314% | 2.3% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00152 | -80.4% | -0.1223% | -2.2% | yes |
| 2023-11-09 | WOW@2017-05-25 | WOW | -0.00193 | -56.9% | 0.1098% | 2.0% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00136 | -80.6% | -0.1095% | -2.0% | yes |
| 2023-07-26 | VICR@2004-01-02 | VICR | 0.00172 | 57.7% | 0.0991% | 1.8% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | -0.00135 | -70.5% | 0.0951% | 1.7% |  |
| 2023-08-28 | NVCR@2015-10-02 | NVCR | 0.00250 | -37.5% | -0.0938% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: -445% of the gross P&L (12% of the absolute contributions); top 10 names: -239%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.60% against 0.18%).
- Against the market: long side 1.56% a year (Sharpe 0.52), short side -1.37% (Sharpe -0.46; positive = its names lagged the market); long share 838%. Raw: long 2.48%, short -2.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -119% | -0.22% | -0.19 | 0.37 |
| mid | 172% | 0.32% | 0.30 | 0.32 |
| high | 47% | 0.09% | 0.08 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.211% | -114.4% | 501 |
| NVAX@2004-01-02 | NVAX | -0.195% | -105.9% | 500 |
| EBS@2006-11-15 | EBS | 0.152% | 82.4% | 419 |
| SPAR@2004-01-02 | SHYF | -0.152% | -82.3% | 501 |
| VIR@2019-10-11 | VIR | -0.131% | -71.2% | 501 |
| SIVB@2004-01-02 |  | -0.114% | -62.0% | 299 |
| VTYX@2021-10-21 | VTYX | -0.108% | -58.7% | 52 |
| ROKU@2017-09-28 | ROKU | 0.107% | 58.1% | 501 |
| AFRM@2021-01-13 | AFRM | 0.107% | 58.0% | 321 |
| CELH@2017-05-24 | CELH | 0.106% | 57.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00106 | 268.1% | -0.2849% | -77.7% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00076 | 259.7% | -0.1973% | -53.8% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00172 | 109.2% | 0.1878% | 51.2% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00086 | 198.9% | -0.1707% | -46.5% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00204 | -80.6% | -0.1641% | -44.7% | yes |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00165 | 93.9% | 0.1546% | 42.2% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00137 | 92.9% | -0.1277% | -34.8% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00092 | 124.8% | -0.1143% | -31.2% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00127 | 87.8% | -0.1114% | -30.4% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00162 | 67.7% | 0.1097% | 29.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.83 | 0.72 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **1,982**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
