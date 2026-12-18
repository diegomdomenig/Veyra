# r2_fl28_rare_item_reaction_drift__seas

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; items the firm filed about one or two years before (+-21 sessions around 252 and 504 sessions back) count as routine (an annual habit is not news); held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.25** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.36 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.29 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 19% / 26% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.36 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.39 |
| Sharpe, net, traded one session later | -0.93 |
| Sharpe, net of the cost model ($100M) | -1.72 |
| annual return, net of 5 bps | -1.00% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.10% / -0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.25 | 0.22 |
| residual Sharpe after momentum and reversal | 0.36 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.26 |
| rank IC x 100 | 0.11 | 0.09 |
| IC t-stat | 1.36 | 1.22 |
| P&L t-stat, gross, unsmoothed | 0.76 | 0.68 |
| Sharpe, gross, best-net half-life | -0.11 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 | -0.91 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.25 | **0.36** | -0.01 | -0.05 | 0.02 |
| unsmoothed (h0) | 0.25 | 0.36 | -0.01 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | -0.02 | 0.01 | 0.01 | -0.02 | -0.04 | 0.06 | 0.00 | 0.00 | -0.00 | 0.04 | 0.04 | 0.05 | -0.02 | 0.01 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.39 | 0.25 | -3.30% | 3.39% | 26.9% |
| 2 | -1.90 | 0.22 | -2.46% | 2.49% | 19.8% |
| 5 | -1.76 | 0.08 | -2.08% | 1.93% | 15.3% |
| 10 | -1.49 | 0.02 | -1.65% | 1.42% | 11.3% |
| 20 | -1.15 | 0.03 | -1.22% | 1.00% | 8.0% |
| 40 | -0.96 | -0.04 | -1.03% | 0.74% | 5.8% |
| 60 | -0.91 | -0.11 | -1.00% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | -0.00 | 0.06 | 0.01 | 0.05 | 0.07 | 0.03 | 0.07 | -0.00 | 0.01 | -0.01 | 0.04 | 0.11 | 0.16 | 0.15 | 0.12 | 0.13 | 0.13 | 0.22 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.41 | -2.84 | 0.41 | -2.84 | -0.85 | -1.76 |
| 2013 | 0.08 | 0.79 | -2.68 | 0.79 | -2.68 | -0.47 | -1.45 |
| 2014 | 0.01 | -0.07 | -3.44 | -0.07 | -3.44 | 1.42 | 0.45 |
| 2015 | -0.20 | -0.90 | -3.64 | -0.90 | -3.64 | -1.04 | -1.84 |
| 2016 | 0.26 | 1.27 | -1.75 | 1.27 | -1.75 | 0.48 | -0.37 |
| 2017 | 0.05 | -0.34 | -3.22 | -0.34 | -3.22 | 0.08 | -0.82 |
| 2018 | 0.38 | 1.51 | -0.94 | 1.51 | -0.94 | 0.21 | -0.63 |
| 2019 | 0.51 | -1.27 | -3.95 | -1.27 | -3.95 | -0.96 | -1.77 |
| 2020 | 0.05 | 0.34 | -1.44 | 0.34 | -1.44 | -0.81 | -1.44 |
| 2021 | -0.08 | 0.70 | -1.66 | 0.70 | -1.66 | 1.07 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.25

- Top 1% of name-days: 43% of the gross P&L (19% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.38% against 0.34%).
- Against the market: long side -0.16% a year (Sharpe -0.14), short side 0.51% (Sharpe 0.44; positive = its names lagged the market); long share -47%. Raw: long 7.68%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -50% | -0.17% | -0.19 | 0.30 |
| mid | 101% | 0.35% | 0.37 | 0.32 |
| high | 49% | 0.17% | 0.21 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCG@2004-01-02 | PCG | -0.049% | -14.3% | 2517 |
| AVII@2004-01-02 | SRPT | 0.048% | 13.9% | 2328 |
| SM@2004-01-02 | SM | 0.047% | 13.8% | 2307 |
| CZR@2012-02-08 |  | -0.047% | -13.7% | 1827 |
| GME@2004-01-02 | GME | 0.046% | 13.4% | 2285 |
| HAL@2004-01-02 | HAL | 0.044% | 12.7% | 2517 |
| THRX@2004-10-05 | INVA | -0.043% | -12.5% | 2517 |
| TLRY@2018-07-19 | TLRY | 0.042% | 12.2% | 588 |
| CDE@2004-01-02 | CDE | 0.041% | 11.9% | 1968 |
| PATK@2004-01-02 | PATK | -0.040% | -11.6% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00202 | 172.2% | -0.3483% | -10.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00149 | 230.9% | 0.3444% | 10.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00212 | 130.4% | -0.2767% | -8.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00218 | 103.9% | -0.2265% | -6.6% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00241 | 81.4% | 0.1964% | 5.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00191 | 96.0% | 0.1832% | 5.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00206 | 87.7% | -0.1809% | -5.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00130 | 134.8% | 0.1757% | 5.1% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00200 | -85.4% | -0.1708% | -5.0% | yes |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00244 | -69.4% | -0.1690% | -4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.13 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **23,004**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
