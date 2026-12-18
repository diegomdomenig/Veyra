# r2_pr37_max_on_vs_id__onmkt_xcum

Minus market-adjusted overnight MAX ⟂ 21-session on and id returns.

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.56** |
| Sharpe, gross, unsmoothed | -0.27 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.55 / -0.31 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.42 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -29% / 12% / 94% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.17 |
| IC t-stat (Newey-West, 10 lags) | -0.21 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.31 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.44% / 1.46% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.52.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | -0.27 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | -0.27 | -0.97 |
| residual Sharpe after momentum and reversal | 0.55 | -0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | -0.53 |
| rank IC x 100 | -0.03 | -0.31 |
| IC t-stat | -0.21 | -1.57 |
| P&L t-stat, gross, unsmoothed | -0.31 | -1.34 |
| Sharpe, gross, best-net half-life | 0.56 | -0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | -0.76 |
| best-net half-life | 40 | 40 |
| style R² | 0.28 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.56 | **0.55** | 0.02 | -0.02 | 0.00 |
| unsmoothed (h0) | -0.27 | -0.31 | 0.04 | 0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.27 | -0.31 | -0.35 | 0.00 | 0.04 | -0.03 | 0.05 | -0.02 | -0.14 | 0.20 | -0.00 | 0.05 | 0.39 | 0.11 | -0.13 | 0.28 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.99 | -0.27 | -3.20% | 2.51% | 19.9% |
| 2 | -1.38 | -0.35 | -2.28% | 1.45% | 11.5% |
| 5 | -0.94 | -0.12 | -1.60% | 1.15% | 9.1% |
| 10 | -0.53 | 0.17 | -0.92% | 0.96% | 7.6% |
| 20 | -0.14 | 0.46 | -0.24% | 0.79% | 6.2% |
| 40 | 0.06 | 0.56 | 0.10% | 0.64% | 5.1% |
| 60 | -0.01 | 0.44 | -0.02% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.07 | -0.08 | -0.13 | -0.12 | -0.15 | -0.18 | -0.09 | -0.03 | 0.01 | 0.02 | 0.06 | 0.00 | -0.02 | -0.05 | 0.01 | 0.01 | 0.01 | 0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.47 | 0.67 | 0.19 | -1.35 | -2.96 | 0.67 | 0.19 |
| 2023 | 0.40 | 0.43 | -0.09 | 1.05 | -0.82 | 0.43 | -0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.56

- Top 1% of name-days: -29% of the gross P&L (12% of the absolute contributions); top 10 names: 94%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.70% against 0.99%).
- Against the market: long side -0.44% a year (Sharpe -0.42), short side 1.46% (Sharpe 1.19; positive = its names lagged the market); long share -43%. Raw: long 0.44%, short 0.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.16% | 0.15 | 0.35 |
| mid | 97% | 0.96% | 1.08 | 0.34 |
| high | -13% | -0.13% | -0.15 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOTV@2021-02-01 | FRGE | 0.355% | 35.9% | 64 |
| CVNA@2017-04-28 | CVNA | 0.283% | 28.7% | 481 |
| RXDX@2021-03-12 |  | 0.158% | 16.0% | 187 |
| NAKD@2015-12-18 | CENN | 0.140% | 14.1% | 20 |
| RETA@2016-05-26 |  | 0.127% | 12.9% | 439 |
| CYTK@2004-04-29 | CYTK | -0.118% | -12.0% | 501 |
| FRC@2010-12-09 |  | -0.113% | -11.5% | 333 |
| MSTR@2004-01-02 | MSTR | -0.110% | -11.2% | 501 |
| ARQT@2020-01-31 | ARQT | 0.106% | 10.8% | 251 |
| PSAC@2020-09-02 | FFIE | 0.106% | 10.7% | 20 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00178 | 165.7% | 0.2947% | 15.0% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00248 | 82.0% | -0.2035% | -10.4% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00065 | 268.1% | 0.1741% | 8.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00087 | 198.9% | 0.1722% | 8.8% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00193 | 82.5% | -0.1595% | -8.1% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00135 | 109.2% | 0.1470% | 7.5% |  |
| 2022-06-06 | MOTV@2021-02-01 | FRGE | -0.00533 | -25.8% | 0.1375% | 7.0% |  |
| 2022-06-09 | MOTV@2021-02-01 | FRGE | -0.00528 | -25.2% | 0.1331% | 6.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00097 | 135.8% | 0.1321% | 6.7% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | 0.00178 | 69.3% | 0.1231% | 6.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.27

- Top 1% of name-days: 73% of the gross P&L (11% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.39% against -0.44%).
- Against the market: long side -0.57% a year (Sharpe -0.61), short side 0.14% (Sharpe 0.12; positive = its names lagged the market); long share 131%. Raw: long 0.35%, short -0.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | -0.15% | -0.14 | 0.34 |
| mid | -71% | 0.31% | 0.33 | 0.34 |
| high | 135% | -0.59% | -0.71 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.212% | -48.8% | 481 |
| SNTA@2007-02-06 | MDGL | -0.148% | 34.0% | 501 |
| MOTV@2021-02-01 | FRGE | 0.140% | -32.1% | 64 |
| MSTR@2004-01-02 | MSTR | -0.138% | 31.8% | 501 |
| ARQT@2020-01-31 | ARQT | 0.110% | -25.2% | 251 |
| PRVB@2018-07-24 |  | -0.109% | 25.1% | 81 |
| SNAP@2017-03-02 | SNAP | -0.101% | 23.1% | 501 |
| MARA@2014-07-28 | MARA | -0.094% | 21.6% | 481 |
| NAKD@2015-12-18 | CENN | 0.089% | -20.5% | 20 |
| FIGS@2021-05-27 | FIGS | 0.089% | -20.5% | 397 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00125 | 268.1% | -0.3346% | 38.7% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00092 | 259.7% | -0.2391% | 27.6% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00087 | 109.2% | 0.0952% | -11.0% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00112 | -83.1% | 0.0933% | -10.8% | yes |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00113 | -80.4% | 0.0907% | -10.5% | yes |
| 2022-02-28 | YNDX@2011-05-24 |  | -0.00155 | -55.0% | 0.0851% | -9.8% |  |
| 2023-09-27 | PSAC@2020-09-02 | FFIE | -0.00165 | -44.3% | 0.0731% | -8.4% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00079 | 92.9% | -0.0731% | 8.4% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00085 | 82.5% | -0.0705% | 8.1% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00085 | 82.8% | -0.0701% | 8.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.10 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **1,324**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
