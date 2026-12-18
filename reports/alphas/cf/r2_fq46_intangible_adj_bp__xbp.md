# r2_fq46_intangible_adj_bp__xbp

Rank of the main score less its fit on the rank of plain book-to-price within industry: what the intangible correction adds.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.46** |
| Sharpe, gross, unsmoothed | 1.34 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.49 / 1.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.70 / 1.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 11% / 16% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 1.19 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.15 |
| Sharpe, net, traded one session later | 1.17 |
| Sharpe, net of the cost model ($100M) | 0.86 |
| annual return, net of 5 bps | 2.03% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / 1.40% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.56.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.46 | 0.46 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 1.34 | 0.45 |
| residual Sharpe after momentum and reversal | 1.49 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 1.70 | 0.50 |
| rank IC x 100 | 0.18 | -0.31 |
| IC t-stat | 1.19 | -1.19 |
| P&L t-stat, gross, unsmoothed | 2.01 | 0.83 |
| Sharpe, gross, best-net half-life | 1.46 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.15 | 0.30 |
| best-net half-life | 60 | 20 |
| style R² | 0.27 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.46 | **1.49** | -0.00 | -0.05 | 0.01 |
| unsmoothed (h0) | 1.34 | 1.37 | -0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | 0.08 | 0.24 | 0.03 | 0.17 | 0.16 | 0.01 | 0.14 | -0.14 | -0.12 | -0.09 | -0.24 | -0.24 | -0.40 | -0.00 | 0.27 | 1.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.89 | 1.34 | 1.63% | 0.56% | 4.5% |
| 2 | 0.98 | 1.31 | 1.78% | 0.36% | 2.8% |
| 5 | 1.04 | 1.35 | 1.89% | 0.32% | 2.5% |
| 10 | 1.08 | 1.38 | 1.96% | 0.30% | 2.4% |
| 20 | 1.12 | 1.42 | 2.02% | 0.29% | 2.3% |
| 40 | 1.14 | 1.45 | 2.04% | 0.29% | 2.3% |
| 60 | 1.15 | 1.46 | 2.03% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.20 | 0.19 | 0.18 | 0.18 | 0.17 | 0.18 | 0.19 | 0.19 | 0.17 | 0.18 | 0.18 | 0.19 | 0.20 | 0.19 | 0.18 | 0.17 | 0.16 | 0.15 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.23 | 0.84 | 0.55 | 0.67 | 0.24 | 0.84 | 0.55 |
| 2023 | 0.13 | 2.19 | 1.88 | 2.16 | 1.69 | 2.19 | 1.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.46

- Top 1% of name-days: 25% of the gross P&L (11% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 1.70 (return a year 2.85% against 2.56%).
- Against the market: long side 1.15% a year (Sharpe 1.04), short side 1.40% (Sharpe 1.23; positive = its names lagged the market); long share 45%. Raw: long 2.06%, short 0.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 1.10% | 0.97 | 0.36 |
| mid | 24% | 0.62% | 0.70 | 0.33 |
| high | 33% | 0.84% | 1.07 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CDLX@2018-02-09 | CDLX | 0.133% | 5.2% | 293 |
| SNTA@2007-02-06 | MDGL | -0.122% | -4.8% | 501 |
| MNDL@2013-06-12 | APPS | 0.109% | 4.3% | 461 |
| CVNA@2017-04-28 | CVNA | 0.109% | 4.2% | 481 |
| TRHC@2016-09-29 | TRHC | 0.092% | 3.6% | 83 |
| UPLD@2014-11-06 | UPLD | 0.091% | 3.5% | 314 |
| JWS@2020-07-06 | CANO | 0.087% | 3.4% | 103 |
| IHRT@2019-07-18 | IHRT | 0.087% | 3.4% | 313 |
| ENTA@2013-03-21 | ENTA | -0.086% | -3.4% | 501 |
| ARQT@2020-01-31 | ARQT | -0.086% | -3.3% | 251 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00088 | 268.1% | -0.2368% | -4.6% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00071 | 259.7% | 0.1842% | 3.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00137 | 124.8% | -0.1715% | -3.4% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00101 | 135.8% | 0.1373% | 2.7% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00060 | 198.9% | 0.1202% | 2.4% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00066 | 165.7% | -0.1088% | -2.1% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | -0.00176 | 57.7% | -0.1012% | -2.0% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | -0.00150 | 65.6% | -0.0985% | -1.9% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00096 | 99.7% | -0.0959% | -1.9% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00117 | 81.8% | -0.0956% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.34

- Top 1% of name-days: 36% of the gross P&L (11% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 1.54 (return a year 2.69% against 2.45%).
- Against the market: long side 1.04% a year (Sharpe 0.84), short side 1.40% (Sharpe 1.18; positive = its names lagged the market); long share 42%. Raw: long 1.97%, short 0.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 1.02% | 0.88 | 0.36 |
| mid | 19% | 0.47% | 0.52 | 0.34 |
| high | 39% | 0.95% | 1.14 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CDLX@2018-02-09 | CDLX | 0.148% | 6.0% | 293 |
| SNTA@2007-02-06 | MDGL | -0.111% | -4.5% | 501 |
| RETA@2016-05-26 |  | 0.110% | 4.5% | 436 |
| CVNA@2017-04-28 | CVNA | 0.109% | 4.5% | 480 |
| BLNK@2018-02-14 | BLNK | 0.103% | 4.2% | 419 |
| MNDL@2013-06-12 | APPS | 0.102% | 4.2% | 461 |
| TRHC@2016-09-29 | TRHC | 0.102% | 4.2% | 83 |
| PRVB@2018-07-24 |  | 0.099% | 4.0% | 80 |
| UPST@2020-12-16 | UPST | 0.095% | 3.9% | 500 |
| IHRT@2019-07-18 | IHRT | 0.094% | 3.8% | 313 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00083 | 259.7% | 0.2166% | 4.5% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00080 | 268.1% | -0.2142% | -4.4% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00138 | 124.8% | -0.1718% | -3.5% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00079 | 198.9% | 0.1571% | 3.2% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00099 | 135.8% | 0.1340% | 2.8% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | -0.00187 | 57.7% | -0.1076% | -2.2% |  |
| 2022-11-10 | MNDL@2013-06-12 | APPS | -0.00169 | 60.9% | -0.1027% | -2.1% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | -0.00156 | 65.6% | -0.1022% | -2.1% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00056 | 165.7% | -0.0935% | -1.9% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00093 | 99.7% | -0.0926% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.14 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **3,676**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
