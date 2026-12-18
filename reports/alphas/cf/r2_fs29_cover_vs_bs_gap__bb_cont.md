# r2_fs29_cover_vs_bs_gap__bb_cont

Among known buybackers (the quarter's cash buybacks >= 0.1% of market cap, from the same 10-Q): 1 where the count kept falling after the quarter end (X < -0.1%), 0 where it did not; other names out.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.77** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 1.76 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.74 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 9% / 42% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.17 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 60% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.41 |
| Sharpe, net, traded one session later | 1.40 |
| Sharpe, net of the cost model ($100M) | 1.08 |
| annual return, net of 5 bps | 2.63% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.82% / 0.53% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.77 | 1.85 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.08 | 0.05 |
| residual Sharpe after momentum and reversal | 1.76 | 1.93 |
| Sharpe, gross, returns clipped at ±30% | 1.74 | 1.84 |
| rank IC x 100 | 0.05 | 0.11 |
| IC t-stat | 0.17 | 0.32 |
| P&L t-stat, gross, unsmoothed | -0.12 | 0.07 |
| Sharpe, gross, best-net half-life | 1.77 | 1.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.41 | 1.52 |
| best-net half-life | 40 | 40 |
| style R² | 0.24 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.77 | **1.76** | 0.07 | 0.01 | 0.04 |
| unsmoothed (h0) | -0.08 | -0.10 | 0.03 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.08 | -0.17 | -0.01 | -0.13 | -0.04 | 0.20 | -0.03 | -0.13 | 0.12 | 0.16 | 0.30 | 0.35 | 0.24 | -0.07 | 0.24 | 0.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.97 | -0.08 | -2.54% | 2.09% | 16.6% |
| 2 | -1.04 | -0.21 | -2.45% | 1.72% | 13.7% |
| 5 | -0.78 | 0.02 | -1.70% | 1.49% | 11.8% |
| 10 | -0.76 | -0.14 | -1.40% | 0.89% | 7.1% |
| 20 | 0.63 | 1.02 | 1.17% | 0.48% | 3.8% |
| 40 | 1.41 | 1.77 | 2.63% | 0.44% | 3.5% |
| 60 | 1.02 | 1.37 | 1.86% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.16 | 0.20 | 0.32 | 0.10 | 0.14 | -0.05 | 0.14 | 0.24 | 0.44 | 0.43 | 0.56 | 0.40 | 0.25 | 0.22 | 0.21 | 0.26 | 0.05 | -0.07 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.34 | 2.10 | 1.75 | 0.25 | -0.67 | 2.10 | 1.75 |
| 2023 | -0.24 | 1.40 | 1.01 | -0.40 | -1.28 | 1.40 | 1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.77

- Top 1% of name-days: 12% of the gross P&L (9% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 1.74 (return a year 3.23% against 3.31%).
- Against the market: long side 2.82% a year (Sharpe 0.98), short side 0.53% (Sharpe 0.23; positive = its names lagged the market); long share 84%. Raw: long 3.75%, short -0.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 1.02% | 0.87 | 0.31 |
| mid | 44% | 1.46% | 1.36 | 0.31 |
| high | 25% | 0.83% | 0.74 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RCM@2017-03-15 | RCM | 0.219% | 6.6% | 312 |
| ACLS@2004-01-02 | ACLS | 0.200% | 6.0% | 501 |
| TREE@2008-08-21 | TREE | 0.193% | 5.8% | 122 |
| ENPH@2012-03-30 | ENPH | -0.188% | -5.7% | 277 |
| FN@2010-06-25 | FN | 0.183% | 5.5% | 499 |
| ROCK@2004-01-02 | ROCK | 0.160% | 4.8% | 415 |
| ROK@2004-01-02 | ROK | 0.160% | 4.8% | 243 |
| SMG@2004-01-02 | SMG | 0.158% | 4.8% | 369 |
| CTL@2004-01-02 | LUMN | 0.155% | 4.7% | 253 |
| JRVR@2014-12-12 | JRVR | 0.150% | 4.5% | 287 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00430 | 49.9% | 0.2144% | 3.3% |  |
| 2023-08-22 | FN@2010-06-25 | FN | 0.00534 | 31.6% | 0.1685% | 2.6% |  |
| 2023-10-04 | ATEN@2014-03-21 | ATEN | 0.00596 | -27.2% | -0.1623% | -2.5% |  |
| 2023-11-09 | JRVR@2014-12-12 | JRVR | -0.00474 | -32.8% | 0.1552% | 2.4% |  |
| 2023-08-01 | ZI@2020-06-04 | ZI | 0.00514 | -27.0% | -0.1387% | -2.1% |  |
| 2023-12-06 | YEXT@2017-04-13 | YEXT | 0.00647 | -21.1% | -0.1366% | -2.1% |  |
| 2023-08-24 | GES@2004-01-02 | GES | -0.00474 | 26.0% | -0.1232% | -1.9% |  |
| 2023-03-06 | BBIO@2019-06-27 | BBIO | -0.00231 | 52.0% | -0.1200% | -1.8% |  |
| 2022-01-27 | TER@2004-01-02 | TER | 0.00505 | -22.4% | -0.1133% | -1.7% |  |
| 2023-01-20 | ALLY@2014-04-10 | ALLY | 0.00562 | 20.0% | 0.1123% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: -140% of the gross P&L (14% of the absolute contributions); top 10 names: -227%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.13% against -0.20%).
- Against the market: long side 2.70% a year (Sharpe 0.82), short side -2.90% (Sharpe -0.95; positive = its names lagged the market); long share -1343%. Raw: long 3.63%, short -3.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -79% | 0.16% | 0.10 | 0.28 |
| mid | -726% | 1.42% | 0.87 | 0.29 |
| high | 905% | -1.77% | -0.96 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| JWN@2004-01-02 | JWN | -0.734% | 375.3% | 163 |
| VSCO@2021-08-03 | VSCO | 0.730% | -373.1% | 172 |
| ADBE@2004-01-02 | ADBE | 0.535% | -273.5% | 336 |
| KFY@2004-01-02 | KFY | 0.532% | -272.0% | 335 |
| GMS@2016-05-26 | GMS | 0.453% | -231.6% | 331 |
| ASO@2020-10-02 | ASO | -0.394% | 201.3% | 341 |
| AMAT@2004-01-02 | AMAT | -0.356% | 182.3% | 84 |
| JDSU@2004-01-02 | VIAV | -0.322% | 164.8% | 337 |
| PLCE@2004-01-02 | PLCE | 0.317% | -162.1% | 321 |
| CTRN@2005-05-18 | CTRN | -0.316% | 161.8% | 149 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-02-03 | JWN@2004-01-02 | JWN | -0.03692 | 24.8% | -0.9150% | 235.4% |  |
| 2022-10-13 | VSCO@2021-08-03 | VSCO | 0.05496 | 10.2% | 0.5598% | -144.0% |  |
| 2022-01-18 | AMAT@2004-01-02 | AMAT | 0.04644 | -8.8% | -0.4071% | 104.7% |  |
| 2022-02-22 | ARM@2004-01-02 | MTOR | -0.00902 | 43.8% | -0.3947% | 101.5% |  |
| 2023-10-16 | LULU@2007-07-30 | LULU | 0.03336 | 10.3% | 0.3440% | -88.5% |  |
| 2023-02-06 | JWN@2004-01-02 | JWN | -0.03888 | -8.3% | 0.3242% | -83.4% |  |
| 2023-07-26 | VSCO@2021-08-03 | VSCO | 0.04567 | 7.0% | 0.3193% | -82.1% |  |
| 2022-01-19 | AMAT@2004-01-02 | AMAT | 0.05090 | -6.1% | -0.3103% | 79.8% |  |
| 2022-10-21 | NTAP@2004-01-02 | NTAP | 0.05884 | 5.0% | 0.2938% | -75.6% |  |
| 2022-01-18 | PLXS@2004-01-02 | PLXS | 0.03396 | -8.3% | -0.2816% | 72.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.79 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **666**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
