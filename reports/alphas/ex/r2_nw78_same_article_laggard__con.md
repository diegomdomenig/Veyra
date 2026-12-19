# r2_nw78_same_article_laggard__con

As main on contracts-channel articles only (variant c).

Family NW, catalogue idea NW78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.62 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.59 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 115% / 49% / 67% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.34 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.53 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | 0.86% |
| daily turnover | 13.3% |
| cost-model cost a year | 7.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.57% / 1.19% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 39% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.57 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.17 | 0.25 |
| residual Sharpe after momentum and reversal | 0.62 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.60 |
| rank IC x 100 | -0.14 | 0.15 |
| IC t-stat | -0.34 | 0.56 |
| P&L t-stat, gross, unsmoothed | 0.53 | 0.77 |
| Sharpe, gross, best-net half-life | 0.45 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.31 |
| best-net half-life | 5 | 2 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.56 | **0.62** | 0.03 | -0.15 | 0.01 |
| unsmoothed (h0) | 0.17 | 0.12 | 0.01 | 0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.04 | 0.01 | -0.00 | 0.03 | -0.02 | 0.04 | 0.12 | 0.02 | 0.00 | -0.05 | -0.06 | -0.06 | -0.00 | -0.00 | 0.02 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | 0.17 | -2.94% | 3.65% | 29.0% |
| 2 | 0.14 | 0.56 | 0.92% | 2.67% | 21.2% |
| 5 | 0.14 | 0.45 | 0.86% | 1.68% | 13.3% |
| 10 | 0.07 | 0.33 | 0.32% | 1.03% | 8.2% |
| 20 | -0.04 | 0.21 | -0.15% | 0.63% | 5.0% |
| 40 | -0.01 | 0.23 | -0.03% | 0.46% | 3.6% |
| 60 | 0.05 | 0.28 | 0.14% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | 0.18 | 0.10 | -0.11 | -0.75 | -0.92 | -0.45 | 0.48 | 0.65 | 0.51 | -0.24 | -0.55 | -0.06 | -0.10 | 0.05 | 0.10 | -0.35 | -0.13 | -0.18 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | -0.88 | -1.51 | 0.13 | -1.15 | -0.16 | -0.71 |
| 2013 | -0.68 | 0.73 | -0.02 | -0.31 | -1.47 | 0.43 | -0.05 |
| 2014 | -1.77 | -0.22 | -0.95 | -0.75 | -1.62 | 0.28 | -0.28 |
| 2015 | -0.95 | -0.36 | -1.08 | -0.26 | -1.37 | 0.06 | -0.39 |
| 2016 | 0.90 | -0.26 | -0.88 | -0.10 | -0.96 | -0.36 | -0.75 |
| 2017 | -0.15 | 0.94 | 0.45 | 0.34 | -0.20 | -0.17 | -0.55 |
| 2018 | -0.19 | -0.11 | -0.52 | 0.72 | 0.10 | 1.70 | 1.37 |
| 2019 | -1.41 | 1.77 | 1.60 | -0.75 | -1.49 | 1.00 | 0.84 |
| 2020 | -0.06 | 1.19 | 0.96 | 1.22 | 0.81 | -0.03 | -0.22 |
| 2021 | 2.13 | 1.03 | 0.46 | 0.34 | -0.64 | 0.99 | 0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.56

