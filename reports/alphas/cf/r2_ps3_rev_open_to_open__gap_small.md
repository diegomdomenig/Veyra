# r2_ps3_rev_open_to_open__gap_small

Minus z_on(t) where |z_on(t)| < 2, neutral elsewhere: small gaps without news (catalogue variant).

Family PS, catalogue idea PS3; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.23** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.48 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.36 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3% / 13% / -101% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 0.84 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.52 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -1.78 |
| annual return, net of 5 bps | -1.43% |
| daily turnover | 14.3% |
| cost-model cost a year | 5.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.15% / 0.78% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.36 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.04 | 0.36 |
| residual Sharpe after momentum and reversal | 0.48 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.35 |
| rank IC x 100 | 0.23 | 0.26 |
| IC t-stat | 0.84 | 0.42 |
| P&L t-stat, gross, unsmoothed | -0.05 | 0.44 |
| Sharpe, gross, best-net half-life | 0.23 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 | -0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.23 | **0.48** | -0.34 | 0.05 | 0.42 |
| unsmoothed (h0) | -0.04 | -0.07 | 0.05 | 0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.28 | 0.00 | 0.14 | 0.03 | 0.22 | -0.60 | -0.19 | -0.02 | -0.36 | -0.11 | -0.16 | -0.11 | -0.10 | 0.02 | 0.47 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.77 | -0.04 | -17.58% | 17.24% | 136.8% |
| 2 | -3.94 | 0.07 | -9.70% | 9.62% | 76.3% |
| 5 | -2.58 | 0.12 | -6.30% | 6.34% | 50.4% |
| 10 | -1.70 | 0.20 | -4.23% | 4.49% | 35.6% |
| 20 | -1.07 | 0.22 | -2.81% | 3.13% | 24.9% |
| 40 | -0.79 | 0.06 | -2.26% | 2.19% | 17.4% |
| 60 | -0.52 | 0.23 | -1.43% | 1.81% | 14.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.49 | -0.23 | -0.21 | -0.30 | 0.25 | -0.12 | -0.14 | -0.21 | 0.22 | -0.06 | 0.22 | -0.14 | 0.26 | 0.13 | -0.01 | 0.34 | -0.31 | -0.96 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.25 | -0.09 | -0.75 | -0.51 | -6.17 | -0.09 | -0.75 |
| 2023 | 0.21 | 0.70 | -0.21 | 0.69 | -8.09 | 0.70 | -0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.23

- Top 1% of name-days: -3% of the gross P&L (13% of the absolute contributions); top 10 names: -101%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.97% against 0.63%).
- Against the market: long side -0.15% a year (Sharpe -0.11), short side 0.78% (Sharpe 0.47; positive = its names lagged the market); long share -24%. Raw: long 0.68%, short -0.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -68% | -0.42% | -0.38 | 0.37 |
| mid | 112% | 0.70% | 0.48 | 0.33 |
| high | 56% | 0.35% | 0.31 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOTV@2004-06-25 | FRGE | -0.205% | -32.6% | 64 |
| CVNA@2017-04-28 | CVNA | -0.164% | -26.2% | 481 |
| SI@2019-11-07 | SI | 0.159% | 25.3% | 314 |
| FRC@2010-12-09 |  | -0.156% | -24.9% | 333 |
| RETA@2016-05-26 |  | -0.142% | -22.6% | 439 |
| RXDX@2021-03-12 |  | -0.140% | -22.3% | 187 |
| APAT@2004-01-02 | CLFD | 0.131% | 20.9% | 312 |
| SIGA@2004-01-02 | SIGA | -0.127% | -20.2% | 274 |
| WTI@2005-01-28 | WTI | 0.124% | 19.8% | 186 |
| SNTA@2007-02-06 | MDGL | -0.113% | -17.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00217 | 165.7% | -0.3601% | -28.9% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | -0.00721 | -35.0% | 0.2527% | 20.3% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00083 | 268.1% | -0.2218% | -17.8% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00083 | 259.7% | 0.2152% | 17.3% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00102 | 198.9% | -0.2026% | -16.2% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | -0.00319 | 50.6% | -0.1615% | -12.9% |  |
| 2022-05-03 | HRMY@2020-08-19 | HRMY | 0.00893 | -17.6% | -0.1568% | -12.6% |  |
| 2022-11-03 | KD@2021-11-04 | KD | -0.01144 | -12.5% | 0.1433% | 11.5% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00100 | 135.8% | -0.1355% | -10.9% |  |
| 2023-07-20 | GFAI@2021-09-29 | GFAI | 0.00213 | 57.5% | 0.1222% | 9.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: 1203% of the gross P&L (11% of the absolute contributions); top 10 names: 436%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.16% against -0.10%).
- Against the market: long side 0.04% a year (Sharpe 0.03), short side -0.13% (Sharpe -0.09; positive = its names lagged the market); long share -43%. Raw: long 0.89%, short -0.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -826% | 0.79% | 0.68 | 0.34 |
| mid | 1001% | -0.96% | -0.75 | 0.33 |
| high | -75% | 0.07% | 0.06 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.180% | 188.0% | 479 |
| RSVA@2021-01-05 | ENVX | -0.096% | 100.1% | 481 |
| PRVB@2018-07-24 |  | 0.094% | -98.8% | 77 |
| GTLB@2021-10-14 | GTLB | -0.089% | 93.2% | 299 |
| MBI@2004-01-02 | MBI | -0.087% | 90.9% | 478 |
| OKTA@2017-04-07 | OKTA | 0.081% | -85.0% | 487 |
| EVA@2015-04-29 | EVA | 0.077% | -80.5% | 363 |
| SABR@2014-04-17 | SABR | -0.073% | 76.5% | 322 |
| RETA@2016-05-26 |  | -0.072% | 75.8% | 426 |
| WTW@2004-01-02 | WW | -0.072% | 75.7% | 318 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00106 | 268.1% | -0.2851% | 150.1% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00091 | 198.9% | -0.1811% | 95.4% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00068 | 259.7% | 0.1769% | -93.2% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00100 | 135.8% | -0.1364% | 71.8% |  |
| 2023-03-24 | SI@2019-11-07 | SI | 0.00223 | 52.2% | 0.1162% | -61.2% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00157 | -67.2% | 0.1052% | -55.4% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00080 | 124.8% | 0.0999% | -52.6% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00101 | 97.0% | 0.0981% | -51.7% |  |
| 2022-11-10 | CVNA@2017-04-28 | CVNA | -0.00302 | 31.6% | -0.0955% | 50.3% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00078 | 118.4% | 0.0920% | -48.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.01 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **162**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
