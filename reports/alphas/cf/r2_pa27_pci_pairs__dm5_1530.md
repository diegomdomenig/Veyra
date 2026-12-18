# r2_pa27_pci_pairs__dm5_1530

Minus the change of M^ from the close of t-5 to 15:30 of t over its in-window sd (the AR state's recent move).

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.86 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.47 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 147% / 16% / -29% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.29 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 11.1% |
| cost-model cost a year | 4.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / 0.40% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.63 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.05 | 0.36 |
| residual Sharpe after momentum and reversal | 0.86 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.53 |
| rank IC x 100 | -0.06 | -0.03 |
| IC t-stat | -0.29 | -0.14 |
| P&L t-stat, gross, unsmoothed | 0.07 | 0.52 |
| Sharpe, gross, best-net half-life | 0.55 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.53 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.86** | -0.29 | 0.24 | 0.48 |
| unsmoothed (h0) | 0.05 | -0.13 | 0.01 | 0.40 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.45 | 0.39 | -0.02 | -0.06 | 0.00 | 0.35 | -0.55 | -0.33 | 0.05 | -0.40 | 0.12 | 0.13 | -0.11 | 0.07 | 0.03 | 0.53 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.48 | 0.05 | -7.82% | 7.68% | 61.0% |
| 2 | -1.88 | 0.06 | -4.55% | 4.43% | 35.2% |
| 5 | -1.39 | 0.06 | -3.41% | 3.29% | 26.1% |
| 10 | -1.03 | 0.12 | -2.57% | 2.61% | 20.7% |
| 20 | -0.61 | 0.28 | -1.56% | 2.01% | 16.0% |
| 40 | -0.21 | 0.48 | -0.54% | 1.58% | 12.5% |
| 60 | -0.05 | 0.55 | -0.15% | 1.40% | 11.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.29 | -0.19 | -0.44 | -0.29 | -0.19 | -0.09 | -0.24 | -0.08 | -0.05 | 0.04 | 0.02 | 0.10 | 0.10 | 0.08 | 0.03 | 0.09 | 0.00 | 0.07 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.12 | 0.11 | -0.52 | -0.07 | -3.46 | 0.11 | -0.52 |
| 2023 | -0.00 | 1.09 | 0.50 | 0.18 | -3.50 | 1.09 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: 147% of the gross P&L (16% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.23% against 1.50%).
- Against the market: long side 1.08% a year (Sharpe 0.56), short side 0.40% (Sharpe 0.27; positive = its names lagged the market); long share 73%. Raw: long 2.01%, short -0.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -18% | -0.26% | -0.21 | 0.32 |
| mid | 99% | 1.48% | 1.12 | 0.33 |
| high | 19% | 0.28% | 0.22 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMCI@2007-03-29 | SMCI | -0.221% | -14.7% | 372 |
| CELH@2017-05-24 | CELH | -0.199% | -13.3% | 141 |
| CENX@2004-01-02 | CENX | -0.199% | -13.2% | 477 |
| MRVI@2020-11-20 | MRVI | 0.181% | 12.0% | 282 |
| UPST@2020-12-16 | UPST | 0.177% | 11.8% | 435 |
| LOB@2015-07-23 | LOB | -0.171% | -11.4% | 498 |
| COIN@2021-04-14 | COIN | -0.167% | -11.1% | 435 |
| BLI@2020-07-17 | BLI | 0.161% | 10.8% | 80 |
| IMGN@2004-01-02 | IMGN | 0.158% | 10.5% | 207 |
| AEHR@2004-01-02 | AEHR | -0.154% | -10.3% | 372 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00194 | 165.7% | 0.3212% | 10.8% |  |
| 2022-01-06 | BLI@2020-07-17 | BLI | -0.00688 | -39.3% | 0.2702% | 9.1% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00169 | 135.8% | 0.2299% | 7.7% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00085 | 259.7% | 0.2215% | 7.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00103 | 198.9% | -0.2055% | -6.9% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00148 | 109.2% | -0.1618% | -5.4% |  |
| 2022-06-27 | AXSM@2015-11-19 | AXSM | 0.00293 | 51.4% | 0.1505% | 5.0% |  |
| 2023-04-17 | MORF@2019-06-27 | MORF | 0.00636 | 22.5% | 0.1430% | 4.8% |  |
| 2022-03-09 | BMBL@2021-02-11 | BMBL | 0.00328 | 41.9% | 0.1374% | 4.6% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00222 | -61.5% | -0.1366% | -4.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: -73% of the gross P&L (10% of the absolute contributions); top 10 names: 343%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.23% against 0.11%).
- Against the market: long side 1.46% a year (Sharpe 0.85), short side -1.35% (Sharpe -1.02; positive = its names lagged the market); long share 1335%. Raw: long 2.39%, short -2.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1186% | -1.31% | -1.19 | 0.30 |
| mid | 754% | 0.83% | 0.72 | 0.33 |
| high | 532% | 0.59% | 0.53 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 | PRVB | -0.129% | -117.0% | 57 |
| MRTX@2013-07-15 | MRTX | -0.118% | -106.8% | 420 |
| SNTA@2007-02-06 | MDGL | 0.112% | 101.5% | 357 |
| CVNA@2017-04-28 | CVNA | 0.108% | 97.9% | 75 |
| TDOC@2015-07-01 | TDOC | 0.105% | 95.5% | 459 |
| PENN@2004-01-02 | PENN | 0.102% | 92.8% | 501 |
| PRO@2007-06-28 | PRO | 0.101% | 91.3% | 462 |
| W@2014-10-02 | W | 0.095% | 86.3% | 399 |
| RETA@2016-05-26 | RETA | 0.095% | 86.0% | 273 |
| OSTK@2004-01-02 | OSTK | -0.093% | -84.4% | 420 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00099 | 259.7% | -0.2583% | -117.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00107 | 198.9% | 0.2137% | 97.6% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00073 | 268.1% | 0.1964% | 89.7% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00125 | 118.4% | 0.1479% | 67.5% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00072 | 165.7% | 0.1188% | 54.2% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00143 | 81.7% | 0.1171% | 53.5% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00089 | 124.8% | 0.1108% | 50.6% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | 0.00188 | -55.0% | -0.1034% | -47.2% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00113 | 87.5% | -0.0989% | -45.1% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | 0.00153 | 58.8% | 0.0899% | 41.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.57 | -0.15 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **5,076**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
