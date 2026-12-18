# r2_xs19_ea_drift_short_response__base_hold63

Control for __disagree_hold63: the plain surprise drift from a+3, held flat 63 sessions.

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.22 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -100% / 14% / 28% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.84 |
| IC t-stat (Newey-West, 10 lags) | 5.52 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0064 / 5.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / 0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.27 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.31 | 0.20 |
| residual Sharpe after momentum and reversal | 0.22 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.32 |
| rank IC x 100 | 0.54 | 0.62 |
| IC t-stat | 5.52 | 5.50 |
| P&L t-stat, gross, unsmoothed | 0.98 | 0.62 |
| Sharpe, gross, best-net half-life | 0.46 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.46 | **0.22** | 0.48 | 0.03 | 0.60 |
| unsmoothed (h0) | 0.31 | -0.03 | 0.49 | 0.04 | 0.62 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.17 | 0.18 | 0.04 | -0.05 | 0.08 | 0.69 | -0.06 | 0.48 | 0.10 | -0.42 | -0.42 | -0.24 | -0.30 | 0.54 | 0.73 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.31 | -0.24% | 0.86% | 6.8% |
| 2 | 0.02 | 0.32 | 0.04% | 0.61% | 4.8% |
| 5 | 0.09 | 0.36 | 0.25% | 0.50% | 4.0% |
| 10 | 0.15 | 0.40 | 0.43% | 0.43% | 3.4% |
| 20 | 0.22 | 0.43 | 0.61% | 0.37% | 2.9% |
| 40 | 0.25 | 0.45 | 0.72% | 0.32% | 2.5% |
| 60 | 0.27 | 0.46 | 0.77% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.51 | 0.53 | 0.53 | 0.54 | 0.54 | 0.53 | 0.54 | 0.54 | 0.52 | 0.51 | 0.52 | 0.53 | 0.51 | 0.52 | 0.52 | 0.52 | 0.52 | 0.52 | 0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 0.32 | 0.04 | 0.77 | 0.20 | 0.32 | 0.04 |
| 2013 | 0.09 | -1.33 | -1.72 | -1.00 | -1.83 | -1.33 | -1.72 |
| 2014 | 0.44 | 1.63 | 1.19 | 0.54 | -0.27 | 1.63 | 1.19 |
| 2015 | 1.11 | 1.63 | 1.42 | 1.51 | 1.11 | 1.63 | 1.42 |
| 2016 | 0.12 | -1.37 | -1.57 | -1.38 | -1.77 | -1.37 | -1.57 |
| 2017 | 0.95 | 1.13 | 0.87 | 1.97 | 1.40 | 1.13 | 0.87 |
| 2018 | 0.59 | 1.40 | 1.15 | 0.69 | -0.01 | 1.40 | 1.15 |
| 2019 | 0.16 | -0.57 | -0.79 | -1.17 | -1.59 | -0.57 | -0.79 |
| 2020 | 0.45 | 0.98 | 0.86 | 0.27 | 0.06 | 0.98 | 0.86 |
| 2021 | 1.13 | 0.75 | 0.58 | 1.37 | 0.96 | 0.75 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.46

- Top 1% of name-days: -100% of the gross P&L (14% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.48% against 1.32%).
- Against the market: long side 1.30% a year (Sharpe 0.68), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 99%. Raw: long 9.17%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.11% | 0.12 | 0.29 |
| mid | 62% | 0.82% | 0.63 | 0.34 |
| high | 29% | 0.39% | 0.24 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.085% | -6.5% | 2256 |
| NFLX@2004-01-02 | NFLX | 0.056% | 4.3% | 2517 |
| DXCM@2005-04-14 | DXCM | 0.055% | 4.2% | 2429 |
| FTNT@2009-11-18 | FTNT | 0.053% | 4.0% | 2371 |
| HUBS@2014-10-09 | HUBS | 0.052% | 3.9% | 1546 |
| EPAM@2012-02-08 | EPAM | 0.050% | 3.8% | 2047 |
| VEEV@2013-10-16 | VEEV | 0.049% | 3.7% | 1783 |
| TRUP@2014-07-18 | TRUP | 0.047% | 3.6% | 921 |
| ANET@2014-06-06 | ANET | 0.045% | 3.4% | 1609 |
| SPSC@2010-04-22 | SPSC | 0.044% | 3.3% | 1485 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00205 | 103.9% | -0.2135% | -1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00145 | 134.8% | -0.1955% | -1.5% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00259 | -69.4% | -0.1794% | -1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00115 | 151.2% | -0.1736% | -1.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00197 | -84.5% | 0.1666% | 1.3% | yes |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00225 | -69.6% | 0.1564% | 1.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00143 | 108.0% | -0.1544% | -1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00051 | 295.4% | -0.1505% | -1.1% |  |
| 2012-07-27 | GDOT@2010-07-22 | GDOT | 0.00242 | -61.1% | -0.1477% | -1.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00159 | 87.7% | -0.1394% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: -180% of the gross P&L (15% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.07% against 0.87%).
- Against the market: long side 1.14% a year (Sharpe 0.61), short side -0.28% (Sharpe -0.19; positive = its names lagged the market); long share 133%. Raw: long 9.01%, short -8.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.11% | 0.11 | 0.30 |
| mid | 66% | 0.58% | 0.43 | 0.33 |
| high | 22% | 0.19% | 0.13 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.101% | -11.5% | 1843 |
| STRP@2013-08-01 |  | -0.059% | -6.7% | 511 |
| NFLX@2004-01-02 | NFLX | 0.056% | 6.4% | 2483 |
| SGMS@2004-01-02 | SGMS | -0.048% | -5.5% | 2319 |
| DXCM@2005-04-14 | DXCM | 0.047% | 5.3% | 2291 |
| SQ@2015-11-19 | SQ | 0.045% | 5.2% | 1101 |
| ASPS@2009-08-10 | ASPS | -0.045% | -5.1% | 1895 |
| ULTI@2004-01-02 |  | 0.044% | 5.0% | 1743 |
| TSRO@2012-06-28 |  | -0.042% | -4.9% | 1299 |
| ESPR@2013-06-26 | ESPR | -0.042% | -4.8% | 1630 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00343 | 98.0% | 0.3363% | 3.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00222 | 151.2% | -0.3357% | -3.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00281 | 103.9% | -0.2925% | -3.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00188 | 134.8% | -0.2537% | -2.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00234 | 108.0% | -0.2527% | -2.9% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00357 | -69.4% | -0.2477% | -2.8% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00339 | 71.5% | -0.2421% | -2.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00190 | 114.4% | -0.2174% | -2.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00254 | 83.0% | -0.2107% | -2.4% |  |
| 2012-07-27 | GDOT@2010-07-22 | GDOT | 0.00330 | -61.1% | -0.2018% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.55 | 0.60 |

## Trials

Trials in this window, every evaluation counted: **35,674**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
