# r2_pa59_ll_overnight_peer_gap__1530_bal

PA59 at 15:30 with the two legs at equal weight (robust z of each, summed).

Family PX-A, catalogue idea PA59; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.95 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.88 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 11% / -16% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 1.15 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.90 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.05 |
| Sharpe, net, traded one session later | -1.13 |
| Sharpe, net of the cost model ($100M) | -2.48 |
| annual return, net of 5 bps | -2.15% |
| daily turnover | 17.1% |
| cost-model cost a year | 5.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.76% / 1.04% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.92 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.65 | 0.50 |
| residual Sharpe after momentum and reversal | 0.95 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.91 |
| rank IC x 100 | 0.21 | 0.19 |
| IC t-stat | 1.15 | 1.06 |
| P&L t-stat, gross, unsmoothed | 0.80 | 0.66 |
| Sharpe, gross, best-net half-life | 0.11 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.90 | -0.74 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.90 | **0.95** | -0.04 | 0.18 | 0.20 |
| unsmoothed (h0) | 0.65 | 0.65 | -0.02 | 0.07 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.17 | -0.14 | -0.16 | -0.05 | 0.14 | -0.36 | -0.36 | -0.13 | -0.17 | 0.25 | 0.35 | 0.16 | 0.30 | -0.10 | 0.47 | -1.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.56 | 0.65 | -16.10% | 16.84% | 133.6% |
| 2 | -5.05 | 0.90 | -8.75% | 10.05% | 79.8% |
| 5 | -3.02 | 0.81 | -5.56% | 6.80% | 54.0% |
| 10 | -2.03 | 0.64 | -3.94% | 4.93% | 39.1% |
| 20 | -1.40 | 0.41 | -2.94% | 3.54% | 28.1% |
| 40 | -1.02 | 0.21 | -2.34% | 2.57% | 20.4% |
| 60 | -0.90 | 0.11 | -2.15% | 2.16% | 17.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | -0.12 | -0.13 | -0.02 | -0.11 | -0.15 | 0.11 | -0.14 | -0.00 | -0.16 | -0.08 | 0.03 | 0.01 | 0.33 | -0.21 | -0.07 | 0.01 | 0.13 | -0.04 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.13 | 1.20 | -4.34 | 0.96 | -9.54 | -0.15 | -1.08 |
| 2023 | 0.28 | 0.56 | -5.90 | 0.30 | -11.75 | 0.40 | -0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.90

- Top 1% of name-days: 65% of the gross P&L (11% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 1.49% against 1.56%).
- Against the market: long side 0.74% a year (Sharpe 0.72), short side 0.83% (Sharpe 0.78; positive = its names lagged the market); long share 47%. Raw: long 1.67%, short -0.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.77% | 0.70 | 0.32 |
| mid | 62% | 0.96% | 1.00 | 0.33 |
| high | -12% | -0.18% | -0.20 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HMST@2012-02-10 | HMST | -0.112% | -7.2% | 461 |
| YNDX@2011-05-24 |  | -0.100% | -6.4% | 40 |
| DMYI@2021-01-04 | IONQ | -0.097% | -6.2% | 285 |
| FRC@2010-12-09 |  | -0.096% | -6.2% | 333 |
| GH@2018-10-04 | GH | -0.083% | -5.3% | 501 |
| BOOT@2014-10-30 | BOOT | 0.082% | 5.2% | 501 |
| TWST@2018-10-31 | TWST | 0.081% | 5.2% | 501 |
| BMBL@2021-02-11 | BMBL | 0.079% | 5.1% | 351 |
| SIVB@2004-01-02 |  | 0.076% | 4.9% | 302 |
| AMRC@2010-07-22 | AMRC | -0.075% | -4.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-28 | YNDX@2011-05-24 |  | 0.00202 | -55.0% | -0.1111% | -3.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00078 | 124.8% | 0.0973% | 3.1% |  |
| 2022-01-06 | BLI@2020-07-17 | BLI | 0.00232 | -39.3% | -0.0909% | -2.9% |  |
| 2023-10-13 | OM@2020-09-15 | OM | 0.00181 | -49.9% | -0.0904% | -2.9% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | 0.00146 | -61.8% | -0.0903% | -2.9% |  |
| 2023-07-20 | VIR@2019-10-11 | VIR | 0.00200 | -44.9% | -0.0898% | -2.9% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00107 | -80.4% | -0.0858% | -2.8% | yes |
| 2022-02-28 | EPAM@2012-02-08 | EPAM | 0.00181 | -45.7% | -0.0828% | -2.7% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00093 | 87.5% | -0.0814% | -2.6% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00068 | 118.4% | 0.0810% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.65

- Top 1% of name-days: -39% of the gross P&L (10% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.14% against 0.99%).
- Against the market: long side 0.78% a year (Sharpe 0.83), short side 0.21% (Sharpe 0.22; positive = its names lagged the market); long share 79%. Raw: long 1.71%, short -0.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.59% | 0.59 | 0.31 |
| mid | 52% | 0.51% | 0.58 | 0.33 |
| high | -11% | -0.11% | -0.13 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWST@2018-10-31 | TWST | 0.141% | 14.2% | 501 |
| PAGS@2018-01-24 | PAGS | 0.107% | 10.8% | 501 |
| RETA@2016-05-26 | RETA | -0.101% | -10.2% | 407 |
| LYFT@2019-03-29 | LYFT | 0.095% | 9.6% | 501 |
| ADPT@2019-06-27 | ADPT | 0.084% | 8.4% | 461 |
| W@2014-10-02 | W | 0.081% | 8.1% | 501 |
| BBBY@2004-01-02 | BBBY | -0.080% | -8.1% | 185 |
| DMYI@2021-01-04 | IONQ | -0.077% | -7.7% | 285 |
| CROX@2006-02-08 | CROX | -0.076% | -7.6% | 501 |
| GH@2018-10-04 | GH | -0.074% | -7.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00092 | 198.9% | -0.1839% | -9.3% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00106 | 87.8% | -0.0934% | -4.7% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00101 | 87.5% | -0.0884% | -4.5% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | 0.00107 | 81.8% | 0.0872% | 4.4% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00114 | -74.6% | 0.0854% | 4.3% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00070 | 109.2% | 0.0767% | 3.9% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00093 | -80.6% | -0.0751% | -3.8% | yes |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00095 | 75.9% | -0.0717% | -3.6% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | 0.00102 | -70.5% | -0.0717% | -3.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00055 | 124.8% | 0.0681% | 3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.38 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **6,868**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
