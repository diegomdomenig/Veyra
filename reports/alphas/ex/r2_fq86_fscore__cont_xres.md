# r2_fq86_fscore__cont_xres

__cont without pre-revenue research firms (FQC16).

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.30 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -158% / 12% / 17% |
| rank IC (1 session ahead), mean | 0.0072 |
| IC information ratio, annualised | 2.44 |
| IC t-stat (Newey-West, 10 lags) | 7.40 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0072 / 7.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / 0.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 0.10 |
| residual Sharpe after momentum and reversal | 0.30 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.18 |
| rank IC x 100 | 0.72 | 0.82 |
| IC t-stat | 7.40 | 6.31 |
| P&L t-stat, gross, unsmoothed | 1.45 | 0.29 |
| Sharpe, gross, best-net half-life | 0.45 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | -0.14 |
| best-net half-life | 60 | 0 |
| style R² | 0.38 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.30** | 0.25 | -0.01 | 0.36 |
| unsmoothed (h0) | 0.46 | 0.30 | 0.25 | -0.01 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.18 | -0.06 | 0.05 | 0.00 | -0.09 | 0.40 | 0.07 | 0.29 | 0.14 | -0.18 | -0.30 | 0.12 | -0.29 | 0.23 | 0.38 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.46 | 0.19% | 0.42% | 3.3% |
| 2 | 0.07 | 0.40 | 0.14% | 0.35% | 2.8% |
| 5 | 0.05 | 0.36 | 0.09% | 0.33% | 2.6% |
| 10 | 0.03 | 0.34 | 0.06% | 0.31% | 2.5% |
| 20 | 0.03 | 0.34 | 0.06% | 0.30% | 2.4% |
| 40 | 0.12 | 0.42 | 0.20% | 0.28% | 2.2% |
| 60 | 0.15 | 0.45 | 0.26% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.72 | 0.69 | 0.66 | 0.65 | 0.65 | 0.64 | 0.62 | 0.61 | 0.60 | 0.58 | 0.58 | 0.57 | 0.56 | 0.55 | 0.55 | 0.54 | 0.54 | 0.53 | 0.52 | 0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.63 | -0.16 | -0.66 | -0.16 | -0.66 | -0.24 | -0.60 |
| 2013 | 0.42 | -0.66 | -1.22 | -0.66 | -1.22 | -0.63 | -1.06 |
| 2014 | 1.04 | 1.68 | 1.11 | 1.68 | 1.11 | 1.55 | 1.13 |
| 2015 | 1.17 | 1.73 | 1.39 | 1.73 | 1.39 | 1.55 | 1.26 |
| 2016 | 0.34 | -0.94 | -1.28 | -0.94 | -1.28 | -1.18 | -1.46 |
| 2017 | 1.26 | 1.41 | 1.03 | 1.41 | 1.03 | 0.51 | 0.18 |
| 2018 | 0.88 | 1.11 | 0.72 | 1.11 | 0.72 | 1.12 | 0.81 |
| 2019 | -0.13 | -2.01 | -2.44 | -2.01 | -2.44 | -1.68 | -2.02 |
| 2020 | 0.16 | -0.38 | -0.65 | -0.38 | -0.65 | 0.45 | 0.18 |
| 2021 | 1.40 | 2.64 | 2.35 | 2.64 | 2.35 | 2.20 | 1.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: -158% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.03% against 0.86%).
- Against the market: long side 0.64% a year (Sharpe 0.44), short side 0.21% (Sharpe 0.18; positive = its names lagged the market); long share 75%. Raw: long 8.51%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.14% | 0.16 | 0.31 |
| mid | 72% | 0.62% | 0.67 | 0.33 |
| high | 12% | 0.10% | 0.10 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.049% | 5.6% | 989 |
| NFLX@2004-01-02 | NFLX | -0.048% | -5.6% | 2517 |
| X@2004-01-02 | X | -0.043% | -5.0% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.041% | 4.8% | 2331 |
| FLGT@2016-09-29 | FLGT | 0.039% | 4.5% | 442 |
| SAM@2004-01-02 | SAM | 0.038% | 4.4% | 2481 |
| DPZ@2004-07-13 | DPZ | 0.038% | 4.3% | 2477 |
| TSLA@2010-06-29 | TSLA | 0.037% | 4.3% | 2176 |
| CREE@2004-01-02 | WOLF | -0.036% | -4.2% | 2517 |
| CROX@2006-02-08 | CROX | 0.036% | 4.1% | 2417 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00261 | 66.2% | 0.1726% | 2.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00160 | 91.1% | 0.1459% | 1.7% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00171 | 81.1% | -0.1386% | -1.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00110 | 120.1% | -0.1319% | -1.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00186 | 68.6% | -0.1279% | -1.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00132 | 95.2% | -0.1260% | -1.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00108 | 114.4% | -0.1232% | -1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00081 | 146.0% | 0.1186% | 1.4% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | 0.00262 | -44.4% | -0.1164% | -1.3% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.00238 | -48.6% | -0.1156% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.83 | 0.71 |

## Trials

Trials in this window, every evaluation counted: **83,743**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
