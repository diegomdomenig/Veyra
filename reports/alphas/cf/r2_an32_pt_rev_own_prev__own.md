# r2_an32_pt_rev_own_prev__own

As main minus the stock's own 42-session log return through t-1 (the old idea's form: the revision beyond the price move).

Family AN, catalogue idea AN32; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.53 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 18% / -27% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 0.57 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.95% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.60% / 2.23% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.60 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.04 | 0.34 |
| residual Sharpe after momentum and reversal | 0.53 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.56 |
| rank IC x 100 | 0.12 | 0.30 |
| IC t-stat | 0.57 | 0.93 |
| P&L t-stat, gross, unsmoothed | 0.05 | 0.47 |
| Sharpe, gross, best-net half-life | 0.59 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.59 | **0.53** | 0.10 | 0.18 | 0.08 |
| unsmoothed (h0) | 0.04 | -0.19 | 0.27 | 0.49 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.29 | 0.12 | -0.01 | -0.05 | 0.18 | 0.17 | -0.17 | 0.15 | -0.21 | -0.06 | -0.03 | -0.13 | -0.04 | 0.28 | 0.26 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | 0.04 | -3.01% | 2.90% | 23.0% |
| 2 | -0.70 | -0.20 | -2.39% | 1.46% | 11.6% |
| 5 | -0.60 | -0.20 | -1.99% | 1.07% | 8.5% |
| 10 | -0.39 | -0.05 | -1.26% | 0.86% | 6.8% |
| 20 | -0.14 | 0.15 | -0.46% | 0.70% | 5.6% |
| 40 | 0.06 | 0.34 | 0.19% | 0.60% | 4.7% |
| 60 | 0.32 | 0.59 | 0.95% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.10 | 0.06 | 0.12 | 0.12 | 0.14 | 0.10 | 0.19 | 0.17 | 0.15 | 0.03 | 0.01 | 0.01 | -0.01 | 0.06 | 0.04 | -0.04 | -0.04 | 0.01 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.11 | 1.10 | 0.83 | 0.54 | -0.24 | 1.10 | 0.83 |
| 2023 | 0.13 | 0.04 | -0.23 | -0.60 | -1.59 | 0.04 | -0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.59

- Top 1% of name-days: 25% of the gross P&L (18% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.50% against 1.76%).
- Against the market: long side -0.60% a year (Sharpe -0.16), short side 2.23% (Sharpe 0.72; positive = its names lagged the market); long share -37%. Raw: long 0.34%, short 1.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.21% | 0.14 | 0.29 |
| mid | 26% | 0.46% | 0.29 | 0.37 |
| high | 62% | 1.08% | 0.63 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RXDX@2021-03-12 |  | 0.377% | 21.5% | 187 |
| IMGN@2004-01-02 | IMGN | 0.264% | 15.1% | 200 |
| AFRM@2021-01-13 | AFRM | -0.228% | -13.0% | 500 |
| SMCI@2007-03-29 | SMCI | -0.203% | -11.6% | 322 |
| CUTR@2004-03-31 | CUTR | -0.183% | -10.4% | 461 |
| CDLX@2018-02-09 | CDLX | -0.179% | -10.2% | 265 |
| ACCD@2020-07-02 | ACCD | 0.173% | 9.9% | 501 |
| APP@2021-04-15 | APP | -0.166% | -9.4% | 438 |
| SI@2019-11-07 | SI | -0.164% | -9.3% | 314 |
| YNDX@2011-05-24 |  | -0.160% | -9.1% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00391 | 165.7% | 0.6477% | 18.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00240 | 135.8% | 0.3262% | 9.3% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00117 | 259.7% | 0.3048% | 8.7% |  |
| 2022-03-09 | BMBL@2021-02-11 | BMBL | -0.00543 | 41.9% | -0.2275% | -6.5% |  |
| 2022-11-02 | CDLX@2018-02-09 | CDLX | 0.00400 | -53.4% | -0.2136% | -6.1% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00240 | 82.8% | 0.1990% | 5.7% |  |
| 2023-03-24 | SI@2019-11-07 | SI | 0.00338 | 52.2% | 0.1765% | 5.1% |  |
| 2022-03-02 | KPTI@2013-11-06 | KPTI | -0.00430 | -39.7% | 0.1709% | 4.9% |  |
| 2023-11-10 | TMCI@2021-04-23 | TMCI | 0.00443 | -37.9% | -0.1681% | -4.8% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00202 | 82.0% | -0.1654% | -4.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: -738% of the gross P&L (15% of the absolute contributions); top 10 names: -595%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.55% against 0.14%).
- Against the market: long side -0.27% a year (Sharpe -0.07), short side 0.37% (Sharpe 0.10; positive = its names lagged the market); long share -265%. Raw: long 0.67%, short -0.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1151% | -1.65% | -1.10 | 0.26 |
| mid | 1071% | 1.53% | 0.90 | 0.36 |
| high | 181% | 0.26% | 0.11 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | -0.439% | -307.0% | 310 |
| CVNA@2017-04-28 | CVNA | -0.267% | -186.9% | 481 |
| SI@2019-11-07 | SI | -0.264% | -184.9% | 283 |
| IMGN@2004-01-02 | IMGN | -0.232% | -162.5% | 200 |
| SHLS@2021-01-27 | SHLS | 0.197% | 137.5% | 476 |
| TGTX@2013-05-30 | TGTX | -0.188% | -131.9% | 303 |
| NVAX@2004-01-02 | NVAX | -0.181% | -126.6% | 288 |
| MRVI@2020-11-20 | MRVI | 0.180% | 125.7% | 381 |
| CDNA@2014-07-17 | CDNA | 0.173% | 121.0% | 329 |
| TDOC@2015-07-01 | TDOC | 0.172% | 120.5% | 483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00293 | 135.8% | -0.3982% | -140.1% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00177 | 198.9% | 0.3519% | 123.8% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00244 | 99.7% | -0.2427% | -85.4% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00263 | -80.6% | -0.2121% | -74.7% | yes |
| 2023-04-25 | FRC@2010-12-09 | FRC | 0.00409 | -49.4% | -0.2017% | -71.0% |  |
| 2022-02-25 | CARG@2017-10-12 | CARG | 0.00434 | 44.0% | 0.1908% | 67.1% |  |
| 2023-08-01 | TGTX@2013-05-30 | TGTX | 0.00368 | -49.3% | -0.1814% | -63.8% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00066 | 259.7% | 0.1719% | 60.5% |  |
| 2023-03-09 | SI@2019-11-07 | SI | 0.00404 | -42.2% | -0.1705% | -60.0% |  |
| 2023-04-28 | FRC@2010-12-09 | FRC | 0.00389 | -43.3% | -0.1683% | -59.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.02 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **7,106**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
