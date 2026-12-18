# r2_nw19_news_day_momentum__flip_vsrest

__vsrest reversed: z(CAR - NMOM) - z(NMOM), every other day against news days.

Family NW, catalogue idea NW19; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.01** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.14 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.84 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -26% / 15% / 3% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.53 |
| IC t-stat (Newey-West, 10 lags) | 2.03 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 2.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.78 |
| Sharpe, net, traded one session later | 0.76 |
| Sharpe, net of the cost model ($100M) | 0.49 |
| annual return, net of 5 bps | 2.26% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.44% / 3.32% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 66% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.87 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.74 | 0.79 |
| residual Sharpe after momentum and reversal | 1.14 | 1.12 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.75 |
| rank IC x 100 | 0.46 | 0.69 |
| IC t-stat | 2.03 | 2.35 |
| P&L t-stat, gross, unsmoothed | 1.03 | 1.22 |
| Sharpe, gross, best-net half-life | 1.01 | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.78 | 0.71 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.01 | **1.14** | 0.38 | 0.03 | 0.45 |
| unsmoothed (h0) | 0.74 | 0.79 | 0.38 | 0.02 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.25 | -0.17 | -0.06 | -0.09 | -0.35 | 0.65 | 0.03 | 0.09 | 0.34 | 0.05 | 0.16 | 0.30 | 0.22 | 0.06 | 0.58 | 0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.74 | 0.52% | 1.29% | 10.3% |
| 2 | 0.47 | 0.81 | 1.32% | 0.71% | 5.6% |
| 5 | 0.56 | 0.84 | 1.58% | 0.57% | 4.5% |
| 10 | 0.66 | 0.92 | 1.88% | 0.49% | 3.9% |
| 20 | 0.71 | 0.95 | 2.05% | 0.44% | 3.5% |
| 40 | 0.77 | 1.00 | 2.23% | 0.41% | 3.3% |
| 60 | 0.78 | 1.01 | 2.26% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.47 | 0.48 | 0.47 | 0.52 | 0.53 | 0.56 | 0.55 | 0.55 | 0.56 | 0.54 | 0.55 | 0.58 | 0.57 | 0.55 | 0.51 | 0.52 | 0.56 | 0.52 | 0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.47 | 1.15 | 0.94 | 1.14 | 0.62 | 1.15 | 0.94 |
| 2023 | 0.44 | 0.83 | 0.58 | 0.29 | -0.31 | 0.83 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.01

- Top 1% of name-days: -26% of the gross P&L (15% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 2.36% against 2.92%).
- Against the market: long side -0.44% a year (Sharpe -0.13), short side 3.32% (Sharpe 0.75; positive = its names lagged the market); long share -15%. Raw: long 0.44%, short 2.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 1.66% | 1.32 | 0.22 |
| mid | 29% | 0.84% | 0.56 | 0.34 |
| high | 14% | 0.42% | 0.27 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AFRM@2021-01-13 | AFRM | 0.329% | 11.3% | 500 |
| RETA@2016-05-26 |  | 0.314% | 10.8% | 439 |
| MARA@2014-07-28 | MARA | -0.287% | -9.8% | 481 |
| UPST@2020-12-16 | UPST | -0.255% | -8.8% | 501 |
| SI@2019-11-07 | SI | -0.208% | -7.1% | 314 |
| GDRX@2020-09-23 | GDRX | 0.196% | 6.7% | 232 |
| JWS@2020-07-06 | CANO | 0.180% | 6.2% | 103 |
| CRTX@2019-05-09 | CRTX | -0.173% | -5.9% | 39 |
| IPOE@2020-11-30 | SOFI | 0.170% | 5.8% | 439 |
| DMYI@2021-01-04 | IONQ | -0.169% | -5.8% | 418 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00173 | 198.9% | 0.3448% | 5.9% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00312 | 79.2% | 0.2470% | 4.3% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00239 | 99.7% | 0.2384% | 4.1% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00190 | 97.0% | 0.1847% | 3.2% |  |
| 2022-11-10 | FHC@2007-07-09 | VERU | -0.00330 | -53.6% | 0.1767% | 3.0% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00213 | 82.8% | -0.1767% | -3.0% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00096 | 165.7% | 0.1595% | 2.7% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | 0.00278 | 50.6% | 0.1408% | 2.4% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00171 | -80.4% | -0.1376% | -2.4% | yes |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | -0.00205 | 66.3% | -0.1356% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: -37% of the gross P&L (15% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.79% against 2.07%).
- Against the market: long side -1.01% a year (Sharpe -0.29), short side 3.06% (Sharpe 0.71; positive = its names lagged the market); long share -49%. Raw: long -0.13%, short 2.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | 1.82% | 1.38 | 0.19 |
| mid | -2% | -0.05% | -0.04 | 0.33 |
| high | 14% | 0.29% | 0.19 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.332% | -16.1% | 481 |
| SI@2019-11-07 | SI | -0.291% | -14.1% | 314 |
| NVAX@2004-01-02 | NVAX | -0.261% | -12.7% | 501 |
| AFRM@2021-01-13 | AFRM | 0.245% | 11.8% | 500 |
| PTIE@2004-01-02 | SAVA | -0.229% | -11.1% | 501 |
| GDRX@2020-09-23 | GDRX | 0.220% | 10.6% | 232 |
| JWS@2020-07-06 | CANO | 0.191% | 9.3% | 103 |
| CCXI@2012-02-08 | CCXI | -0.189% | -9.2% | 196 |
| PLUG@2004-01-02 | PLUG | 0.187% | 9.0% | 482 |
| CUTR@2004-03-31 | CUTR | 0.187% | 9.0% | 119 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00128 | 259.7% | 0.3316% | 8.1% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00274 | 99.7% | 0.2730% | 6.6% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00277 | 79.2% | 0.2197% | 5.3% |  |
| 2022-11-10 | TGTX@2013-05-30 | TGTX | 0.00325 | 63.4% | 0.2060% | 5.0% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00178 | 109.2% | -0.1940% | -4.7% |  |
| 2023-07-28 | RETA@2016-05-26 | RETA | 0.00327 | 54.0% | 0.1768% | 4.3% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00212 | 82.8% | -0.1758% | -4.3% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00208 | 75.9% | -0.1581% | -3.8% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | -0.00260 | 57.7% | -0.1496% | -3.6% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.00258 | -57.7% | -0.1491% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.29 | 0.12 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **5,188**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
