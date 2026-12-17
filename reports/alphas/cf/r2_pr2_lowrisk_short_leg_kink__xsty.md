# r2_pr2_lowrisk_short_leg_kink__xsty

Main score, neutral also to residual volatility and turnover (liquidity).

Family PX-R, catalogue idea PR2; neutralisation: industry+style:beta,vol,size,resvol,liquidity; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.47** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.51 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.67 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -43% / 11% / -3% |
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 1.97 |
| IC t-stat (Newey-West, 10 lags) | 2.73 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 2.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.54 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.08 |
| Sharpe, net, traded one session later | 1.05 |
| Sharpe, net of the cost model ($100M) | 0.72 |
| annual return, net of 5 bps | 1.96% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.33% / 1.31% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style:beta,vol,size,resvol,liquidity** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.32.

| metric | **industry+style:beta,vol,size,resvol,liquidity** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.47 | 0.51 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.39 | 0.43 |
| residual Sharpe after momentum and reversal | 1.51 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 1.67 | 0.57 |
| rank IC x 100 | 0.53 | 1.45 |
| IC t-stat | 2.73 | 3.24 |
| P&L t-stat, gross, unsmoothed | 0.54 | 0.67 |
| Sharpe, gross, best-net half-life | 1.47 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.08 | 0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.97 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style:beta,vol,size,resvol,liquidity): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.47 | **1.51** | -0.03 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.39 | 0.45 | 0.02 | 0.20 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.11 | -0.30 | -0.02 | -0.07 | -0.16 | -0.08 | -0.04 | -0.07 | 0.11 | 0.08 | 0.31 | 0.48 | 0.26 | -0.17 | 0.32 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | 0.39 | -2.16% | 2.62% | 20.8% |
| 2 | -0.40 | 0.52 | -0.73% | 1.44% | 11.4% |
| 5 | 0.06 | 0.80 | 0.11% | 1.06% | 8.4% |
| 10 | 0.41 | 1.02 | 0.71% | 0.83% | 6.6% |
| 20 | 0.72 | 1.23 | 1.26% | 0.64% | 5.1% |
| 40 | 0.96 | 1.39 | 1.72% | 0.51% | 4.1% |
| 60 | 1.08 | 1.47 | 1.96% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.52 | 0.44 | 0.47 | 0.42 | 0.49 | 0.52 | 0.50 | 0.50 | 0.49 | 0.44 | 0.41 | 0.46 | 0.45 | 0.41 | 0.45 | 0.53 | 0.49 | 0.48 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.28 | 1.09 | 0.71 | -0.53 | -1.90 | 1.09 | 0.71 |
| 2023 | 0.78 | 1.98 | 1.55 | 1.83 | -0.08 | 1.98 | 1.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.47

- Top 1% of name-days: -43% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.67 (return a year 2.96% against 2.67%).
- Against the market: long side 1.33% a year (Sharpe 1.10), short side 1.31% (Sharpe 1.15; positive = its names lagged the market); long share 50%. Raw: long 2.16%, short 0.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 1.65% | 1.62 | 0.33 |
| mid | 43% | 1.15% | 1.25 | 0.33 |
| high | -5% | -0.12% | -0.14 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GDRX@2020-09-23 | GDRX | 0.138% | 5.2% | 211 |
| KRTX@2019-06-28 | KRTX | 0.116% | 4.3% | 434 |
| RETA@2016-05-26 |  | -0.107% | -4.0% | 439 |
| OM@2020-09-15 | OM | 0.096% | 3.6% | 394 |
| SMCI@2007-03-29 | SMCI | -0.093% | -3.5% | 376 |
| IMGN@2004-01-02 | IMGN | -0.091% | -3.4% | 210 |
| ARQT@2020-01-31 | ARQT | 0.087% | 3.3% | 205 |
| ALGT@2006-12-08 | ALGT | -0.082% | -3.1% | 501 |
| HMST@2012-02-10 | HMST | -0.077% | -2.9% | 461 |
| TMDX@2019-05-02 | TMDX | -0.075% | -2.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00232 | 71.8% | 0.1666% | 3.1% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00061 | 259.7% | -0.1577% | -3.0% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00155 | 99.7% | -0.1550% | -2.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00067 | 198.9% | -0.1327% | -2.5% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00120 | 97.0% | -0.1163% | -2.2% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | 0.00132 | 81.8% | 0.1084% | 2.0% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00066 | 135.8% | -0.0900% | -1.7% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00102 | 87.8% | -0.0899% | -1.7% |  |
| 2022-03-01 | GDRX@2020-09-23 | GDRX | -0.00212 | -38.9% | 0.0825% | 1.6% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00067 | 118.4% | -0.0792% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: -112% of the gross P&L (10% of the absolute contributions); top 10 names: -45%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.98% against 0.71%).
- Against the market: long side 0.38% a year (Sharpe 0.33), short side 0.33% (Sharpe 0.25; positive = its names lagged the market); long share 53%. Raw: long 1.21%, short -0.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.39% | 0.42 | 0.34 |
| mid | 104% | 0.74% | 0.82 | 0.33 |
| high | -59% | -0.42% | -0.48 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.098% | -13.7% | 501 |
| MAXR@2017-10-10 |  | 0.091% | 12.7% | 355 |
| X@2004-01-02 | X | -0.086% | -12.0% | 501 |
| RCM@2017-03-15 | RCM | -0.082% | -11.5% | 501 |
| IMGN@2004-01-02 | IMGN | -0.079% | -11.1% | 210 |
| WCC@2004-01-02 | WCC | 0.073% | 10.2% | 501 |
| RPD@2015-07-17 | RPD | -0.071% | -10.0% | 501 |
| PATH@2021-04-21 | PATH | 0.070% | 9.8% | 392 |
| WING@2015-06-12 | WING | -0.069% | -9.7% | 501 |
| GTLS@2006-07-26 | GTLS | -0.069% | -9.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00065 | 268.1% | -0.1734% | -12.2% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00125 | 124.8% | 0.1560% | 11.0% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00131 | 93.9% | 0.1232% | 8.7% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00071 | 135.8% | -0.0966% | -6.8% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00092 | 99.7% | -0.0913% | -6.4% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | 0.00151 | 58.8% | 0.0886% | 6.2% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00121 | 69.7% | 0.0847% | 6.0% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00112 | 71.8% | 0.0806% | 5.7% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | 0.00126 | -60.9% | -0.0768% | -5.4% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | 0.00093 | 81.8% | 0.0759% | 5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.84 | 0.46 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **260**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
