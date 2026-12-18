# r2_fq16_loss_firm_rd_driven__resid_rd

Main score residualised on R&D / average assets among loss firms: profit before R&D at the same R&D intensity.

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.12 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -636% / 11% / -372% |
| rank IC (1 session ahead), mean | 0.0075 |
| IC information ratio, annualised | 1.83 |
| IC t-stat (Newey-West, 10 lags) | 2.36 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0075 / 2.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.17 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 4.3% |
| cost-model cost a year | 2.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -2.21% / 2.67% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 18% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.49 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.12 | 0.49 |
| residual Sharpe after momentum and reversal | 0.12 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.64 |
| rank IC x 100 | 0.75 | 1.60 |
| IC t-stat | 2.36 | 3.25 |
| P&L t-stat, gross, unsmoothed | 0.17 | 0.72 |
| Sharpe, gross, best-net half-life | 0.12 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.38 |
| best-net half-life | 2 | 0 |
| style R² | 0.18 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.12 | **0.12** | 0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.12 | 0.12 | 0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.22 | -0.20 | -0.02 | -0.04 | -0.15 | 0.00 | 0.07 | 0.04 | 0.15 | -0.02 | 0.06 | 0.38 | 0.14 | -0.05 | 0.18 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.12 | -0.30% | 0.61% | 4.8% |
| 2 | -0.05 | 0.12 | -0.24% | 0.54% | 4.3% |
| 5 | -0.06 | 0.11 | -0.28% | 0.52% | 4.1% |
| 10 | -0.15 | 0.02 | -0.66% | 0.51% | 4.0% |
| 20 | -0.15 | 0.02 | -0.67% | 0.50% | 4.0% |
| 40 | -0.06 | 0.11 | -0.24% | 0.49% | 3.9% |
| 60 | -0.06 | 0.11 | -0.25% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.75 | 0.74 | 0.72 | 0.74 | 0.71 | 0.72 | 0.72 | 0.67 | 0.67 | 0.66 | 0.66 | 0.64 | 0.66 | 0.65 | 0.65 | 0.62 | 0.63 | 0.58 | 0.59 | 0.60 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.05 | 0.41 | 0.21 | 0.41 | 0.21 | 0.41 | 0.23 |
| 2023 | 0.45 | -0.19 | -0.37 | -0.19 | -0.37 | -0.19 | -0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.12

- Top 1% of name-days: -636% of the gross P&L (11% of the absolute contributions); top 10 names: -372%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.84% against 0.55%).
- Against the market: long side -2.32% a year (Sharpe -0.25), short side 2.77% (Sharpe 0.27; positive = its names lagged the market); long share -511%. Raw: long -1.44%, short 1.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 372% | 2.05% | 0.69 | 0.41 |
| mid | -528% | -2.92% | -1.01 | 0.35 |
| high | 256% | 1.42% | 0.62 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.845% | -152.9% | 490 |
| CDXS@2010-04-22 | CDXS | -0.631% | -114.2% | 252 |
| SNTA@2007-02-06 | MDGL | -0.631% | -114.2% | 501 |
| PRVB@2018-07-24 |  | -0.550% | -99.6% | 81 |
| ENTA@2013-03-21 | ENTA | -0.529% | -95.7% | 501 |
| ARQT@2020-01-31 | ARQT | 0.400% | 72.5% | 251 |
| LOKB@2021-01-25 | NVTS | 0.370% | 66.9% | 229 |
| PRTA@2012-12-21 | PRTA | 0.364% | 65.9% | 350 |
| AXSM@2015-11-19 | AXSM | -0.361% | -65.4% | 501 |
| ICPT@2012-10-11 |  | 0.357% | 64.5% | 482 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00477 | 259.7% | -1.2377% | -112.7% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00438 | 268.1% | -1.1735% | -106.9% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00961 | 87.5% | 0.8410% | 76.6% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00795 | 82.8% | 0.6576% | 59.9% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00766 | 79.2% | 0.6065% | 55.2% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00364 | 165.7% | -0.6026% | -54.9% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00759 | 68.4% | -0.5194% | -47.3% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00470 | 109.2% | -0.5126% | -46.7% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00611 | 82.0% | -0.5008% | -45.6% |  |
| 2022-07-15 | CDXS@2010-04-22 | CDXS | 0.01018 | -44.7% | -0.4556% | -41.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.78 | 0.51 | 1.06 |

## Trials

Trials in this window, every evaluation counted: **2,080**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
