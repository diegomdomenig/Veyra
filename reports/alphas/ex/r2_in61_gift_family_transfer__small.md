# r2_in61_gift_family_transfer__small

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account named as a trust, GRAT, annuity, family member, LLC or partnership dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 120; traded in the less liquid half of the universe only (63-session dollar volume through t-1).

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.50 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.42 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 413% / 38% / 173% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -1.15 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0068 / 1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.30 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.95% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.13% / -0.59% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.47 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.43 | 0.41 |
| residual Sharpe after momentum and reversal | 0.50 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.43 |
| rank IC x 100 | -0.13 | 0.12 |
| IC t-stat | -1.15 | 0.85 |
| P&L t-stat, gross, unsmoothed | 1.30 | 1.25 |
| Sharpe, gross, best-net half-life | 0.48 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.31 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.48 | **0.50** | 0.03 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.43 | 0.42 | 0.05 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.01 | 0.06 | -0.03 | 0.01 | -0.03 | 0.02 | 0.03 | 0.02 | 0.02 | -0.02 | -0.05 | -0.03 | -0.11 | 0.02 | 0.02 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.43 | 0.57% | 0.86% | 6.9% |
| 2 | 0.21 | 0.43 | 0.82% | 0.61% | 4.9% |
| 5 | 0.21 | 0.41 | 0.80% | 0.52% | 4.1% |
| 10 | 0.23 | 0.42 | 0.85% | 0.46% | 3.6% |
| 20 | 0.28 | 0.46 | 0.97% | 0.40% | 3.2% |
| 40 | 0.30 | 0.48 | 0.95% | 0.35% | 2.7% |
| 60 | 0.26 | 0.45 | 0.78% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.14 | -0.14 | -0.17 | -0.17 | -0.20 | -0.18 | -0.17 | -0.13 | -0.11 | -0.13 | -0.09 | -0.11 | -0.12 | -0.09 | -0.10 | -0.08 | -0.06 | -0.10 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.08 | -0.13 | 0.78 | 0.49 | 0.08 | -0.13 |
| 2013 | -0.52 | -0.44 | -0.70 | -0.77 | -1.17 | -0.44 | -0.70 |
| 2014 | 0.06 | 0.25 | 0.00 | 0.64 | 0.23 | 0.25 | 0.00 |
| 2015 | -0.61 | -0.20 | -0.36 | -0.49 | -0.78 | -0.20 | -0.36 |
| 2016 | -0.49 | 0.71 | 0.53 | 0.13 | -0.16 | 0.71 | 0.53 |
| 2017 | -0.02 | 1.84 | 1.66 | 1.88 | 1.62 | 1.84 | 1.66 |
| 2018 | -0.05 | -0.38 | -0.53 | -0.28 | -0.51 | -0.38 | -0.53 |
| 2019 | 0.34 | 0.98 | 0.80 | -1.11 | -1.40 | 0.98 | 0.80 |
| 2020 | 0.22 | 1.55 | 1.38 | 1.54 | 1.31 | 1.55 | 1.38 |
| 2021 | -0.30 | -0.01 | -0.20 | 1.23 | 0.95 | -0.01 | -0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.48

