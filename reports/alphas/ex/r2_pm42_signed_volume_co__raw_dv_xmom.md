# r2_pm42_signed_volume_co__raw_dv_xmom

__raw_dv with plain 12-1 momentum regressed out each day.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.25 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.32 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 15% / 35% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.96 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 0.62% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.52 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.16 | 0.36 |
| residual Sharpe after momentum and reversal | 0.25 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.56 |
| rank IC x 100 | 0.17 | 0.37 |
| IC t-stat | 1.96 | 3.14 |
| P&L t-stat, gross, unsmoothed | 0.49 | 1.02 |
| Sharpe, gross, best-net half-life | 0.39 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.39 | **0.25** | 0.25 | -0.02 | 0.33 |
| unsmoothed (h0) | 0.16 | 0.05 | 0.11 | -0.01 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.09 | 0.05 | 0.03 | -0.05 | -0.08 | 0.47 | -0.01 | 0.06 | 0.29 | -0.22 | -0.14 | -0.19 | -0.03 | 0.12 | 0.35 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.79 | 0.16 | -8.81% | 8.81% | 69.9% |
| 2 | -1.84 | 0.13 | -3.34% | 3.33% | 26.4% |
| 5 | -0.90 | 0.15 | -1.75% | 1.78% | 14.1% |
| 10 | -0.48 | 0.18 | -0.94% | 1.06% | 8.4% |
| 20 | -0.23 | 0.24 | -0.45% | 0.67% | 5.3% |
| 40 | -0.05 | 0.32 | -0.10% | 0.49% | 3.9% |
| 60 | 0.05 | 0.39 | 0.10% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.14 | 0.18 | 0.17 | 0.12 | 0.12 | 0.15 | 0.08 | 0.12 | 0.15 | 0.12 | 0.16 | 0.19 | 0.22 | 0.17 | 0.18 | 0.20 | 0.18 | 0.21 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | -0.95 | -1.42 | -1.55 | -9.65 | -0.95 | -1.42 |
| 2013 | 0.10 | -0.17 | -0.71 | -0.48 | -9.16 | -0.17 | -0.71 |
| 2014 | 0.07 | -1.02 | -1.47 | -0.87 | -8.69 | -1.02 | -1.47 |
| 2015 | 0.11 | 0.20 | -0.25 | -0.68 | -7.66 | 0.20 | -0.25 |
| 2016 | -0.17 | -0.22 | -0.58 | 0.58 | -5.50 | -0.22 | -0.58 |
| 2017 | 0.30 | 1.91 | 1.56 | 1.06 | -5.65 | 1.91 | 1.56 |
| 2018 | 0.35 | 0.90 | 0.53 | 0.99 | -5.45 | 0.90 | 0.53 |
| 2019 | 0.20 | -0.54 | -0.93 | -0.08 | -6.86 | -0.54 | -0.93 |
| 2020 | 0.32 | 0.40 | 0.15 | 0.36 | -4.00 | 0.40 | 0.15 |
| 2021 | 0.68 | 2.01 | 1.76 | 1.02 | -2.84 | 2.01 | 1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.39

- Top 1% of name-days: 88% of the gross P&L (15% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.60% against 0.78%).
- Against the market: long side 0.18% a year (Sharpe 0.13), short side 0.62% (Sharpe 0.58; positive = its names lagged the market); long share 22%. Raw: long 8.03%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.25% | 0.27 | 0.33 |
| mid | 24% | 0.18% | 0.18 | 0.34 |
| high | 45% | 0.35% | 0.31 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.090% | 11.7% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.060% | 7.7% | 985 |
| AVII@2004-01-02 | SRPT | 0.056% | 7.2% | 2328 |
| FOSL@2004-01-02 | FOSL | 0.055% | 7.1% | 2053 |
| CWEI@2004-01-02 |  | 0.054% | 7.0% | 1340 |
| SDRL@2010-04-15 | SDRL | -0.050% | -6.4% | 1151 |
| SOLR@2008-07-24 |  | 0.045% | 5.8% | 506 |
| TSRO@2012-06-28 |  | 0.038% | 5.0% | 1407 |
| MRTX@2013-07-15 | MRTX | -0.037% | -4.8% | 1112 |
| BCEI@2011-12-15 |  | -0.037% | -4.8% | 1582 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00300 | 199.7% | 0.5989% | 7.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00216 | 145.0% | -0.3127% | -4.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00104 | 295.4% | -0.3085% | -4.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00176 | 134.8% | 0.2367% | 3.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00267 | 87.3% | -0.2333% | -3.0% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00275 | -74.4% | -0.2044% | -2.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00184 | 110.5% | 0.2031% | 2.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00225 | 88.3% | 0.1987% | 2.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00202 | 95.2% | 0.1923% | 2.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00067 | 281.1% | -0.1889% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: 185% of the gross P&L (13% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.19% against 0.24%).
- Against the market: long side 0.08% a year (Sharpe 0.09), short side 0.18% (Sharpe 0.22; positive = its names lagged the market); long share 32%. Raw: long 7.93%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.03% | 0.03 | 0.33 |
| mid | 69% | 0.17% | 0.20 | 0.34 |
| high | 20% | 0.05% | 0.06 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.047% | 19.3% | 2328 |
| GME@2004-01-02 | GME | 0.039% | 16.2% | 2285 |
| AMC@2013-12-18 | AMC | 0.038% | 15.6% | 1491 |
| SRNE@2013-10-25 | SRNE | 0.035% | 14.3% | 885 |
| MRTX@2013-07-15 | MRTX | -0.034% | -14.0% | 1112 |
| ICPT@2012-10-11 | ICPT | 0.033% | 13.5% | 2014 |
| MBI@2004-01-02 | MBI | -0.033% | -13.5% | 2517 |
| BCEI@2011-12-15 |  | -0.032% | -13.2% | 1582 |
| SOLR@2008-07-24 |  | 0.031% | 12.6% | 506 |
| SDRL@2010-04-15 | SDRL | -0.031% | -12.6% | 1151 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00156 | 199.7% | 0.3110% | 12.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00199 | 95.2% | 0.1892% | 7.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00124 | 145.0% | -0.1799% | -7.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00175 | 96.0% | 0.1683% | 7.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00098 | 168.1% | 0.1641% | 6.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00052 | 295.4% | -0.1550% | -6.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00175 | 87.3% | -0.1526% | -6.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00104 | 146.0% | 0.1519% | 6.3% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00192 | -74.4% | -0.1428% | -5.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00093 | 151.2% | -0.1408% | -5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.24 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **38,040**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
