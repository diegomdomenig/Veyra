# r2_fc6_sue_streak__wsum12

Recency-weighted mean sign of the seasonal EPS surprise over 12 quarters (weights 12 for the current quarter down to 1; at least 9); held 60 sessions.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.37 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.59 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -86% / 13% / -14% |
| rank IC (1 session ahead), mean | 0.0063 |
| IC information ratio, annualised | 2.30 |
| IC t-stat (Newey-West, 10 lags) | 6.86 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0065 / 6.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 0.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.25 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.53 | 0.23 |
| residual Sharpe after momentum and reversal | 0.37 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.33 |
| rank IC x 100 | 0.63 | 0.80 |
| IC t-stat | 6.86 | 6.39 |
| P&L t-stat, gross, unsmoothed | 1.74 | 0.70 |
| Sharpe, gross, best-net half-life | 0.54 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.00 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.54 | **0.37** | 0.12 | 0.03 | 0.14 |
| unsmoothed (h0) | 0.53 | 0.32 | 0.18 | 0.04 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.07 | -0.03 | 0.06 | -0.02 | -0.00 | 0.35 | -0.09 | 0.35 | 0.06 | -0.15 | -0.22 | 0.14 | -0.15 | 0.24 | 0.32 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.53 | -0.28% | 0.88% | 7.0% |
| 2 | -0.14 | 0.35 | -0.22% | 0.51% | 4.1% |
| 5 | -0.12 | 0.29 | -0.19% | 0.38% | 3.0% |
| 10 | 0.03 | 0.39 | 0.04% | 0.30% | 2.3% |
| 20 | 0.06 | 0.42 | 0.09% | 0.27% | 2.2% |
| 40 | 0.10 | 0.47 | 0.15% | 0.27% | 2.1% |
| 60 | 0.17 | 0.54 | 0.24% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.63 | 0.60 | 0.57 | 0.53 | 0.51 | 0.52 | 0.53 | 0.51 | 0.51 | 0.50 | 0.49 | 0.51 | 0.51 | 0.50 | 0.49 | 0.48 | 0.48 | 0.47 | 0.45 | 0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.04 | 0.51 | 0.12 | 1.27 | 0.45 | 0.51 | 0.12 |
| 2013 | 0.45 | 0.48 | -0.05 | -0.56 | -1.67 | 0.48 | -0.05 |
| 2014 | 0.42 | 0.65 | 0.22 | 0.24 | -0.82 | 0.65 | 0.22 |
| 2015 | 1.16 | 2.31 | 1.92 | 2.26 | 1.48 | 2.31 | 1.92 |
| 2016 | 0.33 | -0.65 | -1.00 | -0.20 | -0.91 | -0.65 | -1.00 |
| 2017 | 1.20 | 0.66 | 0.28 | 1.36 | 0.54 | 0.66 | 0.28 |
| 2018 | 0.39 | 0.89 | 0.53 | 0.61 | -0.22 | 0.89 | 0.53 |
| 2019 | 0.30 | -0.20 | -0.58 | -0.45 | -1.30 | -0.20 | -0.58 |
| 2020 | -0.01 | -0.72 | -1.06 | -1.04 | -1.49 | -0.72 | -1.06 |
| 2021 | 1.04 | 1.74 | 1.46 | 2.40 | 1.83 | 1.74 | 1.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.54

- Top 1% of name-days: -86% of the gross P&L (13% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 0.81% against 0.76%).
- Against the market: long side 0.66% a year (Sharpe 0.60), short side 0.09% (Sharpe 0.10; positive = its names lagged the market); long share 88%. Raw: long 8.53%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.32% | 0.42 | 0.29 |
| mid | 50% | 0.38% | 0.46 | 0.32 |
| high | 7% | 0.06% | 0.06 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAC@2004-01-02 | BAC | -0.066% | -8.7% | 2517 |
| CRM@2004-06-23 | CRM | -0.051% | -6.8% | 2517 |
| CROX@2006-02-08 | CROX | 0.042% | 5.5% | 2125 |
| GMCR@2004-01-02 |  | 0.041% | 5.4% | 920 |
| NFLX@2004-01-02 | NFLX | 0.040% | 5.3% | 2512 |
| GPS@2004-01-02 | GPS | -0.040% | -5.2% | 2517 |
| W@2014-10-02 | W | -0.037% | -4.9% | 1295 |
| MU@2004-01-02 | MU | -0.037% | -4.9% | 2329 |
| MTD@2004-01-02 | MTD | 0.036% | 4.8% | 2373 |
| GME@2004-01-02 | GME | -0.035% | -4.7% | 2214 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00107 | 171.6% | -0.1833% | -2.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00191 | 87.3% | 0.1665% | 2.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00151 | 101.1% | 0.1531% | 2.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00109 | 130.0% | 0.1413% | 1.9% |  |
| 2012-01-26 | NFLX@2004-01-02 | NFLX | 0.00601 | 22.1% | 0.1326% | 1.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00045 | 295.4% | 0.1319% | 1.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00113 | 112.2% | -0.1272% | -1.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00099 | 121.7% | -0.1207% | -1.6% |  |
| 2012-07-06 | INFA@2004-01-02 | INFA | 0.00418 | -27.6% | -0.1155% | -1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00065 | 172.2% | -0.1116% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.53

- Top 1% of name-days: -85% of the gross P&L (12% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 0.90% against 0.85%).
- Against the market: long side 0.70% a year (Sharpe 0.59), short side 0.13% (Sharpe 0.13; positive = its names lagged the market); long share 84%. Raw: long 8.58%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.37% | 0.45 | 0.29 |
| mid | 28% | 0.24% | 0.28 | 0.32 |
| high | 28% | 0.24% | 0.24 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAC@2004-01-02 | BAC | -0.061% | -7.2% | 2378 |
| GPS@2004-01-02 | GPS | -0.047% | -5.6% | 2385 |
| W@2014-10-02 | W | -0.046% | -5.4% | 1182 |
| CROX@2006-02-08 | CROX | 0.044% | 5.2% | 1915 |
| CRM@2004-06-23 | CRM | -0.043% | -5.1% | 2363 |
| SPWRA@2008-09-30 | SPWR | 0.037% | 4.4% | 2055 |
| MU@2004-01-02 | MU | -0.035% | -4.1% | 2201 |
| UBNT@2011-10-14 | UI | 0.035% | 4.1% | 1933 |
| AMZN@2004-01-02 | AMZN | -0.034% | -4.0% | 2388 |
| CREE@2004-01-02 | WOLF | -0.034% | -4.0% | 2088 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00156 | 130.0% | 0.2031% | 2.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00081 | 230.9% | 0.1877% | 2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00102 | 171.6% | -0.1759% | -2.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00179 | 87.3% | 0.1560% | 1.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00117 | 120.1% | -0.1400% | -1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00085 | 151.2% | -0.1283% | -1.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00114 | 112.2% | -0.1276% | -1.5% |  |
| 2012-07-06 | INFA@2004-01-02 | INFA | 0.00428 | -27.6% | -0.1182% | -1.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00068 | 172.2% | -0.1176% | -1.4% |  |
| 2021-02-08 | APPY@2007-08-28 | RIOT | 0.00291 | 40.2% | 0.1172% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.61 | 0.62 |

## Trials

Trials in this window, every evaluation counted: **48,274**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