- Top 1% of name-days: 413% of the gross P&L (38% of the absolute contributions); top 10 names: 173%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.31% against 1.55%).
- Against the market: long side 2.13% a year (Sharpe 0.60), short side -0.59% (Sharpe -0.29; positive = its names lagged the market); long share 138%. Raw: long 10.00%, short -8.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 100% | 1.55% | 0.57 | 0.62 |
| mid | 3% | 0.04% | 0.02 | 0.37 |
| high | -2% | -0.04% | -0.29 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TRUP@2014-07-18 | TRUP | 0.347% | 22.4% | 945 |
| PJC@2004-01-02 | PIPR | 0.283% | 18.3% | 2517 |
| TNET@2014-03-27 | TNET | 0.277% | 17.9% | 1700 |
| FCNCA@2004-01-02 | FCNCA | 0.274% | 17.7% | 2517 |
| SCSS@2004-01-02 | SNBR | 0.270% | 17.4% | 2517 |
| PNK@2004-01-02 |  | 0.265% | 17.1% | 1721 |
| CMN@2004-01-02 |  | 0.263% | 17.0% | 2390 |
| GLUU@2007-03-22 |  | 0.248% | 16.0% | 811 |
| CASH@2005-01-12 | CASH | 0.232% | 15.0% | 1257 |
| MDC@2004-01-02 | MDC | 0.228% | 14.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.02690 | 53.6% | 1.4426% | 9.3% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.01641 | 79.9% | 1.3120% | 8.5% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.03304 | -38.1% | -1.2583% | -8.1% |  |
| 2015-07-23 | FTK@2005-07-27 | FTK | 0.02886 | 37.9% | 1.0945% | 7.1% |  |
| 2021-11-05 | BLUE@2013-06-19 | BLUE | 0.02259 | -47.8% | -1.0804% | -7.0% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.01666 | 61.9% | 1.0315% | 6.7% |  |
| 2020-10-29 | CASH@2005-01-12 | CASH | 0.03465 | 25.4% | 0.8802% | 5.7% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.01345 | 65.4% | 0.8799% | 5.7% |  |
| 2021-11-09 | NEWR@2014-12-12 | NEWR | 0.02263 | 38.5% | 0.8719% | 5.6% |  |
| 2017-12-06 | VRA@2010-10-21 | VRA | 0.03100 | 27.7% | 0.8575% | 5.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: 373% of the gross P&L (40% of the absolute contributions); top 10 names: 80%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.57% against 1.69%).
- Against the market: long side 2.14% a year (Sharpe 0.50), short side -0.48% (Sharpe -0.19; positive = its names lagged the market); long share 129%. Raw: long 10.03%, short -8.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 1.46% | 0.45 | 0.63 |
| mid | 13% | 0.23% | 0.09 | 0.37 |
| high | -0% | -0.00% | -0.28 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PNK@2004-01-02 |  | 0.352% | 20.9% | 1443 |
| GLUU@2007-03-22 | GLUU | 0.346% | 20.5% | 652 |
| NEWR@2014-12-12 | NEWR | 0.332% | 19.7% | 706 |
| TNET@2014-03-27 | TNET | 0.330% | 19.6% | 1700 |
| FTK@2005-07-27 | FTK | -0.286% | -17.0% | 1371 |
| MNK@2013-07-01 | MNK | -0.286% | -16.9% | 17 |
| WK@2014-12-12 | WK | 0.285% | 16.9% | 710 |
| CMN@2004-01-02 |  | 0.283% | 16.8% | 2338 |
| DDS@2004-01-02 | DDS | -0.277% | -16.4% | 501 |
| FCNCA@2004-01-02 | FCNCA | 0.270% | 16.0% | 2349 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-09 | NEWR@2014-12-12 | NEWR | 0.06438 | 38.5% | 2.4800% | 14.7% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.03966 | 53.6% | 2.1268% | 12.6% |  |
| 2015-07-23 | FTK@2005-07-27 | FTK | 0.03536 | 37.9% | 1.3409% | 8.0% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.03397 | -38.1% | -1.2937% | -7.7% |  |
| 2017-10-23 | AIMT@2015-08-06 | AIMT | 0.04441 | 28.4% | 1.2600% | 7.5% |  |
| 2012-10-01 | CRDN@2004-01-02 | CRDN | 0.02764 | 43.1% | 1.1923% | 7.1% |  |
| 2020-10-29 | CASH@2005-01-12 | CASH | 0.04566 | 25.4% | 1.1598% | 6.9% |  |
| 2017-12-01 | EGBN@2004-01-02 | EGBN | 0.04670 | -24.5% | -1.1437% | -6.8% |  |
| 2020-11-06 | GLUU@2007-03-22 | GLUU | 0.04026 | 27.3% | 1.0991% | 6.5% |  |
| 2018-08-09 | TTGT@2007-05-17 | TTGT | 0.06044 | -16.9% | -1.0240% | -6.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | -0.31 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **85,262**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
