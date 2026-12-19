# r2_an1_rc_quiet_signed__intra

As main, items published during session k before the cut-off only (INTRA).

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.58 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.65 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 41% / 48% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.92 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 1.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | 2.04% |
| daily turnover | 11.4% |
| cost-model cost a year | 7.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.15% / 3.83% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.48.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.75 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.75 |
| residual Sharpe after momentum and reversal | 0.58 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.78 |
| rank IC x 100 | 0.04 | 0.12 |
| IC t-stat | 0.92 | 2.58 |
| P&L t-stat, gross, unsmoothed | 1.61 | 2.60 |
| Sharpe, gross, best-net half-life | 0.56 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.38 |
| best-net half-life | 5 | 0 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.60 | **0.58** | 0.11 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.48 | 0.49 | 0.01 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | -0.03 | 0.06 | -0.07 | 0.02 | 0.06 | -0.02 | 0.03 | 0.06 | -0.06 | -0.01 | -0.02 | 0.04 | 0.01 | 0.02 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.48 | -0.22% | 3.20% | 25.4% |
| 2 | 0.29 | 0.60 | 2.06% | 2.06% | 16.4% |
| 5 | 0.31 | 0.56 | 2.04% | 1.44% | 11.4% |
| 10 | 0.25 | 0.47 | 1.41% | 1.05% | 8.3% |
| 20 | -0.00 | 0.22 | -0.00% | 0.73% | 5.8% |
| 40 | -0.32 | -0.11 | -1.19% | 0.55% | 4.4% |
| 60 | -0.48 | -0.25 | -1.53% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.07 | 0.07 | 0.05 | 0.04 | 0.01 | 0.05 | 0.02 | 0.04 | 0.07 | 0.08 | 0.07 | 0.05 | 0.05 | 0.05 | 0.07 | 0.11 | 0.04 | 0.08 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 1.15 | 0.69 | 1.44 | 0.74 | 0.54 | 0.16 |
| 2013 | 0.19 | 2.86 | 2.36 | 2.90 | 2.17 | 2.91 | 2.47 |
| 2014 | 0.24 | 0.55 | 0.17 | 0.23 | -0.47 | 0.66 | 0.33 |
| 2015 | 0.03 | 1.12 | 0.74 | 1.63 | 1.13 | 0.10 | -0.18 |
| 2016 | 0.09 | 1.22 | 0.85 | 1.00 | 0.44 | 1.09 | 0.82 |
| 2017 | -0.16 | -1.16 | -1.40 | -0.40 | -0.77 | -0.94 | -1.17 |
| 2018 | -0.12 | -0.27 | -0.50 | -2.04 | -2.40 | 0.26 | 0.06 |
| 2019 | -0.05 | -0.06 | -0.27 | -1.23 | -1.60 | -0.64 | -0.83 |
| 2020 | -0.11 | -0.99 | -1.31 | 0.19 | -0.35 | -0.08 | -0.32 |
| 2021 | 0.15 | 1.81 | 1.58 | 0.82 | 0.44 | 1.62 | 1.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.60

