# r2_an35_pt_breadth__e_xown

As xown with each item's signed direction e (rating change, else pt_dir).

Family AN, catalogue idea AN35; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.02** |
| Sharpe, gross, unsmoothed | -0.66 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.37 / -1.33 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.17 / -0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 791% / 12% / -1262% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 0.79 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 0.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.52% / 0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.02 | 0.18 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.66 | -0.31 |
| residual Sharpe after momentum and reversal | -0.37 | -0.26 |
| Sharpe, gross, returns clipped at ±30% | -0.17 | 0.10 |
| rank IC x 100 | 0.18 | 0.41 |
| IC t-stat | 0.79 | 1.29 |
| P&L t-stat, gross, unsmoothed | -0.91 | -0.42 |
| Sharpe, gross, best-net half-life | -0.02 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.71 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.02 | **-0.37** | 0.45 | 0.07 | 0.62 |
| unsmoothed (h0) | -0.66 | -1.33 | 0.39 | 0.13 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.05 | 0.25 | 0.11 | -0.06 | -0.16 | 0.73 | -0.01 | 0.15 | 0.14 | -0.27 | -0.20 | -0.15 | -0.13 | 0.30 | 0.71 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.43 | -0.66 | -3.79% | 1.79% | 14.2% |
| 2 | -1.29 | -0.80 | -3.37% | 1.04% | 8.2% |
| 5 | -1.18 | -0.78 | -3.06% | 0.80% | 6.4% |
| 10 | -0.99 | -0.64 | -2.58% | 0.66% | 5.2% |
| 20 | -0.73 | -0.44 | -1.99% | 0.54% | 4.3% |
| 40 | -0.45 | -0.21 | -1.30% | 0.46% | 3.6% |
| 60 | -0.26 | -0.02 | -0.75% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.20 | 0.20 | 0.24 | 0.25 | 0.25 | 0.21 | 0.18 | 0.21 | 0.23 | 0.21 | 0.22 | 0.19 | 0.14 | 0.21 | 0.24 | 0.17 | 0.20 | 0.17 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.28 | 0.20 | -0.03 | -0.20 | -0.95 | 0.20 | -0.03 |
| 2023 | 0.09 | -0.28 | -0.52 | -1.17 | -1.96 | -0.28 | -0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.02

- Top 1% of name-days: 791% of the gross P&L (12% of the absolute contributions); top 10 names: -1262%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.49% against -0.07%).
- Against the market: long side -0.52% a year (Sharpe -0.27), short side 0.37% (Sharpe 0.25; positive = its names lagged the market); long share 345%. Raw: long 0.42%, short -0.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -62% | 0.05% | 0.05 | 0.23 |
| mid | -257% | 0.19% | 0.15 | 0.33 |
| high | 419% | -0.30% | -0.17 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RXDX@2021-03-12 |  | 0.247% | -340.4% | 187 |
| IMGN@2004-01-02 | IMGN | 0.211% | -289.9% | 210 |
| CVNA@2017-04-28 | CVNA | 0.130% | -179.2% | 481 |
| RETA@2016-05-26 |  | 0.129% | -177.8% | 439 |
| SI@2019-11-07 | SI | -0.123% | 169.7% | 314 |
| SGFY@2021-02-11 |  | 0.122% | -167.4% | 231 |
| PTAC@2020-01-13 | PRCH | -0.105% | 145.0% | 83 |
| HSAC@2019-06-21 | IMVT | 0.102% | -141.0% | 249 |
| W@2014-10-02 | W | 0.102% | -140.8% | 501 |
| GSAH@2018-07-30 | VRT | 0.102% | -140.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00283 | 165.7% | 0.4683% | -324.4% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00219 | 135.8% | 0.2970% | -205.7% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00156 | 97.0% | 0.1513% | -104.8% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00123 | 118.4% | -0.1452% | 100.6% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00069 | 198.9% | 0.1374% | -95.2% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00053 | 259.7% | 0.1365% | -94.6% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00165 | 82.0% | -0.1350% | 93.5% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00138 | 82.8% | 0.1143% | -79.2% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00142 | 68.4% | 0.0972% | -67.3% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00145 | 66.3% | 0.0962% | -66.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.66

- Top 1% of name-days: -11% of the gross P&L (11% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe -0.65 (return a year -1.70% against -1.75%).
- Against the market: long side -0.99% a year (Sharpe -0.57), short side -0.80% (Sharpe -0.55; positive = its names lagged the market); long share 55%. Raw: long -0.05%, short -1.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | -0.33% | -0.40 | 0.22 |
| mid | -10% | 0.17% | 0.14 | 0.34 |
| high | 91% | -1.59% | -1.01 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.221% | -12.6% | 393 |
| FRC@2010-12-09 |  | -0.200% | 11.4% | 321 |
| RXDX@2021-03-12 |  | 0.145% | -8.3% | 187 |
| SI@2019-11-07 | SI | -0.132% | 7.5% | 313 |
| TMDX@2019-05-02 | TMDX | 0.122% | -7.0% | 478 |
| MSTR@2004-01-02 | MSTR | 0.102% | -5.8% | 310 |
| ENPH@2012-03-30 | ENPH | 0.100% | -5.7% | 501 |
| FIVN@2014-04-04 | FIVN | -0.092% | 5.3% | 501 |
| VTYX@2021-10-21 | VTYX | -0.091% | 5.2% | 230 |
| FB@2012-05-18 | META | 0.089% | -5.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00153 | 198.9% | 0.3038% | -8.7% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00175 | 165.7% | 0.2902% | -8.3% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00163 | 118.4% | -0.1925% | 5.5% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00181 | 81.7% | 0.1480% | -4.3% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00108 | 135.8% | -0.1468% | 4.2% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00127 | 99.7% | -0.1268% | 3.6% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00149 | -80.6% | -0.1203% | 3.5% | yes |
| 2023-08-28 | HE@2004-01-02 | HE | 0.00254 | 44.6% | 0.1133% | -3.3% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | 0.00168 | -59.6% | -0.0999% | 2.9% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00102 | 92.9% | 0.0944% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.03 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **7,288**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
