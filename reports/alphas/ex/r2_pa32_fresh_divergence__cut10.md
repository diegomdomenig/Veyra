# r2_pa32_fresh_divergence__cut10

PA32 with a hard cut: z on open gaps whose crossing was at most 10 sessions ago, unweighted.

Family PX-A, catalogue idea PA32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.66 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 12% / -1% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.29 |
| IC t-stat (Newey-West, 10 lags) | -0.75 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.71 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.51 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.86% |
| daily turnover | 8.6% |
| cost-model cost a year | 2.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / -0.19% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.63 | 0.55 |
| residual Sharpe after momentum and reversal | 0.50 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.58 |
| rank IC x 100 | -0.09 | -0.12 |
| IC t-stat | -0.75 | -0.83 |
| P&L t-stat, gross, unsmoothed | 1.71 | 1.60 |
| Sharpe, gross, best-net half-life | 0.16 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.09 |
| best-net half-life | 10 | 10 |
| style R² | 0.70 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.63 | **0.50** | -0.25 | 0.44 | 0.67 |
| unsmoothed (h0) | 0.63 | 0.50 | -0.25 | 0.44 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.32 | -0.07 | -0.10 | 0.08 | 0.19 | -0.67 | -0.30 | -0.19 | -0.34 | 0.28 | 0.34 | 0.27 | 0.26 | -0.16 | 0.70 | -1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.51 | 0.63 | -3.69% | 5.00% | 39.7% |
| 2 | -0.66 | 0.40 | -1.72% | 2.52% | 20.0% |
| 5 | -0.39 | 0.28 | -1.07% | 1.58% | 12.5% |
| 10 | -0.29 | 0.16 | -0.86% | 1.09% | 8.6% |
| 20 | -0.30 | 0.02 | -0.95% | 0.76% | 6.0% |
| 40 | -0.35 | -0.12 | -1.24% | 0.56% | 4.5% |
| 60 | -0.39 | -0.19 | -1.43% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.10 | -0.14 | -0.19 | -0.16 | -0.14 | -0.16 | -0.19 | -0.14 | -0.13 | -0.11 | -0.13 | -0.13 | -0.16 | -0.14 | -0.15 | -0.14 | -0.18 | -0.16 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 2.52 | -0.80 | 2.52 | -0.80 | 1.53 | 0.90 |
| 2013 | -0.22 | 0.41 | -3.86 | 0.41 | -3.86 | -0.04 | -0.88 |
| 2014 | -0.12 | 0.11 | -3.10 | 0.11 | -3.10 | -0.11 | -0.76 |
| 2015 | -0.56 | -1.35 | -4.19 | -1.35 | -4.19 | -1.67 | -2.22 |
| 2016 | 0.05 | 0.68 | -2.42 | 0.68 | -2.42 | 1.40 | 0.77 |
| 2017 | -0.28 | -0.67 | -4.03 | -0.67 | -4.03 | -0.31 | -0.91 |
| 2018 | -0.25 | 0.60 | -2.45 | 0.60 | -2.45 | -0.70 | -1.28 |
| 2019 | -0.09 | 0.28 | -2.65 | 0.28 | -2.65 | 0.75 | 0.21 |
| 2020 | -0.07 | 1.31 | 0.35 | 1.31 | 0.35 | 0.43 | 0.20 |
| 2021 | 0.25 | 1.68 | -0.41 | 1.68 | -0.41 | 0.25 | -0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.63

- Top 1% of name-days: 81% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.58% against 1.55%).
- Against the market: long side 1.08% a year (Sharpe 0.83), short side 0.47% (Sharpe 0.35; positive = its names lagged the market); long share 70%. Raw: long 8.71%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.52% | 0.52 | 0.31 |
| mid | 33% | 0.51% | 0.51 | 0.30 |
| high | 34% | 0.52% | 0.48 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.048% | -3.1% | 2097 |
| GHQ@2008-03-20 | IRDM | 0.037% | 2.4% | 2315 |
| MGNX@2013-10-10 | MGNX | 0.034% | 2.2% | 1368 |
| TDSC@2004-01-02 | DDD | -0.032% | -2.1% | 2237 |
| SEDG@2015-03-26 | SEDG | -0.032% | -2.0% | 1312 |
| ALNY@2004-05-28 | ALNY | 0.029% | 1.9% | 2293 |
| ITMN@2004-01-02 | ITMN | 0.028% | 1.8% | 638 |
| EXAS@2004-01-02 | EXAS | -0.026% | -1.7% | 2313 |
| CEVA@2004-01-02 | CEVA | -0.026% | -1.7% | 2332 |
| PCLN@2004-01-02 | BKNG | 0.024% | 1.6% | 2337 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00126 | 170.8% | 0.2158% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00074 | 230.9% | 0.1706% | 1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00108 | 151.2% | 0.1639% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00079 | 193.5% | -0.1533% | -1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00104 | 134.8% | -0.1403% | -0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00095 | 145.0% | 0.1379% | 0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00103 | 130.4% | 0.1340% | 0.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00107 | 112.4% | -0.1198% | -0.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00130 | 87.0% | 0.1129% | 0.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00128 | 85.3% | -0.1088% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.09 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **73,243**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