- Top 1% of name-days: 69% of the gross P&L (41% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 4.58% against 4.32%).
- Against the market: long side 0.96% a year (Sharpe 0.17), short side 3.36% (Sharpe 0.56; positive = its names lagged the market); long share 22%. Raw: long 8.60%, short -4.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.55% | 0.40 | 0.14 |
| mid | 5% | 0.23% | 0.05 | 0.25 |
| high | 59% | 2.54% | 0.47 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| JWN@2004-01-02 | JWN | 0.632% | 14.6% | 523 |
| FEYE@2013-09-20 | FEYE | 0.618% | 14.3% | 331 |
| TTPH@2013-03-20 | TTPH | 0.486% | 11.3% | 41 |
| DRQ@2004-01-02 | DRQ | -0.437% | -10.1% | 198 |
| FNSR@2004-01-02 | FNSR | 0.400% | 9.3% | 382 |
| ICPT@2012-10-11 | ICPT | -0.398% | -9.2% | 114 |
| VRX@2004-01-02 | BHC | 0.388% | 9.0% | 139 |
| NOI@2004-01-02 | NOV | 0.372% | 8.6% | 1093 |
| MNK@2013-07-01 | MNK | 0.369% | 8.5% | 12 |
| NBL@2004-01-02 | NBL | -0.369% | -8.5% | 226 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.09153 | -46.1% | -4.2236% | -9.8% |  |
| 2021-11-24 | JWN@2004-01-02 | JWN | -0.12192 | -29.0% | 3.5397% | 8.2% |  |
| 2014-06-11 | SYNA@2004-01-02 | SYNA | 0.10979 | 29.0% | 3.1788% | 7.4% |  |
| 2021-11-18 | BJ@2018-06-28 | BJ | 0.14378 | 19.9% | 2.8673% | 6.7% |  |
| 2019-11-22 | STNE@2018-10-25 | STNE | -0.11115 | 20.5% | -2.2779% | -5.3% |  |
| 2019-09-26 | ATU@2004-01-02 | ATU | -0.19270 | -11.7% | 2.2629% | 5.2% |  |
| 2017-11-01 | CHKP@2004-01-02 | CHKP | -0.18060 | -12.5% | 2.2554% | 5.2% |  |
| 2020-03-12 | LUV@2004-01-02 | LUV | 0.13683 | -15.1% | -2.0675% | -4.8% |  |
| 2021-05-04 | MAXR@2017-10-10 | MAXR | -0.07975 | -25.9% | 2.0633% | 4.8% |  |
| 2015-03-26 | RHAT@2004-01-02 | RHT | 0.19594 | 10.1% | 1.9780% | 4.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 56% of the gross P&L (14% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 3.39% against 3.14%).
- Against the market: long side 0.24% a year (Sharpe 0.04), short side 2.91% (Sharpe 0.53; positive = its names lagged the market); long share 7%. Raw: long 7.09%, short -3.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 1.95% | 0.56 | 0.11 |
| mid | -14% | -0.44% | -0.11 | 0.20 |
| high | 52% | 1.63% | 0.32 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NBL@2004-01-02 | NBL | -0.443% | -14.1% | 35 |
| ALLO@2018-10-11 | ALLO | -0.434% | -13.8% | 2 |
| TTPH@2013-03-20 | TTPH | 0.368% | 11.7% | 7 |
| AG@2010-12-15 | AG | -0.358% | -11.4% | 37 |
| FEYE@2013-09-20 | FEYE | 0.357% | 11.4% | 29 |
| GLNG@2004-01-02 | GLNG | 0.338% | 10.7% | 105 |
| VEEV@2013-10-16 | VEEV | -0.323% | -10.3% | 14 |
| FRO@2004-01-02 | FRO | 0.319% | 10.2% | 18 |
| SLW@2005-07-06 | WPM | 0.319% | 10.2% | 97 |
| CCJ@2004-01-02 | CCJ | 0.317% | 10.1% | 103 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.09958 | -46.1% | -4.5949% | -14.6% |  |
| 2019-11-22 | STNE@2018-10-25 | STNE | -0.13618 | 20.5% | -2.7909% | -8.9% |  |
| 2017-11-01 | CHKP@2004-01-02 | CHKP | -0.20336 | -12.5% | 2.5396% | 8.1% |  |
| 2021-05-10 | TTD@2016-09-21 | TTD | 0.09539 | -26.0% | -2.4782% | -7.9% |  |
| 2018-02-13 | UAA@2016-12-07 | UAA | -0.14025 | 17.4% | -2.4345% | -7.8% |  |
| 2016-08-18 | NTAP@2004-01-02 | NTAP | 0.13347 | 17.4% | 2.3270% | 7.4% |  |
| 2020-03-13 | ORCL@2004-01-02 | ORCL | 0.10113 | 20.4% | 2.0659% | 6.6% |  |
| 2020-03-12 | EPAM@2012-02-08 | EPAM | -0.10389 | -19.4% | 2.0125% | 6.4% |  |
| 2021-05-04 | MAXR@2017-10-10 | MAXR | -0.07758 | -25.9% | 2.0072% | 6.4% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | -0.03073 | 59.8% | -1.8373% | -5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | -0.11 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **88,279**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
