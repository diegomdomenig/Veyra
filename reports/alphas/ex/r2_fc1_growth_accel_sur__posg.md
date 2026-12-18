# r2_fc1_growth_accel_sur__posg

The main score where revenue grew year on year in both quarters (G4 > 0 now and a quarter earlier; names outside at 0).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.60 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 6% / 12% / -10% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.38 |
| IC t-stat (Newey-West, 10 lags) | 3.97 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 4.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.28% / -0.59% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.34 |
| residual Sharpe after momentum and reversal | 0.54 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.35 |
| rank IC x 100 | 0.22 | 0.24 |
| IC t-stat | 3.97 | 3.99 |
| P&L t-stat, gross, unsmoothed | 1.76 | 1.00 |
| Sharpe, gross, best-net half-life | 0.43 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.54** | 0.12 | -0.02 | 0.14 |
| unsmoothed (h0) | 0.59 | 0.54 | 0.12 | -0.02 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | -0.01 | 0.06 | -0.05 | 0.03 | -0.07 | 0.45 | -0.05 | 0.02 | 0.14 | -0.07 | -0.10 | -0.07 | -0.03 | 0.06 | 0.27 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.59 | -0.34% | 1.00% | 7.9% |
| 2 | -0.24 | 0.39 | -0.37% | 0.71% | 5.7% |
| 5 | -0.26 | 0.27 | -0.41% | 0.59% | 4.7% |
| 10 | -0.21 | 0.26 | -0.35% | 0.52% | 4.1% |
| 20 | -0.10 | 0.33 | -0.17% | 0.46% | 3.7% |
| 40 | 0.02 | 0.42 | 0.03% | 0.40% | 3.2% |
| 60 | 0.06 | 0.43 | 0.10% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.20 | 0.19 | 0.20 | 0.19 | 0.19 | 0.19 | 0.18 | 0.17 | 0.16 | 0.18 | 0.18 | 0.18 | 0.17 | 0.17 | 0.18 | 0.18 | 0.18 | 0.21 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.99 | -0.00 | 0.99 | -0.00 | 1.88 | 1.51 |
| 2013 | 0.34 | 1.08 | -0.07 | 1.08 | -0.07 | 0.59 | 0.06 |
| 2014 | 0.15 | 0.63 | -0.51 | 0.63 | -0.51 | 1.49 | 1.02 |
| 2015 | 0.33 | 2.02 | 1.18 | 2.02 | 1.18 | 1.39 | 1.00 |
| 2016 | 0.28 | 0.64 | -0.33 | 0.64 | -0.33 | -0.63 | -1.02 |
| 2017 | 0.17 | 0.76 | -0.41 | 0.76 | -0.41 | 0.51 | 0.04 |
| 2018 | 0.39 | 0.82 | -0.14 | 0.82 | -0.14 | -0.53 | -0.97 |
| 2019 | -0.01 | -0.52 | -1.40 | -0.52 | -1.40 | -0.58 | -0.93 |
| 2020 | -0.05 | -0.79 | -1.31 | -0.79 | -1.31 | -1.17 | -1.46 |
| 2021 | 0.44 | 1.65 | 1.00 | 1.65 | 1.00 | 2.20 | 1.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: 6% of the gross P&L (12% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 0.89% against 0.91%).
- Against the market: long side 1.21% a year (Sharpe 0.49), short side -0.30% (Sharpe -0.14; positive = its names lagged the market); long share 133%. Raw: long 9.08%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.38% | 0.46 | 0.27 |
| mid | 34% | 0.31% | 0.34 | 0.35 |
| high | 24% | 0.22% | 0.24 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | 0.095% | 10.4% | 788 |
| BLNK@2018-02-14 | BLNK | -0.082% | -9.0% | 295 |
| W@2014-10-02 | W | -0.073% | -8.1% | 1254 |
| FLGT@2016-09-29 | FLGT | 0.068% | 7.5% | 402 |
| SQ@2015-11-19 | SQ | 0.054% | 6.0% | 1006 |
| STMP@2004-01-02 | STMP | -0.054% | -5.9% | 1790 |
| VIR@2019-10-11 | VIR | -0.053% | -5.8% | 172 |
| VIVO@2004-01-02 | VIVO | -0.049% | -5.3% | 1062 |
| SSP@2004-01-02 | SSP | 0.048% | 5.3% | 1240 |
| EXAS@2004-01-02 | EXAS | -0.047% | -5.2% | 1527 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00406 | 74.3% | -0.3018% | -3.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00243 | 114.4% | 0.2776% | 3.1% |  |
| 2021-02-05 | RUBI@2014-04-02 | MGNI | 0.00781 | 26.4% | 0.2058% | 2.3% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | -0.00338 | 58.5% | -0.1977% | -2.2% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | 0.00343 | 55.5% | 0.1901% | 2.1% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00229 | -81.4% | 0.1862% | 2.0% | yes |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.00430 | 42.6% | 0.1834% | 2.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00146 | 120.1% | -0.1753% | -1.9% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | -0.00346 | 48.3% | -0.1670% | -1.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00121 | 130.4% | 0.1580% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.21 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **11,524**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
