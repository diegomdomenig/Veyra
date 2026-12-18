# r2_ps62_weekly_lag_cont__perp_top

__perp within the more liquid half.

Family PS, catalogue idea PS62; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.20** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.17 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.27 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 16% / 15% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.06 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.14 |
| Sharpe, net, traded one session later | -2.02 |
| Sharpe, net of the cost model ($100M) | -4.07 |
| annual return, net of 5 bps | -4.25% |
| daily turnover | 34.9% |
| cost-model cost a year | 8.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.40% / 0.77% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | -0.13 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.06 | -0.43 |
| residual Sharpe after momentum and reversal | 0.17 | -0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | -0.08 |
| rank IC x 100 | 0.01 | -0.17 |
| IC t-stat | 0.06 | -0.49 |
| P&L t-stat, gross, unsmoothed | -0.09 | -0.56 |
| Sharpe, gross, best-net half-life | 0.20 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.14 | -1.91 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.20 | **0.17** | -0.04 | 0.17 | 0.14 |
| unsmoothed (h0) | -0.06 | -0.05 | -0.03 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.28 | 0.04 | -0.01 | -0.01 | 0.18 | -0.10 | -0.27 | 0.13 | -0.20 | 0.05 | 0.16 | 0.07 | 0.06 | 0.17 | 0.23 | -2.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.55 | -0.06 | -19.62% | 19.21% | 152.4% |
| 2 | -7.02 | -0.65 | -18.22% | 16.29% | 129.3% |
| 5 | -6.13 | -0.78 | -15.44% | 13.23% | 105.0% |
| 10 | -5.18 | -0.72 | -12.13% | 10.18% | 80.8% |
| 20 | -4.02 | -0.47 | -8.68% | 7.42% | 58.9% |
| 40 | -2.84 | -0.10 | -5.78% | 5.32% | 42.2% |
| 60 | -2.14 | 0.20 | -4.25% | 4.39% | 34.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.05 | -0.50 | 0.02 | 0.31 | 0.13 | -0.17 | -0.33 | 0.05 | 0.12 | 0.12 | -0.13 | -0.15 | -0.07 | 0.21 | 0.06 | -0.34 | 0.06 | -0.14 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.42 | -0.45 | -2.77 | -1.80 | -8.29 | -0.45 | -2.77 |
| 2023 | 0.45 | 0.92 | -1.44 | 2.46 | -6.92 | 0.92 | -1.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.20

- Top 1% of name-days: 81% of the gross P&L (16% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.53% against 0.39%).
- Against the market: long side -0.40% a year (Sharpe -0.20), short side 0.77% (Sharpe 0.40; positive = its names lagged the market); long share -107%. Raw: long 0.51%, short -0.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -31% | -0.12% | -0.50 | 0.02 |
| mid | -140% | -0.54% | -0.38 | 0.37 |
| high | 271% | 1.05% | 0.68 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INDO@2019-12-19 | INDO | 0.219% | 56.3% | 168 |
| NVAX@2004-01-02 | NVAX | 0.209% | 53.7% | 501 |
| VSCO@2021-08-03 | VSCO | -0.187% | -48.0% | 355 |
| OSH@2020-08-06 |  | -0.181% | -46.5% | 355 |
| SIGA@2004-01-02 | SIGA | -0.175% | -44.9% | 273 |
| MPET@2004-01-02 | TELL | 0.168% | 43.2% | 19 |
| OPHT@2013-09-25 |  | -0.164% | -42.1% | 225 |
| BBBY@2004-01-02 | BBBY | 0.162% | 41.7% | 190 |
| GOEV@2020-12-22 | GOEV | 0.153% | 39.2% | 81 |
| SI@2019-11-07 | SI | -0.148% | -38.1% | 314 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-03 | VSCO@2021-08-03 | VSCO | -0.02651 | 8.9% | -0.2371% | -30.6% |  |
| 2022-03-03 | RBLX@2021-03-10 | RBLX | -0.03570 | -6.6% | 0.2365% | 30.6% |  |
| 2022-05-09 | INDO@2019-12-19 | INDO | -0.00850 | -22.7% | 0.1932% | 25.0% |  |
| 2022-01-05 | GOEV@2020-12-22 | GOEV | -0.03210 | -5.9% | 0.1905% | 24.6% |  |
| 2022-06-09 | MQ@2021-06-09 | MQ | -0.01318 | -13.9% | 0.1838% | 23.8% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | -0.00258 | 69.7% | -0.1798% | -23.2% |  |
| 2022-05-18 | IPI@2008-04-22 | IPI | 0.01316 | -13.6% | -0.1788% | -23.1% |  |
| 2022-08-04 | LCID@2021-07-26 | LCID | 0.01821 | -9.7% | -0.1772% | -22.9% |  |
| 2022-03-16 | CPNG@2021-03-11 | CPNG | 0.00960 | 17.1% | 0.1640% | 21.2% |  |
| 2022-05-16 | INDO@2019-12-19 | INDO | -0.00604 | 27.1% | -0.1636% | -21.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 226% of the gross P&L (10% of the absolute contributions); top 10 names: 102%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.09% against -0.16%).
- Against the market: long side 0.45% a year (Sharpe 0.22), short side -0.57% (Sharpe -0.29; positive = its names lagged the market); long share -383%. Raw: long 1.36%, short -1.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | -0.00% | -0.71 | 0.00 |
| mid | 299% | -0.48% | -0.39 | 0.34 |
| high | -200% | 0.32% | 0.17 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.234% | -146.5% | 480 |
| MARA@2014-07-28 | MARA | -0.215% | 134.4% | 480 |
| UPST@2020-12-16 | UPST | 0.172% | -107.8% | 501 |
| SI@2019-11-07 | SI | 0.172% | -107.7% | 314 |
| AFRM@2021-01-13 | AFRM | 0.159% | -99.3% | 499 |
| MSTR@2004-01-02 | MSTR | -0.148% | 92.5% | 501 |
| Z@2011-07-20 | Z | -0.146% | 91.2% | 501 |
| APPY@2007-08-28 | RIOT | -0.137% | 85.6% | 419 |
| GH@2018-10-04 | GH | -0.130% | 81.3% | 501 |
| SQ@2015-11-19 | SQ | -0.126% | 78.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00255 | 68.4% | -0.1746% | 55.0% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | -0.00216 | 69.7% | -0.1507% | 47.5% |  |
| 2023-03-24 | SI@2019-11-07 | SI | 0.00275 | 52.2% | 0.1435% | -45.2% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | 0.00222 | -61.8% | -0.1373% | 43.2% |  |
| 2023-03-09 | SI@2019-11-07 | SI | -0.00294 | -42.2% | 0.1239% | -39.0% |  |
| 2022-02-28 | YNDX@2011-05-24 |  | -0.00224 | -55.0% | 0.1235% | -38.9% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00143 | 82.5% | -0.1178% | 37.1% |  |
| 2022-12-08 | CVNA@2017-04-28 | CVNA | 0.00392 | 29.5% | 0.1156% | -36.4% |  |
| 2023-08-01 | TGTX@2013-05-30 | TGTX | -0.00234 | -49.3% | 0.1152% | -36.3% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | 0.00213 | 53.7% | 0.1145% | -36.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -5.51 | -0.06 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **5,258**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
