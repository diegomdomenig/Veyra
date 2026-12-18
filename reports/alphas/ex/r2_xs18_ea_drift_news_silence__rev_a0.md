# r2_xs18_ea_drift_news_silence__rev_a0

revenue_sue only, entry at a, catalogue multiplier (SIL by 15:30 of a).

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.46 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.73 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -35% / 15% / 13% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.76 |
| IC t-stat (Newey-West, 10 lags) | 5.13 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0061 / 4.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.32 |
| annual return, net of 5 bps | 1.51% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.12% / -0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.48 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.43 | 0.37 |
| residual Sharpe after momentum and reversal | 0.46 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.53 |
| rank IC x 100 | 0.43 | 0.46 |
| IC t-stat | 5.13 | 4.70 |
| P&L t-stat, gross, unsmoothed | 1.29 | 1.13 |
| Sharpe, gross, best-net half-life | 0.64 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.74 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.64 | **0.46** | 0.53 | 0.06 | 0.53 |
| unsmoothed (h0) | 0.43 | 0.17 | 0.49 | 0.06 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.13 | 0.22 | 0.05 | -0.06 | 0.11 | 0.66 | -0.09 | 0.52 | 0.07 | -0.44 | -0.42 | -0.30 | -0.32 | 0.57 | 0.74 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.43 | -1.04% | 2.23% | 17.7% |
| 2 | -0.08 | 0.43 | -0.27% | 1.44% | 11.4% |
| 5 | 0.13 | 0.51 | 0.42% | 0.98% | 7.8% |
| 10 | 0.30 | 0.58 | 0.97% | 0.66% | 5.2% |
| 20 | 0.40 | 0.62 | 1.31% | 0.45% | 3.6% |
| 40 | 0.45 | 0.63 | 1.48% | 0.35% | 2.8% |
| 60 | 0.46 | 0.64 | 1.51% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.44 | 0.43 | 0.43 | 0.46 | 0.50 | 0.47 | 0.48 | 0.49 | 0.48 | 0.47 | 0.47 | 0.47 | 0.45 | 0.44 | 0.42 | 0.40 | 0.41 | 0.43 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 0.53 | 0.24 | -0.44 | -1.73 | 0.53 | 0.24 |
| 2013 | 0.01 | -1.07 | -1.47 | -1.27 | -2.69 | -1.07 | -1.47 |
| 2014 | 0.41 | 1.52 | 1.20 | 0.75 | -0.63 | 1.52 | 1.20 |
| 2015 | 0.54 | 1.60 | 1.39 | 0.71 | -0.11 | 1.60 | 1.39 |
| 2016 | 0.10 | -1.38 | -1.56 | -2.00 | -2.74 | -1.38 | -1.56 |
| 2017 | 0.73 | 2.43 | 2.21 | 2.74 | 1.77 | 2.43 | 2.21 |
| 2018 | 0.58 | 2.25 | 2.04 | 1.42 | 0.39 | 2.25 | 2.04 |
| 2019 | 0.49 | -0.08 | -0.29 | 0.44 | -0.41 | -0.08 | -0.29 |
| 2020 | 0.55 | 1.04 | 0.94 | 1.30 | 0.89 | 1.04 | 0.94 |
| 2021 | 0.73 | 0.09 | -0.05 | 0.05 | -0.50 | 0.09 | -0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.64

- Top 1% of name-days: -35% of the gross P&L (15% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 2.33% against 2.08%).
- Against the market: long side 2.12% a year (Sharpe 0.85), short side -0.05% (Sharpe -0.04; positive = its names lagged the market); long share 102%. Raw: long 9.99%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.26% | 0.22 | 0.30 |
| mid | 70% | 1.45% | 0.93 | 0.34 |
| high | 18% | 0.38% | 0.23 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.167% | -8.0% | 2259 |
| FTNT@2009-11-18 | FTNT | 0.075% | 3.6% | 2374 |
| HUBS@2014-10-09 | HUBS | 0.070% | 3.3% | 1549 |
| PANW@2012-07-20 | PANW | 0.069% | 3.3% | 2038 |
| EPAM@2012-02-08 | EPAM | 0.064% | 3.1% | 2050 |
| VEEV@2013-10-16 | VEEV | 0.056% | 2.7% | 1786 |
| DXCM@2005-04-14 | DXCM | 0.055% | 2.7% | 2432 |
| DVAX@2004-02-19 | DVAX | 0.055% | 2.6% | 994 |
| SGMS@2004-01-02 | SGMS | -0.054% | -2.6% | 2517 |
| TRUP@2014-07-18 | TRUP | 0.053% | 2.5% | 924 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00375 | 134.8% | -0.5053% | -2.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00375 | 92.7% | -0.3476% | -1.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00485 | 68.6% | -0.3330% | -1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00311 | 103.9% | -0.3235% | -1.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00376 | 67.9% | -0.2554% | -1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00253 | 95.2% | -0.2413% | -1.2% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00379 | -60.0% | 0.2272% | 1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00120 | 170.8% | -0.2050% | -1.0% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00357 | 57.4% | -0.2049% | -1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00121 | 168.1% | -0.2039% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: -35% of the gross P&L (19% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.67% against 1.44%).
- Against the market: long side 1.23% a year (Sharpe 0.46), short side 0.19% (Sharpe 0.09; positive = its names lagged the market); long share 87%. Raw: long 9.11%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.63% | 0.49 | 0.30 |
| mid | 61% | 0.88% | 0.53 | 0.33 |
| high | -5% | -0.08% | -0.04 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.316% | -21.9% | 1298 |
| ACIA@2016-05-13 |  | 0.088% | 6.1% | 640 |
| LULU@2007-07-30 | LULU | 0.085% | 5.9% | 1594 |
| ZS@2018-03-16 | ZS | -0.085% | -5.9% | 421 |
| DOMO@2018-06-29 | DOMO | 0.084% | 5.8% | 379 |
| BBBY@2004-01-02 | BBBY | -0.081% | -5.6% | 1406 |
| CMTL@2004-01-02 | CMTL | -0.077% | -5.3% | 1600 |
| ORCL@2004-01-02 | ORCL | -0.072% | -5.0% | 1608 |
| APPY@2007-08-28 | RIOT | -0.070% | -4.8% | 158 |
| PRGS@2004-01-02 | PRGS | -0.069% | -4.8% | 1600 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00667 | 134.8% | -0.8999% | -6.3% |  |
| 2021-01-14 | ACIA@2016-05-13 | ACIA | 0.02450 | 31.5% | 0.7706% | 5.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00798 | 92.7% | -0.7396% | -5.1% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.01097 | 57.4% | -0.6297% | -4.4% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00897 | 51.1% | -0.4581% | -3.2% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.02913 | 14.1% | -0.4096% | -2.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00405 | 98.0% | 0.3967% | 2.8% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.01348 | 28.1% | -0.3785% | -2.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00206 | 168.1% | -0.3456% | -2.4% |  |
| 2021-01-14 | GME@2004-01-02 | GME | -0.01103 | 27.1% | -0.2989% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.49 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **27,918**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