- Top 1% of name-days: 115% of the gross P&L (49% of the absolute contributions); top 10 names: 67%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 3.91% against 3.76%).
- Against the market: long side 1.52% a year (Sharpe 0.31), short side 2.25% (Sharpe 0.41; positive = its names lagged the market); long share 40%. Raw: long 5.38%, short -1.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 2.45% | 0.59 | 0.16 |
| mid | -10% | -0.37% | -0.10 | 0.16 |
| high | 45% | 1.68% | 0.35 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COUP@2014-03-07 | QUOT | 0.987% | 26.2% | 1103 |
| CLVS@2011-11-16 | CLVS | 0.678% | 18.0% | 1291 |
| ACTG@2004-01-02 | ACTG | 0.530% | 14.1% | 754 |
| IDTI@2004-01-02 |  | -0.401% | -10.6% | 1277 |
| HSC@2004-01-02 | HSC | 0.377% | 10.0% | 1251 |
| TSRO@2012-06-28 |  | -0.372% | -9.9% | 995 |
| PCG@2004-01-02 | PCG | 0.352% | 9.4% | 1703 |
| HPQ@2004-01-02 | HPQ | 0.352% | 9.4% | 1703 |
| INFN@2007-06-07 | INFN | 0.329% | 8.7% | 1295 |
| HBI@2006-09-06 | HBI | -0.314% | -8.3% | 1703 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-07 | COUP@2014-03-07 | QUOT | -0.32858 | -28.4% | 9.3231% | 24.8% |  |
| 2020-03-17 | HBI@2006-09-06 | HBI | 0.36883 | 16.9% | 6.2498% | 16.6% |  |
| 2020-03-16 | HBI@2006-09-06 | HBI | 0.36359 | -13.4% | -4.8830% | -13.0% |  |
| 2019-02-27 | CLVS@2011-11-16 | CLVS | 0.33199 | 13.2% | 4.3713% | 11.6% |  |
| 2020-04-17 | SSP@2004-01-02 | SSP | -0.16157 | 24.0% | -3.8788% | -10.3% |  |
| 2020-03-25 | WWE@2004-01-02 | WWE | -0.32287 | -11.9% | 3.8540% | 10.3% |  |
| 2012-09-06 | IDTI@2004-01-02 | IDTI | -0.36965 | 9.5% | -3.5089% | -9.3% |  |
| 2018-11-09 | TSRO@2012-06-28 | TSRO | 0.18317 | -18.8% | -3.4430% | -9.2% |  |
| 2021-01-06 | GCI@2004-01-02 | TGNA | -0.36732 | 9.0% | -3.2898% | -8.8% |  |
| 2020-03-12 | HBI@2006-09-06 | HBI | 0.36151 | -8.6% | -3.0926% | -8.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: 124% of the gross P&L (48% of the absolute contributions); top 10 names: 99%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.91% against 0.81%).
- Against the market: long side 1.12% a year (Sharpe 0.27), short side -0.31% (Sharpe -0.08; positive = its names lagged the market); long share 139%. Raw: long 3.59%, short -2.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 174% | 1.41% | 0.54 | 0.10 |
| mid | -141% | -1.14% | -0.38 | 0.09 |
| high | 66% | 0.54% | 0.14 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HBI@2006-09-06 | HBI | -0.649% | -80.2% | 990 |
| AMZN@2004-01-02 | AMZN | 0.619% | 76.5% | 990 |
| HSC@2004-01-02 | HSC | 0.486% | 60.1% | 718 |
| TTEC@2004-01-02 | TTEC | 0.331% | 40.8% | 990 |
| ARRY@2004-01-02 |  | 0.331% | 40.8% | 378 |
| GCI@2004-01-02 | TGNA | -0.325% | -40.2% | 990 |
| CTSH@2004-01-02 | CTSH | -0.301% | -37.1% | 990 |
| UAUA@2006-02-02 | UAL | 0.294% | 36.3% | 990 |
| IMGN@2004-01-02 | IMGN | 0.281% | 34.8% | 638 |
| PACB@2010-10-27 | PACB | -0.265% | -32.7% | 327 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | HBI@2006-09-06 | HBI | 0.36376 | -13.4% | -4.8851% | -60.4% |  |
| 2018-02-22 | HSC@2004-01-02 | HSC | 0.22732 | 17.0% | 3.8679% | 47.8% |  |
| 2020-03-25 | WWE@2004-01-02 | WWE | -0.32270 | -11.9% | 3.8519% | 47.6% |  |
| 2017-05-10 | ARRY@2004-01-02 | ARRY | 0.16998 | 20.1% | 3.4142% | 42.2% |  |
| 2021-01-06 | GCI@2004-01-02 | TGNA | -0.36732 | 9.0% | -3.2898% | -40.7% |  |
| 2020-03-12 | HBI@2006-09-06 | HBI | 0.36151 | -8.6% | -3.0926% | -38.2% |  |
| 2021-12-03 | AMTX@2014-06-06 | AMTX | -0.25896 | -9.2% | 2.3940% | 29.6% |  |
| 2016-02-08 | IMGN@2004-01-02 | IMGN | -0.34677 | -6.8% | 2.3602% | 29.2% |  |
| 2018-06-18 | FLT@2010-12-15 | FLT | 0.35941 | 6.4% | 2.3169% | 28.7% |  |
| 2018-11-01 | TSRO@2012-06-28 | TSRO | 0.22275 | 10.4% | 2.3139% | 28.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.36 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **86,235**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
