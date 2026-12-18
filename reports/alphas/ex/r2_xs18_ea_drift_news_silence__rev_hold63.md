# r2_xs18_ea_drift_news_silence__rev_hold63

revenue_sue only, catalogue multiplier, held flat 63 sessions.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.45 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.70 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -36% / 14% / 18% |
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 1.98 |
| IC t-stat (Newey-West, 10 lags) | 5.88 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0078 / 6.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.32 |
| annual return, net of 5 bps | 1.44% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.03% / -0.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.45 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.49 | 0.35 |
| residual Sharpe after momentum and reversal | 0.45 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.49 |
| rank IC x 100 | 0.60 | 0.62 |
| IC t-stat | 5.88 | 5.31 |
| P&L t-stat, gross, unsmoothed | 1.49 | 1.08 |
| Sharpe, gross, best-net half-life | 0.62 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.74 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.62 | **0.45** | 0.51 | 0.05 | 0.52 |
| unsmoothed (h0) | 0.49 | 0.25 | 0.53 | 0.06 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.13 | 0.23 | 0.05 | -0.06 | 0.12 | 0.65 | -0.07 | 0.52 | 0.06 | -0.45 | -0.43 | -0.30 | -0.33 | 0.57 | 0.74 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.49 | 0.47% | 0.87% | 6.9% |
| 2 | 0.26 | 0.52 | 0.82% | 0.59% | 4.7% |
| 5 | 0.33 | 0.55 | 1.04% | 0.48% | 3.8% |
| 10 | 0.38 | 0.58 | 1.21% | 0.40% | 3.2% |
| 20 | 0.42 | 0.61 | 1.35% | 0.34% | 2.7% |
| 40 | 0.45 | 0.62 | 1.42% | 0.30% | 2.4% |
| 60 | 0.45 | 0.62 | 1.44% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | 0.60 | 0.59 | 0.58 | 0.57 | 0.58 | 0.58 | 0.57 | 0.57 | 0.56 | 0.56 | 0.55 | 0.56 | 0.54 | 0.54 | 0.55 | 0.56 | 0.56 | 0.58 | 0.57 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 0.39 | 0.12 | 0.13 | -0.42 | 0.39 | 0.12 |
| 2013 | 0.19 | -0.94 | -1.30 | -0.64 | -1.36 | -0.94 | -1.30 |
| 2014 | 0.59 | 1.35 | 1.05 | 1.49 | 0.78 | 1.35 | 1.05 |
| 2015 | 1.02 | 1.51 | 1.30 | 1.70 | 1.36 | 1.51 | 1.30 |
| 2016 | -0.06 | -1.41 | -1.58 | -1.52 | -1.84 | -1.41 | -1.58 |
| 2017 | 1.08 | 2.37 | 2.16 | 2.87 | 2.37 | 2.37 | 2.16 |
| 2018 | 0.76 | 2.00 | 1.80 | 1.47 | 0.88 | 2.00 | 1.80 |
| 2019 | 0.46 | -0.14 | -0.34 | -0.32 | -0.70 | -0.14 | -0.34 |
| 2020 | 0.64 | 1.02 | 0.91 | 0.68 | 0.49 | 1.02 | 0.91 |
| 2021 | 1.05 | 0.36 | 0.22 | 0.16 | -0.13 | 0.36 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.62

- Top 1% of name-days: -36% of the gross P&L (14% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 2.17% against 1.98%).
- Against the market: long side 2.03% a year (Sharpe 0.83), short side -0.06% (Sharpe -0.05; positive = its names lagged the market); long share 103%. Raw: long 9.89%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.07% | 0.06 | 0.29 |
| mid | 71% | 1.40% | 0.93 | 0.34 |
| high | 26% | 0.51% | 0.31 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.105% | -5.3% | 2257 |
| FTNT@2009-11-18 | FTNT | 0.082% | 4.1% | 2372 |
| PANW@2012-07-20 | PANW | 0.074% | 3.7% | 2036 |
| HUBS@2014-10-09 | HUBS | 0.074% | 3.7% | 1547 |
| EPAM@2012-02-08 | EPAM | 0.065% | 3.3% | 2048 |
| NFLX@2004-01-02 | NFLX | 0.063% | 3.2% | 2517 |
| NOW@2012-06-29 | NOW | 0.062% | 3.1% | 2118 |
| DDS@2004-01-02 | DDS | -0.059% | -3.0% | 2517 |
| VEEV@2013-10-16 | VEEV | 0.056% | 2.8% | 1784 |
| TRUP@2014-07-18 | TRUP | 0.055% | 2.8% | 922 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00257 | 103.9% | -0.2667% | -1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00175 | 134.8% | -0.2356% | -1.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00291 | 68.6% | -0.1998% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00188 | 95.2% | -0.1786% | -0.9% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00252 | -69.4% | -0.1749% | -0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00094 | 170.8% | -0.1613% | -0.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00172 | 92.7% | -0.1597% | -0.8% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | 0.00299 | -50.7% | -0.1517% | -0.8% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00228 | 65.0% | 0.1478% | 0.7% |  |
| 2012-07-27 | GDOT@2010-07-22 | GDOT | 0.00234 | -61.1% | -0.1431% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: -63% of the gross P&L (15% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.80% against 1.59%).
- Against the market: long side 1.79% a year (Sharpe 0.74), short side -0.21% (Sharpe -0.14; positive = its names lagged the market); long share 113%. Raw: long 9.65%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.05% | -0.04 | 0.30 |
| mid | 85% | 1.35% | 0.88 | 0.34 |
| high | 18% | 0.29% | 0.18 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.122% | -7.7% | 1845 |
| FTNT@2009-11-18 | FTNT | 0.074% | 4.6% | 2321 |
| PANW@2012-07-20 | PANW | 0.069% | 4.3% | 1979 |
| SGMS@2004-01-02 | SGMS | -0.061% | -3.8% | 2319 |
| NOW@2012-06-29 | NOW | 0.061% | 3.8% | 2076 |
| NFLX@2004-01-02 | NFLX | 0.056% | 3.5% | 2483 |
| EPAM@2012-02-08 | EPAM | 0.053% | 3.3% | 1971 |
| HUBS@2014-10-09 | HUBS | 0.052% | 3.3% | 1509 |
| ULTI@2004-01-02 |  | 0.051% | 3.2% | 1744 |
| PFPT@2012-04-20 |  | 0.045% | 2.8% | 1796 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00399 | 103.9% | -0.4151% | -2.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00224 | 170.8% | -0.3833% | -2.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00361 | 98.0% | 0.3538% | 2.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00241 | 134.8% | -0.3244% | -2.0% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00372 | -69.4% | -0.2581% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00147 | 168.1% | -0.2476% | -1.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00238 | 92.7% | -0.2207% | -1.4% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00227 | 85.3% | 0.1932% | 1.2% |  |
| 2017-06-19 | CLVS@2011-11-16 | CLVS | 0.00402 | 46.5% | 0.1872% | 1.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00274 | 67.9% | -0.1858% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.61 | 0.74 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **28,506**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
