# r2_pm10_jump_mom__decay

Exponentially decayed jump sum, half-life 21 sessions.

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.19** |
| Sharpe, gross, unsmoothed | -0.32 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.07 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.10 / -0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 14% / 74% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.65 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.09 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.32 | -0.31 |
| residual Sharpe after momentum and reversal | -0.07 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.03 |
| rank IC x 100 | -0.07 | -0.02 |
| IC t-stat | -0.65 | -0.20 |
| P&L t-stat, gross, unsmoothed | -0.91 | -0.93 |
| Sharpe, gross, best-net half-life | 0.19 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.19 | **-0.07** | 0.41 | -0.05 | 0.60 |
| unsmoothed (h0) | -0.32 | -0.13 | 0.20 | -0.31 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.16 | 0.18 | -0.00 | -0.01 | -0.00 | 0.74 | 0.06 | 0.20 | 0.18 | -0.25 | -0.31 | -0.32 | -0.15 | 0.16 | 0.63 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | -0.32 | -2.19% | 1.16% | 9.2% |
| 2 | -0.74 | -0.28 | -1.71% | 0.81% | 6.4% |
| 5 | -0.64 | -0.23 | -1.42% | 0.66% | 5.2% |
| 10 | -0.50 | -0.13 | -1.08% | 0.55% | 4.4% |
| 20 | -0.32 | 0.00 | -0.71% | 0.46% | 3.7% |
| 40 | -0.14 | 0.14 | -0.32% | 0.40% | 3.2% |
| 60 | -0.07 | 0.19 | -0.17% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.07 | -0.05 | -0.06 | -0.06 | -0.05 | -0.04 | -0.01 | -0.04 | -0.02 | -0.00 | 0.01 | 0.00 | -0.01 | -0.00 | -0.01 | 0.01 | 0.03 | 0.06 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | 0.21 | -0.07 | -0.69 | -1.48 | 0.21 | -0.07 |
| 2013 | 0.24 | 1.33 | 0.98 | 1.67 | 0.66 | 1.33 | 0.98 |
| 2014 | -0.12 | 0.65 | 0.34 | -0.05 | -0.72 | 0.65 | 0.34 |
| 2015 | 0.33 | 0.03 | -0.19 | 0.73 | 0.02 | 0.03 | -0.19 |
| 2016 | -0.45 | -1.93 | -2.24 | -1.47 | -2.25 | -1.93 | -2.24 |
| 2017 | 0.04 | 0.81 | 0.55 | 0.94 | 0.10 | 0.81 | 0.55 |
| 2018 | 0.18 | 0.46 | 0.20 | -0.08 | -0.90 | 0.46 | 0.20 |
| 2019 | -0.28 | -0.57 | -0.84 | -0.35 | -1.11 | -0.57 | -0.84 |
| 2020 | -0.34 | -0.20 | -0.40 | -1.17 | -1.46 | -0.20 | -0.40 |
| 2021 | -0.11 | 1.39 | 1.14 | -0.83 | -1.40 | 1.39 | 1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.19

- Top 1% of name-days: 7% of the gross P&L (14% of the absolute contributions); top 10 names: 74%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.23% against 0.45%).
- Against the market: long side 0.24% a year (Sharpe 0.17), short side 0.26% (Sharpe 0.20; positive = its names lagged the market); long share 48%. Raw: long 8.04%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.09% | 0.11 | 0.33 |
| mid | 54% | 0.24% | 0.21 | 0.34 |
| high | 25% | 0.11% | 0.09 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.109% | 24.1% | 2285 |
| PRTA@2012-12-21 | PRTA | 0.060% | 13.3% | 1932 |
| INHX@2004-06-04 |  | 0.050% | 11.0% | 40 |
| DFNS@2020-03-23 | IRNT | -0.041% | -9.1% | 42 |
| MSTR@2004-01-02 | MSTR | 0.041% | 9.0% | 2517 |
| OMI@2004-01-02 | OMI | 0.040% | 8.9% | 2367 |
| BLNK@2018-02-14 | BLNK | 0.039% | 8.7% | 336 |
| MARA@2014-07-28 | MARA | 0.037% | 8.3% | 251 |
| PBYI@2012-10-19 | PBYI | -0.034% | -7.5% | 1972 |
| WTW@2004-01-02 | WW | 0.033% | 7.3% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00336 | 140.1% | 0.4707% | 10.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00226 | 199.7% | 0.4517% | 10.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00090 | 295.4% | -0.2655% | -5.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00245 | 103.9% | 0.2546% | 5.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00285 | 85.8% | 0.2446% | 5.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00150 | 134.8% | 0.2024% | 4.5% |  |
| 2020-04-08 | EFC@2010-10-08 | EFC | -0.00257 | 74.7% | -0.1921% | -4.3% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00272 | 61.9% | 0.1682% | 3.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00173 | 95.2% | 0.1650% | 3.7% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.00308 | 52.7% | 0.1623% | 3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.32

- Top 1% of name-days: 111% of the gross P&L (14% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe -0.40 (return a year -0.95% against -0.78%).
- Against the market: long side -0.32% a year (Sharpe -0.25), short side -0.46% (Sharpe -0.30; positive = its names lagged the market); long share 41%. Raw: long 7.52%, short -8.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | -0.21% | -0.21 | 0.33 |
| mid | 25% | -0.19% | -0.18 | 0.34 |
| high | 48% | -0.37% | -0.32 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.129% | -16.5% | 2285 |
| CZR@2004-01-06 | CZR | -0.041% | 5.2% | 2162 |
| TGI@2004-01-02 | TGI | -0.038% | 4.8% | 2517 |
| IRTC@2016-10-20 | IRTC | 0.036% | -4.5% | 1048 |
| PTCT@2013-06-20 | PTCT | -0.034% | 4.4% | 1826 |
| DK@2006-05-04 | DK | 0.034% | -4.3% | 2517 |
| CD@2004-01-02 | CAR | -0.033% | 4.2% | 2517 |
| INHX@2004-06-04 |  | 0.031% | -4.0% | 40 |
| AERI@2013-10-25 | AERI | -0.030% | 3.9% | 1701 |
| ACAD@2004-05-27 | ACAD | 0.029% | -3.8% | 2245 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00272 | 134.8% | 0.3671% | -4.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00286 | 103.9% | 0.2975% | -3.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00211 | 140.1% | 0.2961% | -3.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00100 | 295.4% | -0.2945% | 3.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00154 | 170.8% | -0.2635% | 3.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00130 | 199.7% | 0.2592% | -3.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00272 | 92.7% | 0.2522% | -3.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00099 | 229.0% | 0.2259% | -2.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00179 | 121.7% | -0.2176% | 2.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00229 | -92.8% | 0.2122% | -2.7% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.05 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **618**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
