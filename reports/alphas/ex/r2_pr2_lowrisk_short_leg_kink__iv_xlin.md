# r2_pr2_lowrisk_short_leg_kink__iv_xlin

iv63 hinge after removing the linear iv63 percentile: convexity only.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.22** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.16 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -723% / 14% / -85% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.91 |
| IC t-stat (Newey-West, 10 lags) | 2.88 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / -0.13% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.34 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.09 | 0.05 |
| residual Sharpe after momentum and reversal | 0.16 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.53 |
| rank IC x 100 | 0.24 | 0.22 |
| IC t-stat | 2.88 | 2.37 |
| P&L t-stat, gross, unsmoothed | -0.28 | 0.14 |
| Sharpe, gross, best-net half-life | 0.22 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.22 | **0.16** | 0.01 | 0.03 | 0.00 |
| unsmoothed (h0) | -0.09 | -0.14 | 0.05 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.07 | -0.44 | 0.16 | 0.03 | -0.33 | -0.02 | -0.07 | 0.07 | 0.19 | -0.05 | 0.07 | 0.34 | 0.16 | -0.05 | 0.37 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | -0.09 | -1.39% | 0.97% | 7.7% |
| 2 | -0.52 | -0.03 | -0.92% | 0.62% | 4.9% |
| 5 | -0.43 | -0.00 | -0.77% | 0.51% | 4.0% |
| 10 | -0.35 | 0.03 | -0.64% | 0.44% | 3.5% |
| 20 | -0.23 | 0.10 | -0.44% | 0.39% | 3.1% |
| 40 | -0.11 | 0.19 | -0.22% | 0.35% | 2.7% |
| 60 | -0.06 | 0.22 | -0.13% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.25 | 0.24 | 0.25 | 0.26 | 0.27 | 0.26 | 0.26 | 0.26 | 0.26 | 0.25 | 0.24 | 0.24 | 0.23 | 0.22 | 0.23 | 0.24 | 0.22 | 0.22 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 1.81 | 1.40 | 2.14 | 1.15 | 1.81 | 1.40 |
| 2013 | 0.22 | 1.00 | 0.65 | 0.71 | -0.20 | 1.00 | 0.65 |
| 2014 | 0.08 | -0.12 | -0.41 | 0.09 | -0.67 | -0.12 | -0.41 |
| 2015 | 0.01 | -0.03 | -0.35 | 0.69 | -0.10 | -0.03 | -0.35 |
| 2016 | 0.07 | -0.32 | -0.60 | -1.32 | -1.94 | -0.32 | -0.60 |
| 2017 | 0.07 | -0.36 | -0.66 | -1.81 | -2.55 | -0.36 | -0.66 |
| 2018 | 0.06 | 0.71 | 0.38 | 0.22 | -0.71 | 0.71 | 0.38 |
| 2019 | 0.34 | -0.95 | -1.27 | -0.55 | -1.38 | -0.95 | -1.27 |
| 2020 | 0.33 | 0.14 | -0.17 | -1.09 | -1.76 | 0.14 | -0.17 |
| 2021 | 0.78 | 0.66 | 0.49 | 0.63 | 0.23 | 0.66 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.22

- Top 1% of name-days: -723% of the gross P&L (14% of the absolute contributions); top 10 names: -85%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.84% against 0.45%).
- Against the market: long side 0.56% a year (Sharpe 0.57), short side -0.13% (Sharpe -0.07; positive = its names lagged the market); long share 132%. Raw: long 8.43%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 104% | 0.47% | 0.37 | 0.33 |
| mid | 19% | 0.09% | 0.08 | 0.34 |
| high | -23% | -0.10% | -0.10 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.071% | -15.8% | 519 |
| AVII@2004-01-02 | SRPT | -0.049% | -10.9% | 2282 |
| SPWRA@2008-09-30 | SPWR | -0.048% | -10.7% | 2331 |
| ADPT@2014-06-25 | ADPT | 0.047% | 10.5% | 396 |
| CWEI@2004-01-02 |  | -0.045% | -10.0% | 1340 |
| FLGT@2016-09-29 | FLGT | -0.044% | -9.9% | 396 |
| CVNA@2017-04-28 | CVNA | -0.044% | -9.8% | 857 |
| BE@2018-07-25 | BE | -0.044% | -9.7% | 525 |
| EXAS@2004-01-02 | EXAS | -0.041% | -9.2% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.041% | -9.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00122 | 295.4% | -0.3591% | -8.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00220 | 151.2% | -0.3323% | -7.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00188 | 168.1% | -0.3164% | -7.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00107 | 193.5% | -0.2067% | -4.6% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00209 | 86.9% | -0.1817% | -4.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00124 | 145.0% | -0.1793% | -4.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00157 | 112.4% | -0.1760% | -3.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00143 | 119.6% | 0.1713% | 3.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00162 | 103.9% | -0.1679% | -3.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00168 | 95.2% | -0.1598% | -3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.09

- Top 1% of name-days: 1949% of the gross P&L (13% of the absolute contributions); top 10 names: 260%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.15% against -0.17%).
- Against the market: long side 0.28% a year (Sharpe 0.24), short side -0.46% (Sharpe -0.27; positive = its names lagged the market); long share -149%. Raw: long 8.15%, short -8.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -53% | 0.09% | 0.08 | 0.34 |
| mid | 78% | -0.13% | -0.13 | 0.34 |
| high | 74% | -0.12% | -0.13 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.057% | 34.3% | 2285 |
| EXAS@2004-01-02 | EXAS | -0.052% | 31.2% | 2517 |
| STRP@2013-08-01 |  | -0.047% | 27.9% | 519 |
| SM@2004-01-02 | SM | -0.043% | 25.7% | 2307 |
| TGI@2004-01-02 | TGI | -0.041% | 24.5% | 2517 |
| SKYW@2004-01-02 | SKYW | -0.041% | 24.3% | 2517 |
| HEES@2006-01-31 | HEES | -0.039% | 23.5% | 2412 |
| ACAD@2004-05-27 | ACAD | -0.039% | 23.3% | 2199 |
| LE@2014-04-07 | LE | -0.038% | 23.0% | 1655 |
| CWEI@2004-01-02 |  | -0.037% | 22.0% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00098 | 295.4% | -0.2881% | 17.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00152 | 151.2% | -0.2299% | 13.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00117 | 168.1% | -0.1972% | 11.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00107 | 172.2% | -0.1843% | 11.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00085 | 193.5% | -0.1650% | 9.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00093 | 170.8% | -0.1596% | 9.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00109 | 146.0% | -0.1586% | 9.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00130 | 120.1% | 0.1562% | -9.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00086 | 171.6% | 0.1470% | -8.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00128 | 112.2% | 0.1437% | -8.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.34 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **7,940**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
