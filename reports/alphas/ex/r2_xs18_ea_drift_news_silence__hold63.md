# r2_xs18_ea_drift_news_silence__hold63

As main, held flat 63 sessions.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.19 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -105% / 14% / 28% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 1.96 |
| IC t-stat (Newey-West, 10 lags) | 5.90 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0066 / 6.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.18% / 0.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.26 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.32 | 0.22 |
| residual Sharpe after momentum and reversal | 0.19 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.31 |
| rank IC x 100 | 0.57 | 0.64 |
| IC t-stat | 5.90 | 5.76 |
| P&L t-stat, gross, unsmoothed | 1.01 | 0.71 |
| Sharpe, gross, best-net half-life | 0.45 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.45 | **0.19** | 0.48 | 0.03 | 0.59 |
| unsmoothed (h0) | 0.32 | -0.01 | 0.48 | 0.03 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.17 | 0.18 | 0.04 | -0.05 | 0.08 | 0.69 | -0.06 | 0.47 | 0.10 | -0.42 | -0.41 | -0.23 | -0.29 | 0.54 | 0.73 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.32 | -0.22% | 0.87% | 6.9% |
| 2 | 0.01 | 0.32 | 0.04% | 0.61% | 4.8% |
| 5 | 0.08 | 0.35 | 0.22% | 0.50% | 4.0% |
| 10 | 0.14 | 0.39 | 0.40% | 0.43% | 3.4% |
| 20 | 0.20 | 0.43 | 0.57% | 0.37% | 3.0% |
| 40 | 0.24 | 0.44 | 0.66% | 0.32% | 2.6% |
| 60 | 0.25 | 0.45 | 0.70% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.55 | 0.52 | 0.54 | 0.53 | 0.54 | 0.54 | 0.53 | 0.54 | 0.53 | 0.53 | 0.51 | 0.52 | 0.52 | 0.51 | 0.52 | 0.52 | 0.51 | 0.52 | 0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 0.26 | -0.02 | 0.62 | 0.00 | 0.26 | -0.02 |
| 2013 | 0.17 | -1.31 | -1.71 | -0.88 | -1.72 | -1.31 | -1.71 |
| 2014 | 0.47 | 1.59 | 1.14 | 0.51 | -0.30 | 1.59 | 1.14 |
| 2015 | 1.11 | 1.61 | 1.39 | 1.94 | 1.55 | 1.61 | 1.39 |
| 2016 | 0.19 | -1.31 | -1.50 | -1.35 | -1.74 | -1.31 | -1.50 |
| 2017 | 1.04 | 1.09 | 0.83 | 2.07 | 1.51 | 1.09 | 0.83 |
| 2018 | 0.66 | 1.39 | 1.14 | 0.63 | -0.07 | 1.39 | 1.14 |
| 2019 | 0.17 | -0.71 | -0.94 | -1.20 | -1.63 | -0.71 | -0.94 |
| 2020 | 0.42 | 0.93 | 0.81 | 0.20 | -0.01 | 0.93 | 0.81 |
| 2021 | 1.11 | 0.83 | 0.66 | 1.23 | 0.81 | 0.83 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.45

- Top 1% of name-days: -105% of the gross P&L (14% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.43% against 1.26%).
- Against the market: long side 1.18% a year (Sharpe 0.64), short side 0.07% (Sharpe 0.05; positive = its names lagged the market); long share 95%. Raw: long 9.05%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.12% | 0.12 | 0.30 |
| mid | 62% | 0.78% | 0.60 | 0.34 |
| high | 28% | 0.35% | 0.23 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.084% | -6.7% | 2257 |
| DXCM@2005-04-14 | DXCM | 0.054% | 4.3% | 2430 |
| NFLX@2004-01-02 | NFLX | 0.053% | 4.2% | 2517 |
| FTNT@2009-11-18 | FTNT | 0.052% | 4.1% | 2372 |
| EPAM@2012-02-08 | EPAM | 0.049% | 3.9% | 2048 |
| HUBS@2014-10-09 | HUBS | 0.048% | 3.9% | 1547 |
| DVAX@2004-02-19 | DVAX | 0.047% | 3.7% | 986 |
| VEEV@2013-10-16 | VEEV | 0.047% | 3.7% | 1784 |
| TRUP@2014-07-18 | TRUP | 0.045% | 3.6% | 922 |
| ABMD@2004-01-02 | ABMD | 0.044% | 3.5% | 2367 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00201 | 103.9% | -0.2088% | -1.7% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00284 | -69.4% | -0.1970% | -1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00143 | 134.8% | -0.1923% | -1.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00222 | -84.5% | 0.1880% | 1.5% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00061 | 295.4% | -0.1802% | -1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00116 | 151.2% | -0.1750% | -1.4% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00220 | -69.6% | 0.1533% | 1.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00139 | 108.0% | -0.1506% | -1.2% |  |
| 2012-07-27 | GDOT@2010-07-22 | GDOT | 0.00246 | -61.1% | -0.1503% | -1.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00212 | 68.6% | -0.1457% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: -179% of the gross P&L (16% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.11% against 0.90%).
- Against the market: long side 1.03% a year (Sharpe 0.57), short side -0.15% (Sharpe -0.10; positive = its names lagged the market); long share 117%. Raw: long 8.91%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.20% | 0.20 | 0.31 |
| mid | 55% | 0.50% | 0.37 | 0.34 |
| high | 22% | 0.20% | 0.14 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.097% | -10.8% | 1845 |
| STRP@2013-08-01 |  | -0.061% | -6.7% | 512 |
| DXCM@2005-04-14 | DXCM | 0.049% | 5.5% | 2292 |
| ASPS@2009-08-10 | ASPS | -0.049% | -5.4% | 1896 |
| TSRO@2012-06-28 |  | -0.048% | -5.3% | 1300 |
| NFLX@2004-01-02 | NFLX | 0.047% | 5.2% | 2483 |
| ESPR@2013-06-26 | ESPR | -0.044% | -4.9% | 1631 |
| SGMS@2004-01-02 | SGMS | -0.040% | -4.5% | 2319 |
| FLGT@2016-09-29 | FLGT | 0.040% | 4.4% | 392 |
| EPAM@2012-02-08 | EPAM | 0.039% | 4.4% | 1971 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00221 | 151.2% | -0.3344% | -3.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00336 | 98.0% | 0.3294% | 3.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00262 | 121.7% | -0.3184% | -3.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00269 | 103.9% | -0.2797% | -3.1% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00360 | 71.5% | -0.2570% | -2.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00237 | 108.0% | -0.2563% | -2.8% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00361 | -69.4% | -0.2502% | -2.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00181 | 134.8% | -0.2437% | -2.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00203 | 114.4% | -0.2318% | -2.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00243 | 83.0% | -0.2016% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.56 | 0.62 |

## Trials

Trials in this window, every evaluation counted: **26,546**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
