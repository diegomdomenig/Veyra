# r2_ma16_foreign_overnight_gap__k3

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: the foreign move from the close of t-3 to the open of t (daily moves of t-2 and t-1 plus today's overnight), orthogonal to the stock's residual move over the same span.

Family MA, catalogue idea MA16; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.90 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.75 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 10% / 50% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -0.52 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.06 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.10 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 11.5% |
| cost-model cost a year | 3.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.69% / -0.48% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.44 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.05 | -0.99 |
| residual Sharpe after momentum and reversal | 0.90 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.33 |
| rank IC x 100 | -0.14 | -0.50 |
| IC t-stat | -0.52 | -1.58 |
| P&L t-stat, gross, unsmoothed | 0.06 | -1.48 |
| Sharpe, gross, best-net half-life | 0.54 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.17 |
| best-net half-life | 40 | 40 |
| style R² | 0.05 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.81 | **0.90** | -0.06 | -0.13 | 0.06 |
| unsmoothed (h0) | 0.05 | 0.12 | -0.08 | -0.09 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.02 | -0.04 | -0.04 | -0.02 | -0.06 | -0.09 | 0.07 | 0.07 | 0.03 | 0.09 | 0.02 | 0.04 | -0.03 | -0.06 | 0.05 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.42 | 0.05 | -10.19% | 10.04% | 79.7% |
| 2 | -2.23 | 0.72 | -5.09% | 6.47% | 51.3% |
| 5 | -1.10 | 0.81 | -2.69% | 4.41% | 35.0% |
| 10 | -0.62 | 0.80 | -1.47% | 3.11% | 24.7% |
| 20 | -0.30 | 0.70 | -0.70% | 2.08% | 16.5% |
| 40 | -0.23 | 0.54 | -0.51% | 1.45% | 11.5% |
| 60 | -0.67 | 0.03 | -1.42% | 1.24% | 9.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | 0.18 | -0.01 | 0.09 | 0.03 | 0.26 | 0.62 | 0.37 | -0.02 | 0.03 | 0.35 | 0.71 | -0.20 | -0.47 | -0.09 | 0.06 | 0.37 | 0.14 | -0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.05 | 0.76 | -0.94 | 0.39 | -3.43 | -0.11 | -0.82 |
| 2023 | -0.32 | 0.86 | -1.28 | -0.38 | -5.76 | 1.28 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.81

- Top 1% of name-days: 67% of the gross P&L (10% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.68% against 1.97%).
- Against the market: long side 2.19% a year (Sharpe 1.17), short side -0.25% (Sharpe -0.15; positive = its names lagged the market); long share 113%. Raw: long 3.12%, short -1.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 101% | 1.99% | 1.53 | 0.31 |
| mid | 10% | 0.20% | 0.19 | 0.32 |
| high | -11% | -0.22% | -0.21 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | 0.543% | 27.6% | 210 |
| MARA@2014-07-28 | MARA | 0.118% | 6.0% | 415 |
| X@2004-01-02 | X | 0.088% | 4.5% | 501 |
| SABR@2014-04-17 | SABR | 0.086% | 4.4% | 334 |
| MSTR@2004-01-02 | MSTR | 0.084% | 4.2% | 501 |
| SEDG@2015-03-26 | SEDG | -0.081% | -4.1% | 501 |
| CREE@2004-01-02 | WOLF | 0.080% | 4.1% | 501 |
| SMG@2004-01-02 | SMG | -0.079% | -4.0% | 501 |
| CLF@2004-01-02 | CLF | 0.077% | 3.9% | 501 |
| NVCR@2015-10-02 | NVCR | 0.076% | 3.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00806 | 135.8% | 1.0947% | 28.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00076 | 198.9% | -0.1504% | -3.8% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00046 | 268.1% | -0.1234% | -3.2% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00047 | 259.7% | 0.1226% | 3.1% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00089 | 124.8% | -0.1111% | -2.8% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00075 | 118.4% | -0.0893% | -2.3% |  |
| 2023-10-03 | GRPN@2011-11-04 | GRPN | 0.00801 | -9.9% | -0.0793% | -2.0% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00072 | 109.2% | -0.0785% | -2.0% |  |
| 2023-11-02 | CFLT@2021-06-24 | CFLT | 0.00175 | -42.1% | -0.0737% | -1.9% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.00111 | -57.7% | -0.0642% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: 1093% of the gross P&L (9% of the absolute contributions); top 10 names: -753%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.23% against 0.11%).
- Against the market: long side 1.00% a year (Sharpe 0.62), short side -0.90% (Sharpe -0.52; positive = its names lagged the market); long share 1019%. Raw: long 1.93%, short -1.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 479% | 0.51% | 0.52 | 0.31 |
| mid | -315% | -0.33% | -0.33 | 0.32 |
| high | -64% | -0.07% | -0.06 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ETSY@2015-04-16 | ETSY | -0.115% | -108.3% | 501 |
| AXNX@2018-10-31 | AXNX | -0.108% | -102.2% | 501 |
| RUN@2015-08-05 | RUN | -0.103% | -97.7% | 501 |
| NTRA@2015-07-02 | NTRA | -0.103% | -97.1% | 501 |
| VRNS@2014-02-28 | VRNS | -0.102% | -96.5% | 501 |
| SNTA@2007-02-06 | MDGL | -0.093% | -88.1% | 501 |
| W@2014-10-02 | W | -0.090% | -84.7% | 501 |
| FATE@2013-10-01 | FATE | 0.089% | 84.2% | 376 |
| OSTK@2004-01-02 | BYON | -0.086% | -81.3% | 501 |
| MAXR@2017-10-10 |  | -0.086% | -80.9% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00084 | 198.9% | -0.1661% | -79.0% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00060 | 268.1% | -0.1608% | -76.5% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00108 | 135.8% | 0.1469% | 69.8% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00083 | 124.8% | -0.1038% | -49.3% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00039 | 259.7% | 0.1001% | 47.6% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | -0.00130 | -61.5% | 0.0799% | 38.0% |  |
| 2023-08-28 | HE@2004-01-02 | HE | -0.00177 | 44.6% | -0.0792% | -37.6% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00068 | 93.9% | -0.0641% | -30.5% |  |
| 2023-03-02 | SI@2019-11-07 | SI | -0.00102 | -57.7% | 0.0590% | 28.1% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | -0.00087 | 67.7% | -0.0590% | -28.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.17 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **2,402**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
