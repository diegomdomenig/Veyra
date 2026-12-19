# r2_an35_pt_breadth__xmom

As main with the own 42-session return and the 12-1 month return (sessions t-252 .. t-22) regressed out together per session over the live names.

Family AN, catalogue idea AN35; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.24** |
| Sharpe, gross, unsmoothed | -0.93 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.46 / -1.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.42 / -0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -183% / 13% / -93% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.16 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.54 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -1.24% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.99% / 0.40% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.24 | 0.12 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.93 | -0.76 |
| residual Sharpe after momentum and reversal | -0.46 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | -0.42 | -0.00 |
| rank IC x 100 | -0.03 | 0.02 |
| IC t-stat | -0.16 | 0.07 |
| P&L t-stat, gross, unsmoothed | -1.20 | -0.99 |
| Sharpe, gross, best-net half-life | -0.24 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.24 | **-0.46** | 0.25 | 0.05 | 0.30 |
| unsmoothed (h0) | -0.93 | -1.24 | 0.20 | 0.08 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | 0.01 | 0.32 | 0.13 | -0.02 | -0.10 | 0.46 | -0.02 | 0.08 | 0.08 | -0.30 | -0.25 | -0.33 | -0.19 | 0.27 | 0.49 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.94 | -0.93 | -3.97% | 1.82% | 14.5% |
| 2 | -1.78 | -1.14 | -3.62% | 1.06% | 8.4% |
| 5 | -1.69 | -1.16 | -3.43% | 0.83% | 6.6% |
| 10 | -1.57 | -1.12 | -3.23% | 0.68% | 5.4% |
| 20 | -1.31 | -0.94 | -2.82% | 0.56% | 4.4% |
| 40 | -0.87 | -0.56 | -1.99% | 0.47% | 3.7% |
| 60 | -0.54 | -0.24 | -1.24% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.00 | 0.02 | 0.06 | 0.05 | 0.05 | 0.02 | 0.01 | 0.05 | 0.08 | 0.01 | 0.02 | 0.03 | -0.01 | 0.04 | 0.06 | 0.02 | 0.01 | 0.00 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.03 | -0.26 | -0.54 | -0.84 | -1.75 | -0.26 | -0.54 |
| 2023 | -0.10 | -0.22 | -0.54 | -1.06 | -2.21 | -0.22 | -0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.24

- Top 1% of name-days: -183% of the gross P&L (13% of the absolute contributions); top 10 names: -93%.
- Returns clipped at ±30%: gross Sharpe -0.42 (return a year -0.95% against -0.56%).
- Against the market: long side -0.99% a year (Sharpe -0.60), short side 0.40% (Sharpe 0.33; positive = its names lagged the market); long share 168%. Raw: long -0.07%, short -0.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | -0.08% | -0.07 | 0.24 |
| mid | 6% | -0.03% | -0.03 | 0.33 |
| high | 79% | -0.44% | -0.26 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.211% | -38.0% | 481 |
| RXDX@2021-03-12 |  | 0.193% | -34.8% | 187 |
| IMGN@2004-01-02 | IMGN | 0.183% | -32.9% | 210 |
| RETA@2016-05-26 |  | 0.181% | -32.5% | 439 |
| NVAX@2004-01-02 | NVAX | -0.156% | 28.2% | 501 |
| UPST@2020-12-16 | UPST | 0.126% | -22.7% | 501 |
| SI@2019-11-07 | SI | -0.111% | 20.0% | 314 |
| HYFM@2020-12-10 | HYFM | -0.105% | 18.9% | 125 |
| CDLX@2018-02-09 | CDLX | -0.104% | 18.7% | 265 |
| W@2014-10-02 | W | 0.101% | -18.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00257 | 165.7% | 0.4265% | -38.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00229 | 135.8% | 0.3111% | -28.2% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00118 | 198.9% | 0.2338% | -21.2% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00205 | 82.0% | -0.1682% | 15.2% |  |
| 2023-07-20 | GFAI@2021-09-29 | GFAI | 0.00292 | 57.5% | 0.1680% | -15.2% |  |
| 2023-03-24 | SI@2019-11-07 | SI | 0.00196 | 52.2% | 0.1025% | -9.3% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.00177 | -57.7% | -0.1021% | 9.3% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | 0.00179 | 56.0% | 0.1005% | -9.1% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00118 | 81.7% | 0.0964% | -8.7% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | -0.00160 | 58.8% | -0.0940% | 8.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.93

- Top 1% of name-days: -63% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe -0.88 (return a year -1.77% against -1.90%).
- Against the market: long side -1.17% a year (Sharpe -0.77), short side -0.74% (Sharpe -0.60; positive = its names lagged the market); long share 61%. Raw: long -0.24%, short -1.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | -0.58% | -0.59 | 0.21 |
| mid | -1% | 0.02% | 0.02 | 0.33 |
| high | 71% | -1.34% | -0.92 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | -0.201% | 10.6% | 321 |
| RETA@2016-05-26 |  | 0.178% | -9.4% | 393 |
| SI@2019-11-07 | SI | -0.167% | 8.8% | 313 |
| UPST@2020-12-16 | UPST | 0.137% | -7.2% | 493 |
| ENPH@2012-03-30 | ENPH | 0.116% | -6.1% | 501 |
| APPY@2007-08-28 | RIOT | -0.110% | 5.8% | 387 |
| HYFM@2020-12-10 | HYFM | -0.107% | 5.6% | 110 |
| LYFT@2019-03-29 | LYFT | 0.106% | -5.6% | 501 |
| VTYX@2021-10-21 | VTYX | -0.105% | 5.5% | 230 |
| FB@2012-05-18 | META | 0.100% | -5.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00130 | 198.9% | 0.2586% | -6.8% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00110 | 165.7% | 0.1818% | -4.8% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | 0.00211 | 69.4% | 0.1467% | -3.9% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00174 | 81.7% | 0.1426% | -3.8% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00120 | 118.4% | -0.1421% | 3.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00090 | 135.8% | -0.1228% | 3.3% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00146 | -80.6% | -0.1179% | 3.1% | yes |
| 2023-08-28 | HE@2004-01-02 | HE | 0.00256 | 44.6% | 0.1140% | -3.0% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00121 | 92.9% | 0.1124% | -3.0% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00111 | 82.0% | -0.0907% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.52 | -0.19 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **7,302**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
