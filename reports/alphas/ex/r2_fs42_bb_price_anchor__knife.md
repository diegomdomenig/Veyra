# r2_fs42_bb_price_anchor__knife

Short leg: -1 where the close of t-1 is more than 20% below the anchor (the firm paid far more than today's price), 0 for other anchor names.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.21** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.02 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.23 / -0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -169% / 20% / -30% |
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.26 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0144 / -2.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 4.6% |
| cost-model cost a year | 2.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.10% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.10 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.20 | -0.28 |
| residual Sharpe after momentum and reversal | 0.02 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.14 |
| rank IC x 100 | -0.23 | 0.08 |
| IC t-stat | -1.26 | 0.38 |
| P&L t-stat, gross, unsmoothed | -0.62 | -0.84 |
| Sharpe, gross, best-net half-life | 0.21 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.21 | **0.02** | 0.50 | -0.01 | 0.31 |
| unsmoothed (h0) | -0.20 | -0.16 | 0.37 | -0.30 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.18 | 0.01 | 0.01 | 0.02 | -0.09 | 0.52 | -0.00 | 0.21 | 0.13 | -0.22 | -0.22 | -0.16 | -0.21 | 0.16 | 0.32 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | -0.20 | -4.30% | 3.07% | 24.4% |
| 2 | -0.63 | -0.29 | -3.38% | 1.61% | 12.7% |
| 5 | -0.56 | -0.29 | -2.96% | 1.17% | 9.3% |
| 10 | -0.34 | -0.10 | -1.66% | 0.92% | 7.3% |
| 20 | -0.34 | -0.12 | -1.60% | 0.79% | 6.3% |
| 40 | -0.12 | 0.08 | -0.52% | 0.62% | 4.9% |
| 60 | 0.01 | 0.21 | 0.04% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.30 | -0.26 | -0.29 | -0.22 | -0.15 | -0.18 | -0.16 | -0.19 | -0.15 | -0.25 | -0.17 | -0.16 | -0.16 | -0.26 | -0.33 | -0.26 | -0.30 | -0.12 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.62 | 0.95 | 0.72 | 0.17 | -0.47 | 0.95 | 0.72 |
| 2013 | 0.60 | -0.02 | -0.22 | -0.64 | -1.41 | -0.02 | -0.22 |
| 2014 | -0.38 | 0.47 | 0.22 | 0.17 | -0.78 | 0.47 | 0.22 |
| 2015 | -0.67 | 1.55 | 1.36 | 1.56 | 0.85 | 1.55 | 1.36 |
| 2016 | -0.57 | -1.34 | -1.58 | -1.61 | -2.45 | -1.34 | -1.58 |
| 2017 | -0.56 | 0.84 | 0.64 | 0.33 | -0.31 | 0.84 | 0.64 |
| 2018 | 0.36 | 0.60 | 0.38 | 0.69 | -0.08 | 0.60 | 0.38 |
| 2019 | -0.57 | 0.66 | 0.45 | -0.26 | -0.98 | 0.66 | 0.45 |
| 2020 | -0.64 | -0.70 | -0.86 | -1.24 | -1.79 | -0.70 | -0.86 |
| 2021 | 1.28 | -0.46 | -0.66 | -0.38 | -0.74 | -0.46 | -0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.21

- Top 1% of name-days: -169% of the gross P&L (20% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.90% against 0.87%).
- Against the market: long side 0.76% a year (Sharpe 0.33), short side 0.10% (Sharpe 0.03; positive = its names lagged the market); long share 88%. Raw: long 8.63%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 103% | 0.90% | 0.37 | 0.27 |
| mid | 39% | 0.34% | 0.12 | 0.34 |
| high | -43% | -0.37% | -0.16 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | -0.318% | -36.6% | 1592 |
| VSI@2009-10-28 | VSI | 0.243% | 28.0% | 818 |
| HIBB@2004-01-02 | HIBB | -0.204% | -23.5% | 1653 |
| EXPI@2018-05-21 | EXPI | -0.198% | -22.8% | 106 |
| VLTR@2004-07-29 |  | -0.183% | -21.1% | 314 |
| CMG@2006-01-26 | CMG | -0.172% | -19.8% | 1656 |
| CONN@2004-01-02 | CONN | 0.149% | 17.2% | 76 |
| FRAN@2011-07-22 | FRAN | 0.145% | 16.7% | 755 |
| AAMC@2013-09-12 | AAMC | 0.141% | 16.2% | 231 |
| GTLS@2006-07-26 | GTLS | 0.138% | 15.9% | 194 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-08-15 | VLTR@2004-07-29 | VLTR | -0.04337 | 54.8% | -2.3767% | -27.4% |  |
| 2021-08-04 | EXPI@2018-05-21 | EXPI | -0.04966 | 36.0% | -1.7852% | -20.6% |  |
| 2021-02-02 | VRNT@2004-01-02 | VRNT | -0.04559 | -32.9% | 1.4982% | 17.3% |  |
| 2018-01-22 | SANM@2004-01-02 | SANM | -0.04322 | -23.6% | 1.0181% | 11.7% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.01216 | 74.6% | -0.9070% | -10.4% |  |
| 2021-02-25 | NTAP@2004-01-02 | NTAP | -0.06043 | -14.5% | 0.8748% | 10.1% |  |
| 2019-08-02 | ACOR@2006-02-10 | ACOR | -0.01674 | -48.9% | 0.8189% | 9.4% |  |
| 2020-03-09 | CLB@2004-01-02 | CLB | -0.01871 | -43.3% | 0.8099% | 9.3% |  |
| 2018-04-24 | SANM@2004-01-02 | SANM | -0.05535 | 14.6% | -0.8092% | -9.3% |  |
| 2017-08-09 | VSI@2009-10-28 | VSI | -0.02089 | -36.5% | 0.7617% | 8.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.20

- Top 1% of name-days: 256% of the gross P&L (23% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -1.11% against -0.99%).
- Against the market: long side -0.54% a year (Sharpe -0.17), short side -0.46% (Sharpe -0.09; positive = its names lagged the market); long share 54%. Raw: long 6.11%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -124% | 1.23% | 0.44 | 0.23 |
| mid | 49% | -0.49% | -0.16 | 0.31 |
| high | 175% | -1.74% | -0.55 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | -0.561% | 56.6% | 1328 |
| KMRT@2004-01-02 | SHLD | -0.541% | 54.5% | 102 |
| EDMC@2009-10-02 | EDMC | 0.447% | -45.0% | 136 |
| MVSN@2004-01-02 | ROVI | 0.320% | -32.3% | 317 |
| EXPI@2018-05-21 | EXPI | -0.285% | 28.7% | 106 |
| CLB@2004-01-02 | CLB | -0.275% | 27.7% | 1515 |
| GPS@2004-01-02 | GPS | 0.267% | -26.9% | 1691 |
| VSI@2009-10-28 | VSI | 0.264% | -26.6% | 387 |
| FRAN@2011-07-22 | FRAN | 0.250% | -25.2% | 478 |
| CPLA@2006-11-10 | CPLA | -0.240% | 24.2% | 693 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | KMRT@2004-01-02 | SHLD | -0.16154 | 18.7% | -3.0149% | 30.4% |  |
| 2021-08-04 | EXPI@2018-05-21 | EXPI | -0.07147 | 36.0% | -2.5692% | 25.9% |  |
| 2013-12-04 | CBEY@2005-11-02 | CBEY | -0.18096 | 10.1% | -1.8228% | 18.4% |  |
| 2020-11-09 | WFSL@2004-01-02 | WAFD | -0.14808 | 10.3% | -1.5282% | 15.4% |  |
| 2020-10-12 | DDS@2004-01-02 | DDS | -0.05286 | 27.0% | -1.4281% | 14.4% |  |
| 2021-06-03 | GWRE@2012-01-25 | GWRE | -0.39396 | 3.5% | -1.3925% | 14.1% |  |
| 2021-05-05 | CLB@2004-01-02 | CLB | -0.20410 | 6.7% | -1.3620% | 13.7% |  |
| 2017-02-28 | SIG@2004-11-16 | SIG | -0.09868 | -12.7% | 1.2579% | -12.7% |  |
| 2013-02-22 | HPQ@2004-01-02 | HPQ | -0.10189 | 12.3% | -1.2513% | 12.6% |  |
| 2018-01-05 | FRAN@2011-07-22 | FRAN | -0.05884 | -20.7% | 1.2161% | -12.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.21 | -0.38 |

## Trials

Trials in this window, every evaluation counted: **21,422**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
