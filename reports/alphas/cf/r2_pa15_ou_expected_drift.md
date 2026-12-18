# r2_pa15_ou_expected_drift

Expected 5-session OU move of the cumulative PCA residual e^pca (60-session AR(1) fit, b shrunk halfway to its cluster median) over sigma_e sqrt 5: (m - X) (1 - b~^5) / (sigma_e sqrt 5); bars to t-1.

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.31 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.64 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -150% / 12% / -90% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -0.63 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.03% / 0.50% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.35 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.16 | 0.33 |
| residual Sharpe after momentum and reversal | 0.31 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.61 |
| rank IC x 100 | -0.10 | -0.06 |
| IC t-stat | -0.63 | -0.38 |
| P&L t-stat, gross, unsmoothed | 0.23 | 0.49 |
| Sharpe, gross, best-net half-life | 0.35 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.35 | **0.31** | -0.01 | 0.11 | 0.11 |
| unsmoothed (h0) | 0.16 | -0.02 | 0.09 | 0.24 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.27 | 0.12 | 0.08 | -0.07 | 0.20 | -0.03 | -0.22 | 0.23 | -0.30 | -0.09 | -0.11 | -0.09 | -0.13 | 0.09 | 0.19 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.85 | 0.16 | -4.59% | 4.60% | 36.5% |
| 2 | -1.47 | 0.03 | -2.24% | 2.03% | 16.1% |
| 5 | -1.05 | 0.07 | -1.54% | 1.40% | 11.1% |
| 10 | -0.96 | -0.01 | -1.36% | 1.09% | 8.7% |
| 20 | -0.85 | -0.03 | -1.17% | 0.87% | 6.9% |
| 40 | -0.49 | 0.22 | -0.66% | 0.72% | 5.7% |
| 60 | -0.31 | 0.35 | -0.42% | 0.65% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.06 | -0.06 | -0.04 | 0.04 | 0.04 | -0.03 | 0.00 | -0.04 | 0.07 | -0.01 | 0.02 | 0.09 | 0.04 | 0.08 | 0.02 | -0.03 | 0.03 | 0.02 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.36 | -0.45 | -1.07 | -0.89 | -3.66 | -0.45 | -1.07 |
| 2023 | 0.15 | 1.31 | 0.61 | 1.49 | -1.89 | 1.31 | 0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.35

- Top 1% of name-days: -150% of the gross P&L (12% of the absolute contributions); top 10 names: -90%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 0.84% against 0.48%).
- Against the market: long side -0.03% a year (Sharpe -0.03), short side 0.50% (Sharpe 0.60; positive = its names lagged the market); long share -7%. Raw: long 0.89%, short -0.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 0.39% | 0.46 | 0.33 |
| mid | -56% | -0.26% | -0.34 | 0.34 |
| high | 74% | 0.35% | 0.38 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | -0.190% | -39.9% | 439 |
| XMTR@2021-06-30 | XMTR | -0.156% | -32.8% | 310 |
| FRC@2010-12-09 |  | 0.130% | 27.3% | 333 |
| VRM@2020-06-09 | VRM | 0.127% | 26.7% | 63 |
| XM@2021-01-28 |  | 0.110% | 23.1% | 304 |
| APP@2021-04-15 | APP | -0.101% | -21.2% | 387 |
| HAQ.U@2005-07-29 | ALT | -0.092% | -19.4% | 193 |
| GDRX@2020-09-23 | GDRX | -0.087% | -18.4% | 210 |
| SHC@2020-11-20 | SHC | -0.085% | -17.8% | 261 |
| TPTX@2019-04-17 |  | -0.084% | -17.6% | 168 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00118 | 198.9% | -0.2347% | -24.8% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00207 | 99.7% | -0.2060% | -21.8% |  |
| 2022-04-26 | PTGX@2016-08-11 | PTGX | 0.00347 | -49.9% | -0.1735% | -18.4% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00136 | 118.4% | -0.1609% | -17.0% |  |
| 2023-06-27 | XPOF@2021-07-23 | XPOF | -0.00344 | -37.4% | 0.1286% | 13.6% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00112 | 109.2% | 0.1220% | 12.9% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00109 | 92.9% | -0.1010% | -10.7% |  |
| 2022-03-01 | VRM@2020-06-09 | VRM | -0.00210 | -46.5% | 0.0978% | 10.3% |  |
| 2023-07-28 | RETA@2016-05-26 | RETA | -0.00174 | 54.0% | -0.0940% | -9.9% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | -0.00150 | -56.9% | 0.0852% | 9.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: 47% of the gross P&L (10% of the absolute contributions); top 10 names: 72%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.14% against 0.26%).
- Against the market: long side 0.45% a year (Sharpe 0.51), short side -0.19% (Sharpe -0.21; positive = its names lagged the market); long share 175%. Raw: long 1.38%, short -1.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 0.24% | 0.27 | 0.33 |
| mid | 197% | 0.51% | 0.57 | 0.33 |
| high | -191% | -0.49% | -0.59 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EBIX@2004-01-02 | EBIX | 0.127% | 49.6% | 467 |
| RNG@2013-09-27 | RNG | 0.100% | 39.1% | 488 |
| MARA@2014-07-28 | MARA | -0.098% | -38.2% | 358 |
| AI@2020-12-09 | AI | -0.098% | -38.1% | 456 |
| MSTR@2004-01-02 | MSTR | -0.088% | -34.3% | 478 |
| RETA@2016-05-26 | RETA | 0.086% | 33.6% | 368 |
| UPST@2020-12-16 | UPST | 0.086% | 33.5% | 459 |
| EYE@2017-10-26 | EYE | -0.079% | -30.8% | 470 |
| NGM@2019-04-04 | NGM | 0.075% | 29.1% | 287 |
| NET@2019-09-13 | NET | 0.073% | 28.5% | 493 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00103 | 198.9% | 0.2050% | 40.2% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00079 | 109.2% | 0.0860% | 16.9% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00102 | -74.6% | 0.0761% | 14.9% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00059 | 124.8% | -0.0737% | -14.5% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00082 | 81.8% | -0.0675% | -13.2% |  |
| 2022-08-03 | PING@2019-09-19 | PING | 0.00106 | 60.7% | 0.0643% | 12.6% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00093 | -67.2% | 0.0625% | 12.3% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | 0.00095 | -63.8% | -0.0609% | -12.0% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | 0.00101 | -59.6% | -0.0601% | -11.8% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | -0.00097 | 58.8% | -0.0573% | -11.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | -0.15 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **2,038**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
