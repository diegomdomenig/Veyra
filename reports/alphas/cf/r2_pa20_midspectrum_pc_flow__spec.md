# r2_pa20_midspectrum_pc_flow__spec

Control for __xspec: minus the stock's residual on all 60 PCs over the last 2 sessions (return units), no factor leg.

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.99 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.49 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 191% / 12% / 9% |
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -0.99 |
| IC t-stat (Newey-West, 10 lags) | -1.40 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0029 / -1.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.06 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 14.5% |
| cost-model cost a year | 6.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / 2.48% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.64 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.64 | 0.55 |
| residual Sharpe after momentum and reversal | 0.99 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.46 |
| rank IC x 100 | -0.29 | -0.29 |
| IC t-stat | -1.40 | -1.46 |
| P&L t-stat, gross, unsmoothed | 0.86 | 0.79 |
| Sharpe, gross, best-net half-life | 0.65 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.68 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.66 | **0.99** | -0.07 | 0.54 | 0.69 |
| unsmoothed (h0) | 0.64 | 0.77 | -0.05 | 0.36 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.47 | 0.39 | -0.06 | -0.02 | -0.05 | 0.36 | -0.66 | -0.34 | -0.05 | -0.43 | 0.15 | 0.17 | -0.02 | 0.11 | -0.03 | 0.68 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.96 | 0.64 | -10.55% | 11.66% | 92.5% |
| 2 | -2.06 | 0.66 | -5.64% | 7.20% | 57.1% |
| 5 | -1.07 | 0.64 | -3.29% | 5.00% | 39.7% |
| 10 | -0.60 | 0.60 | -1.98% | 3.71% | 29.4% |
| 20 | -0.22 | 0.61 | -0.80% | 2.75% | 21.8% |
| 40 | 0.02 | 0.62 | 0.09% | 2.10% | 16.6% |
| 60 | 0.13 | 0.65 | 0.55% | 1.83% | 14.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.25 | -0.47 | -0.29 | 0.17 | 0.14 | -0.06 | -0.21 | -0.08 | 0.03 | -0.02 | -0.00 | -0.15 | -0.14 | -0.01 | 0.09 | -0.25 | -0.52 | -0.11 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.31 | 0.49 | -2.02 | 0.68 | -4.48 | 0.01 | -0.47 |
| 2023 | -0.26 | 0.88 | -2.13 | 0.60 | -5.60 | 1.40 | 0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.66

- Top 1% of name-days: 191% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.31% against 1.81%).
- Against the market: long side 0.58% a year (Sharpe 0.27), short side 1.23% (Sharpe 0.79; positive = its names lagged the market); long share 32%. Raw: long 1.52%, short 0.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | -0.30% | -0.24 | 0.35 |
| mid | 106% | 1.93% | 1.59 | 0.34 |
| high | 10% | 0.19% | 0.14 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | -0.142% | -7.8% | 477 |
| MARA@2014-07-28 | MARA | -0.141% | -7.8% | 477 |
| RXDX@2021-03-12 | RXDX | 0.135% | 7.4% | 148 |
| FRC@2010-12-09 |  | -0.130% | -7.2% | 333 |
| RSVA@2021-01-05 | ENVX | 0.122% | 6.7% | 498 |
| RETA@2016-05-26 | RETA | 0.116% | 6.4% | 411 |
| BCRX@2004-01-02 | BCRX | 0.111% | 6.1% | 501 |
| QTRX@2017-12-07 | QTRX | 0.103% | 5.7% | 501 |
| SIVB@2004-01-02 |  | -0.099% | -5.5% | 304 |
| FHC@2007-07-09 | VERU | 0.094% | 5.2% | 182 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00168 | 165.7% | 0.2781% | 7.7% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00225 | 82.0% | 0.1842% | 5.1% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00052 | 268.1% | 0.1397% | 3.9% |  |
| 2023-03-24 | SI@2019-11-07 | SI | 0.00252 | 52.2% | 0.1316% | 3.7% |  |
| 2023-07-20 | GFAI@2021-09-29 | GFAI | 0.00215 | 57.5% | 0.1236% | 3.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00056 | 198.9% | 0.1121% | 3.1% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.00185 | -57.7% | -0.1068% | -3.0% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | 0.00151 | 69.4% | 0.1049% | 2.9% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00178 | 57.7% | 0.1028% | 2.9% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00114 | 87.5% | -0.0996% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.64

- Top 1% of name-days: 197% of the gross P&L (11% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.02% against 1.36%).
- Against the market: long side 0.19% a year (Sharpe 0.10), short side 1.17% (Sharpe 0.75; positive = its names lagged the market); long share 14%. Raw: long 1.13%, short 0.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.21% | 0.20 | 0.35 |
| mid | 91% | 1.23% | 1.15 | 0.34 |
| high | -7% | -0.09% | -0.08 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.181% | 13.3% | 407 |
| PRVB@2018-07-24 | PRVB | -0.132% | -9.7% | 57 |
| BBIO@2019-06-27 | BBIO | 0.122% | 9.0% | 501 |
| TPIC@2016-07-22 | TPIC | 0.117% | 8.6% | 439 |
| AMC@2013-12-18 | AMC | -0.111% | -8.2% | 409 |
| SNTA@2007-02-06 | MDGL | -0.105% | -7.7% | 501 |
| NVCR@2015-10-02 | NVCR | 0.101% | 7.5% | 501 |
| BCRX@2004-01-02 | BCRX | 0.101% | 7.4% | 501 |
| LBIO@2015-02-26 | IOVA | 0.098% | 7.2% | 454 |
| PLTR@2020-09-30 | PLTR | 0.095% | 7.0% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00094 | 268.1% | -0.2525% | -9.4% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00096 | 259.7% | -0.2502% | -9.3% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00105 | 198.9% | 0.2090% | 7.7% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00085 | 165.7% | 0.1416% | 5.3% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00088 | 118.4% | 0.1043% | 3.9% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00122 | 82.0% | 0.1004% | 3.7% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00085 | 109.2% | 0.0925% | 3.4% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00070 | 124.8% | 0.0877% | 3.3% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | 0.00123 | 66.5% | 0.0818% | 3.0% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00105 | 75.9% | 0.0800% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.46 | -0.21 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **3,284**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
