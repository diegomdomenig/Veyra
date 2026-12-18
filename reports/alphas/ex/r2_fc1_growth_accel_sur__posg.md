# r2_fc1_growth_accel_sur__posg

The main score where revenue grew year on year in both quarters (G4 > 0 now and a quarter earlier; names outside at 0).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.58 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 6% / 11% / 1% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.46 |
| IC t-stat (Newey-West, 10 lags) | 4.21 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 4.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.40% / -0.61% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.38 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.63 | 0.38 |
| residual Sharpe after momentum and reversal | 0.58 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.38 |
| rank IC x 100 | 0.23 | 0.24 |
| IC t-stat | 4.21 | 4.06 |
| P&L t-stat, gross, unsmoothed | 1.88 | 1.11 |
| Sharpe, gross, best-net half-life | 0.49 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.63 | **0.58** | 0.12 | -0.02 | 0.14 |
| unsmoothed (h0) | 0.63 | 0.58 | 0.12 | -0.02 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | -0.00 | 0.05 | -0.05 | 0.03 | -0.08 | 0.45 | -0.03 | 0.02 | 0.14 | -0.07 | -0.10 | -0.07 | -0.03 | 0.05 | 0.26 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.63 | -0.29% | 1.00% | 8.0% |
| 2 | -0.20 | 0.43 | -0.31% | 0.71% | 5.7% |
| 5 | -0.23 | 0.31 | -0.36% | 0.59% | 4.7% |
| 10 | -0.18 | 0.30 | -0.29% | 0.52% | 4.1% |
| 20 | -0.06 | 0.38 | -0.10% | 0.46% | 3.6% |
| 40 | 0.07 | 0.47 | 0.11% | 0.40% | 3.2% |
| 60 | 0.11 | 0.49 | 0.19% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.21 | 0.20 | 0.21 | 0.20 | 0.20 | 0.20 | 0.19 | 0.18 | 0.17 | 0.19 | 0.18 | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 | 0.19 | 0.21 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.83 | -0.17 | 0.83 | -0.17 | 1.64 | 1.26 |
| 2013 | 0.35 | 1.21 | 0.06 | 1.21 | 0.06 | 0.77 | 0.23 |
| 2014 | 0.16 | 0.73 | -0.41 | 0.73 | -0.41 | 1.83 | 1.36 |
| 2015 | 0.36 | 2.29 | 1.43 | 2.29 | 1.43 | 1.34 | 0.94 |
| 2016 | 0.28 | 0.67 | -0.29 | 0.67 | -0.29 | -0.58 | -0.97 |
| 2017 | 0.16 | 0.67 | -0.49 | 0.67 | -0.49 | 0.46 | 0.00 |
| 2018 | 0.39 | 0.80 | -0.16 | 0.80 | -0.16 | -0.40 | -0.83 |
| 2019 | 0.03 | -0.38 | -1.27 | -0.38 | -1.27 | -0.52 | -0.87 |
| 2020 | -0.05 | -0.77 | -1.29 | -0.77 | -1.29 | -0.95 | -1.24 |
| 2021 | 0.45 | 1.65 | 1.00 | 1.65 | 1.00 | 2.13 | 1.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.63

- Top 1% of name-days: 6% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 0.95% against 0.97%).
- Against the market: long side 1.28% a year (Sharpe 0.52), short side -0.32% (Sharpe -0.15; positive = its names lagged the market); long share 133%. Raw: long 9.15%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.41% | 0.50 | 0.27 |
| mid | 34% | 0.33% | 0.35 | 0.35 |
| high | 24% | 0.23% | 0.26 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | 0.095% | 9.8% | 788 |
| BLNK@2018-02-14 | BLNK | -0.081% | -8.4% | 295 |
| W@2014-10-02 | W | -0.073% | -7.6% | 1254 |
| FLGT@2016-09-29 | FLGT | 0.068% | 7.0% | 402 |
| SQ@2015-11-19 | SQ | 0.054% | 5.6% | 1006 |
| STMP@2004-01-02 | STMP | -0.054% | -5.6% | 1790 |
| VIR@2019-10-11 | VIR | -0.049% | -5.1% | 147 |
| VIVO@2004-01-02 | VIVO | -0.049% | -5.1% | 1062 |
| SSP@2004-01-02 | SSP | 0.048% | 5.0% | 1240 |
| MDCA@2004-01-02 | MDCA | 0.047% | 4.8% | 608 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00404 | 74.3% | -0.3000% | -3.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00246 | 114.4% | 0.2812% | 2.9% |  |
| 2021-02-05 | RUBI@2014-04-02 | MGNI | 0.00781 | 26.4% | 0.2059% | 2.1% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.00481 | 42.6% | 0.2049% | 2.1% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | 0.00362 | 55.5% | 0.2005% | 2.1% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | -0.00342 | 58.5% | -0.1999% | -2.1% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00228 | -81.4% | 0.1855% | 1.9% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00146 | 120.1% | -0.1755% | -1.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00131 | 130.4% | 0.1708% | 1.8% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | -0.00338 | 48.3% | -0.1634% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.19 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **57,024**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
