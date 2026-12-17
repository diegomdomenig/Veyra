# r2_pr3_ivol_term_structure__har

Minus ln iv_21 above its pooled HAR forecast made 21 sessions earlier.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.02** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.04 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.77 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 14% / 4% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 1.57 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 1.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.61 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 1.17% |
| daily turnover | 5.6% |
| cost-model cost a year | 1.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / 1.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.11.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.57 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.06 | -0.32 |
| residual Sharpe after momentum and reversal | 1.04 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.55 |
| rank IC x 100 | 0.28 | 0.49 |
| IC t-stat | 1.57 | 1.84 |
| P&L t-stat, gross, unsmoothed | -0.07 | -0.42 |
| Sharpe, gross, best-net half-life | 1.02 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.93 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.02 | **1.04** | -0.03 | 0.01 | 0.01 |
| unsmoothed (h0) | -0.06 | -0.03 | -0.04 | 0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.04 | 0.18 | 0.08 | 0.09 | 0.19 | -0.06 | -0.07 | 0.04 | -0.31 | -0.17 | -0.33 | -0.18 | -0.38 | 0.09 | 0.28 | 1.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.17 | -0.06 | -3.46% | 3.12% | 24.8% |
| 2 | -1.32 | -0.06 | -2.14% | 1.79% | 14.2% |
| 5 | -0.83 | 0.19 | -1.34% | 1.39% | 11.0% |
| 10 | -0.37 | 0.50 | -0.60% | 1.14% | 9.1% |
| 20 | 0.08 | 0.78 | 0.14% | 0.94% | 7.4% |
| 40 | 0.41 | 0.94 | 0.79% | 0.78% | 6.2% |
| 60 | 0.56 | 1.02 | 1.17% | 0.71% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.20 | 0.26 | 0.22 | 0.19 | 0.20 | 0.18 | 0.18 | 0.22 | 0.28 | 0.29 | 0.33 | 0.31 | 0.36 | 0.30 | 0.28 | 0.25 | 0.20 | 0.16 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.03 | 0.60 | 0.20 | -1.59 | -3.59 | 0.60 | 0.20 |
| 2023 | 0.60 | 1.66 | 1.10 | 1.78 | -0.52 | 1.66 | 1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.02

- Top 1% of name-days: 54% of the gross P&L (14% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.53% against 2.13%).
- Against the market: long side 0.96% a year (Sharpe 0.52), short side 1.20% (Sharpe 1.05; positive = its names lagged the market); long share 45%. Raw: long 1.76%, short 0.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 1.07% | 0.78 | 0.35 |
| mid | 65% | 1.38% | 1.28 | 0.34 |
| high | -15% | -0.32% | -0.35 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.282% | 13.3% | 439 |
| BBIO@2019-06-27 | BBIO | 0.201% | 9.4% | 501 |
| GCP@2016-02-04 | AMV | -0.199% | -9.4% | 248 |
| NVCR@2015-10-02 | NVCR | -0.178% | -8.4% | 501 |
| RXDX@2021-03-12 |  | 0.173% | 8.1% | 76 |
| SIGA@2004-01-02 | SIGA | -0.170% | -8.0% | 274 |
| SNTA@2007-02-06 | MDGL | -0.170% | -8.0% | 501 |
| SI@2019-11-07 | SI | 0.141% | 6.6% | 314 |
| ARQT@2020-01-31 | ARQT | 0.139% | 6.5% | 140 |
| GDRX@2020-09-23 | GDRX | -0.130% | -6.1% | 163 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00502 | 69.7% | 0.3503% | 8.3% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00421 | 82.8% | 0.3484% | 8.2% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | 0.00256 | 95.5% | 0.2447% | 5.8% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00194 | 109.2% | 0.2115% | 5.0% |  |
| 2023-07-28 | RETA@2016-05-26 | RETA | 0.00352 | 54.0% | 0.1903% | 4.5% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00088 | 198.9% | 0.1749% | 4.1% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00057 | 268.1% | -0.1526% | -3.6% |  |
| 2023-11-21 | SVFC@2021-03-09 | SYM | 0.00374 | 40.2% | 0.1503% | 3.5% |  |
| 2023-09-07 | YEXT@2017-04-13 | YEXT | 0.00535 | -27.9% | -0.1491% | -3.5% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00109 | 135.8% | -0.1481% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 675% of the gross P&L (10% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.09% against -0.09%).
- Against the market: long side 0.45% a year (Sharpe 0.43), short side -0.54% (Sharpe -0.60; positive = its names lagged the market); long share -503%. Raw: long 1.28%, short -1.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 412% | -0.37% | -0.40 | 0.33 |
| mid | -951% | 0.86% | 1.00 | 0.33 |
| high | 639% | -0.58% | -0.69 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.193% | 212.4% | 501 |
| MSTR@2004-01-02 | MSTR | -0.113% | 124.6% | 501 |
| BAND@2017-11-10 | BAND | -0.105% | 115.5% | 501 |
| BE@2018-07-25 | BE | -0.100% | 109.9% | 501 |
| SI@2019-11-07 | SI | 0.095% | -105.1% | 314 |
| CVNA@2017-04-28 | CVNA | 0.089% | -98.0% | 481 |
| AKRO@2019-06-20 | AKRO | 0.088% | -97.0% | 180 |
| ACAD@2004-05-27 | ACAD | 0.082% | -90.5% | 501 |
| EBS@2006-11-15 | EBS | 0.077% | -84.5% | 419 |
| BBIO@2019-06-27 | BBIO | 0.076% | -83.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00097 | 268.1% | -0.2591% | 143.8% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00078 | 198.9% | -0.1558% | 86.5% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00099 | 124.8% | -0.1237% | 68.6% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00144 | 82.8% | 0.1195% | -66.3% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00086 | 135.8% | -0.1162% | 64.5% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00133 | 69.7% | 0.0931% | -51.7% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00097 | 87.5% | -0.0845% | 46.9% |  |
| 2022-06-27 | AXSM@2015-11-19 | AXSM | 0.00161 | 51.4% | 0.0828% | -46.0% |  |
| 2023-07-28 | RETA@2016-05-26 | RETA | 0.00146 | 54.0% | 0.0788% | -43.7% |  |
| 2022-11-04 | INCR@2014-11-07 | SYNH | 0.00163 | -46.2% | -0.0754% | 41.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.58 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **78**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
