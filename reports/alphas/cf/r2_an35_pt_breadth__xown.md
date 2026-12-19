# r2_an35_pt_breadth__xown

As main with the stock's own 42-session log return through t-1 regressed out per session over the live names (the doubt test: the chase removed).

Family AN, catalogue idea AN35; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.00** |
| Sharpe, gross, unsmoothed | -0.62 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.36 / -1.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.17 / -0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 890% / 12% / -6551% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 0.55 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.59% / 0.55% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.00 | 0.17 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.62 | -0.26 |
| residual Sharpe after momentum and reversal | -0.36 | -0.28 |
| Sharpe, gross, returns clipped at ±30% | -0.17 | 0.08 |
| rank IC x 100 | 0.14 | 0.35 |
| IC t-stat | 0.55 | 1.04 |
| P&L t-stat, gross, unsmoothed | -0.86 | -0.36 |
| Sharpe, gross, best-net half-life | -0.00 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.00 | **-0.36** | 0.49 | 0.07 | 0.66 |
| unsmoothed (h0) | -0.62 | -1.37 | 0.43 | 0.14 | 0.62 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.09 | 0.23 | 0.10 | -0.06 | -0.15 | 0.76 | 0.01 | 0.14 | 0.15 | -0.25 | -0.19 | -0.12 | -0.13 | 0.29 | 0.72 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.36 | -0.62 | -3.83% | 1.83% | 14.5% |
| 2 | -1.22 | -0.75 | -3.37% | 1.05% | 8.3% |
| 5 | -1.08 | -0.69 | -2.95% | 0.81% | 6.5% |
| 10 | -0.88 | -0.55 | -2.44% | 0.66% | 5.3% |
| 20 | -0.65 | -0.37 | -1.86% | 0.54% | 4.3% |
| 40 | -0.40 | -0.17 | -1.22% | 0.46% | 3.6% |
| 60 | -0.22 | -0.00 | -0.69% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.16 | 0.16 | 0.23 | 0.23 | 0.25 | 0.24 | 0.22 | 0.28 | 0.29 | 0.26 | 0.25 | 0.26 | 0.22 | 0.27 | 0.29 | 0.22 | 0.24 | 0.21 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.21 | 0.11 | -0.10 | -0.35 | -1.06 | 0.11 | -0.10 |
| 2023 | 0.07 | -0.14 | -0.37 | -0.94 | -1.72 | -0.14 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.00

- Top 1% of name-days: 890% of the gross P&L (12% of the absolute contributions); top 10 names: -6551%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.50% against -0.01%).
- Against the market: long side -0.59% a year (Sharpe -0.29), short side 0.55% (Sharpe 0.34; positive = its names lagged the market); long share 1376%. Raw: long 0.34%, short -0.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 325% | -0.03% | -0.04 | 0.23 |
| mid | -4763% | 0.51% | 0.41 | 0.33 |
| high | 4538% | -0.49% | -0.25 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RXDX@2021-03-12 |  | 0.251% | -2344.3% | 187 |
| IMGN@2004-01-02 | IMGN | 0.218% | -2034.0% | 210 |
| CVNA@2017-04-28 | CVNA | 0.146% | -1361.2% | 481 |
| RETA@2016-05-26 |  | 0.138% | -1287.5% | 439 |
| SI@2019-11-07 | SI | -0.128% | 1196.7% | 314 |
| PTAC@2020-01-13 | PRCH | -0.128% | 1194.8% | 83 |
| COIN@2021-04-14 | COIN | 0.105% | -981.2% | 438 |
| TDOC@2015-07-01 | TDOC | 0.101% | -942.4% | 501 |
| NVAX@2004-01-02 | NVAX | -0.099% | 927.1% | 501 |
| HSAC@2019-06-21 | IMVT | 0.098% | -919.0% | 249 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00287 | 165.7% | 0.4752% | -2232.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00224 | 135.8% | 0.3048% | -1432.0% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00153 | 97.0% | 0.1485% | -697.7% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00056 | 259.7% | 0.1466% | -688.7% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00074 | 198.9% | 0.1463% | -687.4% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00112 | 118.4% | -0.1331% | 625.2% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00159 | 82.0% | -0.1300% | 610.7% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00142 | 82.8% | 0.1174% | -551.6% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00162 | 68.4% | 0.1109% | -521.0% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00152 | 66.3% | 0.1006% | -472.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.62

- Top 1% of name-days: -24% of the gross P&L (11% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe -0.65 (return a year -1.80% against -1.75%).
- Against the market: long side -1.03% a year (Sharpe -0.57), short side -0.73% (Sharpe -0.46; positive = its names lagged the market); long share 59%. Raw: long -0.11%, short -1.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | -0.54% | -0.62 | 0.21 |
| mid | -20% | 0.36% | 0.28 | 0.33 |
| high | 90% | -1.57% | -0.92 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.231% | -13.2% | 393 |
| FRC@2010-12-09 |  | -0.199% | 11.4% | 321 |
| SI@2019-11-07 | SI | -0.160% | 9.1% | 313 |
| RXDX@2021-03-12 |  | 0.146% | -8.3% | 187 |
| TMDX@2019-05-02 | TMDX | 0.130% | -7.4% | 478 |
| MSTR@2004-01-02 | MSTR | 0.109% | -6.2% | 310 |
| SHLS@2021-01-27 | SHLS | 0.103% | -5.9% | 477 |
| PTAC@2020-01-13 | PRCH | -0.103% | 5.9% | 83 |
| UPST@2020-12-16 | UPST | 0.102% | -5.8% | 493 |
| ENPH@2012-03-30 | ENPH | 0.100% | -5.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00158 | 198.9% | 0.3139% | -9.0% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00174 | 165.7% | 0.2881% | -8.3% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00162 | 118.4% | -0.1918% | 5.5% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00117 | 135.8% | -0.1587% | 4.6% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | 0.00220 | 69.4% | 0.1529% | -4.4% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00177 | 81.7% | 0.1447% | -4.2% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00135 | 99.7% | -0.1345% | 3.9% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00151 | -80.6% | -0.1218% | 3.5% | yes |
| 2023-08-28 | HE@2004-01-02 | HE | 0.00262 | 44.6% | 0.1170% | -3.4% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | 0.00167 | -59.6% | -0.0994% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.08 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **7,274**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
