# r2_fc6_sue_streak__frac10

Track record over 10 quarters (at least 8), minus 0.5; held 60 sessions (plateau check between __frac and __frac12).

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -65% / 12% / -4% |
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 2.41 |
| IC t-stat (Newey-West, 10 lags) | 7.08 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 17% |
| event IC (scored names only), mean / t-stat | 0.0070 / 7.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.35% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.02% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.35 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.68 | 0.27 |
| residual Sharpe after momentum and reversal | 0.51 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.48 |
| rank IC x 100 | 0.60 | 0.77 |
| IC t-stat | 7.08 | 6.64 |
| P&L t-stat, gross, unsmoothed | 2.16 | 0.85 |
| Sharpe, gross, best-net half-life | 0.65 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.68 | **0.51** | 0.11 | 0.03 | 0.14 |
| unsmoothed (h0) | 0.68 | 0.51 | 0.11 | 0.03 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.04 | -0.06 | 0.08 | -0.03 | -0.00 | 0.25 | -0.05 | 0.37 | 0.03 | -0.13 | -0.21 | 0.15 | -0.16 | 0.16 | 0.27 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.68 | -0.16% | 0.86% | 6.8% |
| 2 | -0.08 | 0.46 | -0.11% | 0.50% | 4.0% |
| 5 | 0.00 | 0.45 | 0.00% | 0.37% | 2.9% |
| 10 | 0.18 | 0.58 | 0.25% | 0.29% | 2.3% |
| 20 | 0.21 | 0.59 | 0.28% | 0.27% | 2.1% |
| 40 | 0.23 | 0.62 | 0.31% | 0.26% | 2.1% |
| 60 | 0.27 | 0.65 | 0.35% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | 0.58 | 0.55 | 0.51 | 0.50 | 0.51 | 0.53 | 0.51 | 0.51 | 0.49 | 0.49 | 0.50 | 0.49 | 0.49 | 0.48 | 0.47 | 0.47 | 0.47 | 0.46 | 0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.82 | 0.77 | -0.13 | 0.77 | -0.13 | 0.22 | -0.20 |
| 2013 | 0.55 | -0.13 | -1.25 | -0.13 | -1.25 | 0.35 | -0.17 |
| 2014 | 0.30 | -0.33 | -1.35 | -0.33 | -1.35 | 0.18 | -0.25 |
| 2015 | 0.95 | 2.44 | 1.54 | 2.44 | 1.54 | 2.53 | 2.09 |
| 2016 | 0.32 | 0.31 | -0.48 | 0.31 | -0.48 | -0.45 | -0.83 |
| 2017 | 1.16 | 1.57 | 0.68 | 1.57 | 0.68 | 1.45 | 1.05 |
| 2018 | 0.43 | 0.93 | 0.08 | 0.93 | 0.08 | 1.17 | 0.79 |
| 2019 | 0.45 | 0.18 | -0.68 | 0.18 | -0.68 | 0.11 | -0.27 |
| 2020 | 0.04 | -0.59 | -1.17 | -0.59 | -1.17 | -0.09 | -0.47 |
| 2021 | 1.00 | 1.87 | 1.28 | 1.87 | 1.28 | 1.38 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.68

- Top 1% of name-days: -65% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.06% against 0.95%).
- Against the market: long side 0.86% a year (Sharpe 0.81), short side 0.08% (Sharpe 0.09; positive = its names lagged the market); long share 91%. Raw: long 8.74%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.37% | 0.49 | 0.30 |
| mid | 37% | 0.35% | 0.43 | 0.32 |
| high | 24% | 0.23% | 0.27 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAC@2004-01-02 | BAC | -0.066% | -6.9% | 2378 |
| GME@2004-01-02 | GME | -0.056% | -5.9% | 1858 |
| BE@2018-07-25 | BE | 0.048% | 5.1% | 429 |
| CRM@2004-06-23 | CRM | -0.045% | -4.7% | 2363 |
| W@2014-10-02 | W | -0.043% | -4.5% | 1242 |
| CROX@2006-02-08 | CROX | 0.042% | 4.4% | 1975 |
| MU@2004-01-02 | MU | -0.042% | -4.4% | 2201 |
| NFLX@2004-01-02 | NFLX | 0.041% | 4.3% | 2369 |
| UBNT@2011-10-14 | UI | 0.040% | 4.2% | 1993 |
| PAYC@2014-04-15 | PAYC | 0.039% | 4.1% | 1405 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00127 | 130.0% | 0.1657% | 1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00096 | 171.6% | -0.1652% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00071 | 230.9% | 0.1646% | 1.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00188 | 87.3% | 0.1644% | 1.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00128 | 120.1% | -0.1531% | -1.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00147 | 101.1% | 0.1482% | 1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00109 | 134.8% | -0.1476% | -1.5% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00708 | 18.8% | -0.1331% | -1.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00115 | 112.2% | -0.1285% | -1.3% |  |
| 2021-02-08 | APPY@2007-08-28 | RIOT | 0.00311 | 40.2% | 0.1251% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.66 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **30,914**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
