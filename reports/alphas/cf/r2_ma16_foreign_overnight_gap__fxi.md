# r2_ma16_foreign_overnight_gap__fxi

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: FXI alone (OLS exposure to purged FXI) times its overnight shock, orthogonal to e_on.

Family MA, catalogue idea MA16; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.60** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.62 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.48 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 11% / 11% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.35 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.34 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.66 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | 1.35% |
| daily turnover | 12.1% |
| cost-model cost a year | 4.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.94% / 1.22% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.47.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.60 | 1.09 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.21 | 0.07 |
| residual Sharpe after momentum and reversal | 1.62 | 1.41 |
| Sharpe, gross, returns clipped at ±30% | 1.48 | 0.96 |
| rank IC x 100 | -0.06 | -0.06 |
| IC t-stat | -0.35 | -0.13 |
| P&L t-stat, gross, unsmoothed | 0.34 | 0.09 |
| Sharpe, gross, best-net half-life | 1.57 | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 | 0.70 |
| best-net half-life | 40 | 60 |
| style R² | 0.12 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.60 | **1.62** | 0.02 | -0.04 | 0.02 |
| unsmoothed (h0) | 0.21 | 0.24 | -0.01 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.12 | -0.17 | -0.15 | 0.01 | -0.15 | 0.02 | 0.11 | -0.10 | 0.09 | 0.03 | 0.06 | 0.08 | 0.10 | -0.02 | 0.12 | 0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.07 | 0.21 | -13.92% | 14.04% | 111.4% |
| 2 | -3.14 | 1.53 | -6.52% | 9.28% | 73.7% |
| 5 | -2.28 | 0.73 | -4.40% | 5.48% | 43.5% |
| 10 | -0.50 | 1.13 | -0.92% | 2.72% | 21.6% |
| 20 | 0.22 | 1.30 | 0.41% | 1.77% | 14.0% |
| 40 | 0.67 | 1.57 | 1.35% | 1.53% | 12.1% |
| 60 | 0.66 | 1.60 | 1.14% | 1.35% | 10.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.21 | -0.02 | 0.33 | 0.40 | 0.15 | 0.24 | 0.18 | -0.04 | -0.15 | 0.13 | 0.45 | 0.19 | -0.04 | 0.14 | 0.14 | 0.11 | 0.01 | 0.12 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.06 | 1.58 | 0.83 | 0.71 | -5.21 | 1.17 | 0.29 |
| 2023 | -0.17 | 1.64 | 0.46 | -0.42 | -9.49 | 1.94 | 1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.60

- Top 1% of name-days: 39% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.48 (return a year 2.47% against 2.73%).
- Against the market: long side 1.51% a year (Sharpe 0.95), short side 1.23% (Sharpe 0.94; positive = its names lagged the market); long share 55%. Raw: long 2.42%, short 0.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.14% | -0.11 | 0.32 |
| mid | 54% | 1.47% | 1.62 | 0.32 |
| high | 51% | 1.40% | 1.40 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMCI@2007-03-29 | SMCI | 0.340% | 12.4% | 376 |
| ONEM@2020-01-31 |  | 0.138% | 5.0% | 204 |
| NFE@2019-01-31 | NFE | -0.112% | -4.1% | 204 |
| SNTA@2007-02-06 | MDGL | 0.103% | 3.8% | 501 |
| FATE@2013-10-01 | FATE | -0.097% | -3.5% | 376 |
| DMYI@2021-01-04 | IONQ | 0.095% | 3.5% | 183 |
| IMGN@2004-01-02 | IMGN | -0.095% | -3.5% | 210 |
| CNXC@2020-12-01 | CNXC | 0.094% | 3.5% | 204 |
| WWW@2004-01-02 | WWW | -0.090% | -3.3% | 501 |
| ALGM@2020-10-29 | ALGM | -0.085% | -3.1% | 183 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-10 | CERT@2020-12-11 | CERT | -0.03267 | -7.3% | 0.2389% | 4.4% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00162 | 135.8% | -0.2193% | -4.0% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00072 | 268.1% | 0.1934% | 3.6% |  |
| 2023-05-10 | HCAT@2019-07-25 | HCAT | -0.00795 | -17.5% | 0.1390% | 2.6% |  |
| 2022-07-21 | SMCI@2007-03-29 | SMCI | 0.01028 | 13.3% | 0.1367% | 2.5% |  |
| 2023-01-10 | ACCD@2020-07-02 | ACCD | -0.00584 | 23.4% | -0.1365% | -2.5% |  |
| 2022-06-09 | AMPH@2014-06-25 | AMPH | -0.00597 | -21.2% | 0.1263% | 2.3% |  |
| 2023-03-10 | IPOE@2020-11-30 | SOFI | -0.01480 | -8.4% | 0.1240% | 2.3% |  |
| 2023-03-13 | CERT@2020-12-11 | CERT | -0.02978 | 4.1% | -0.1221% | -2.2% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | 0.00171 | 69.4% | 0.1191% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: 79% of the gross P&L (9% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.30% against 0.38%).
- Against the market: long side 0.87% a year (Sharpe 0.57), short side -0.49% (Sharpe -0.30; positive = its names lagged the market); long share 229%. Raw: long 1.79%, short -1.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 180% | 0.68% | 0.53 | 0.31 |
| mid | -132% | -0.50% | -0.46 | 0.32 |
| high | 52% | 0.20% | 0.20 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVCR@2015-10-02 | NVCR | 0.159% | 42.3% | 501 |
| CVNA@2017-04-28 | CVNA | 0.145% | 38.6% | 481 |
| TDS@2004-01-02 | TDS | -0.094% | -24.9% | 501 |
| MARA@2014-07-28 | MARA | -0.089% | -23.7% | 415 |
| USM@2004-01-02 | USM | -0.088% | -23.5% | 501 |
| SNTA@2007-02-06 | MDGL | -0.083% | -22.2% | 501 |
| AMC@2013-12-18 | AMC | 0.074% | 19.8% | 417 |
| ARVN@2018-09-27 | ARVN | -0.071% | -18.9% | 501 |
| THC@2004-01-02 | THC | 0.070% | 18.7% | 501 |
| SMCI@2007-03-29 | SMCI | 0.069% | 18.4% | 376 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00064 | 268.1% | -0.1711% | -22.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00059 | 198.9% | -0.1169% | -15.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00082 | 124.8% | 0.1018% | 13.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00072 | 135.8% | 0.0977% | 13.1% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00141 | 67.7% | 0.0955% | 12.8% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00101 | 92.9% | -0.0938% | -12.5% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00152 | -61.5% | -0.0937% | -12.5% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00101 | 87.8% | -0.0891% | -11.9% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00075 | 118.4% | -0.0882% | -11.8% |  |
| 2023-03-02 | SI@2019-11-07 | SI | -0.00147 | -57.7% | 0.0848% | 11.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | -0.43 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **2,444**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
