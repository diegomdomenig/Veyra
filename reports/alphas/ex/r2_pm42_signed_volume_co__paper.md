# r2_pm42_signed_volume_co__paper

Paper's literal form: blocks 1-12, plain sign, sum w SV / mean TO.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.04 / -0.31 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.29 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -62% / 15% / 33% |
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 1.00 |
| IC t-stat (Newey-West, 10 lags) | 3.00 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0050 / 3.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.82% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 0.43% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.25 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.02 | 0.02 |
| residual Sharpe after momentum and reversal | -0.04 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.25 |
| rank IC x 100 | 0.50 | 0.71 |
| IC t-stat | 3.00 | 3.36 |
| P&L t-stat, gross, unsmoothed | 0.06 | 0.07 |
| Sharpe, gross, best-net half-life | 0.33 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.91 | 0.90 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **-0.04** | 0.94 | -0.04 | 0.94 |
| unsmoothed (h0) | 0.02 | -0.31 | 0.66 | -0.20 | 0.80 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.16 | 0.20 | 0.01 | -0.04 | 0.00 | 0.92 | 0.01 | 0.37 | 0.19 | -0.35 | -0.38 | -0.30 | -0.30 | 0.27 | 0.91 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.14 | 0.02 | -7.37% | 7.19% | 57.0% |
| 2 | -0.65 | 0.04 | -2.60% | 2.51% | 19.9% |
| 5 | -0.30 | 0.08 | -1.23% | 1.30% | 10.3% |
| 10 | -0.10 | 0.14 | -0.44% | 0.79% | 6.3% |
| 20 | 0.03 | 0.21 | 0.14% | 0.53% | 4.2% |
| 40 | 0.13 | 0.28 | 0.58% | 0.41% | 3.2% |
| 60 | 0.19 | 0.33 | 0.82% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.47 | 0.49 | 0.48 | 0.43 | 0.47 | 0.50 | 0.45 | 0.47 | 0.49 | 0.49 | 0.55 | 0.60 | 0.59 | 0.58 | 0.58 | 0.57 | 0.60 | 0.62 | 0.62 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.07 | -0.12 | -0.76 | -3.69 | 0.07 | -0.12 |
| 2013 | 0.43 | 0.43 | 0.22 | 0.44 | -2.66 | 0.43 | 0.22 |
| 2014 | 0.40 | -0.06 | -0.28 | 0.26 | -2.80 | -0.06 | -0.28 |
| 2015 | 1.26 | 1.17 | 1.04 | 0.68 | -1.18 | 1.17 | 1.04 |
| 2016 | -0.31 | -1.41 | -1.57 | -1.51 | -4.24 | -1.41 | -1.57 |
| 2017 | 0.59 | 1.11 | 0.95 | 0.78 | -1.61 | 1.11 | 0.95 |
| 2018 | 0.83 | 0.72 | 0.56 | 0.77 | -1.58 | 0.72 | 0.56 |
| 2019 | 0.22 | -0.27 | -0.40 | -0.44 | -2.59 | -0.27 | -0.40 |
| 2020 | 0.69 | 0.42 | 0.32 | -0.34 | -1.70 | 0.42 | 0.32 |
| 2021 | 0.75 | 0.95 | 0.81 | 0.48 | -1.72 | 0.95 | 0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: -62% of the gross P&L (15% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 1.26% against 1.45%).
- Against the market: long side 1.05% a year (Sharpe 0.40), short side 0.43% (Sharpe 0.22; positive = its names lagged the market); long share 71%. Raw: long 8.89%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.09% | -0.06 | 0.32 |
| mid | 68% | 0.99% | 0.53 | 0.35 |
| high | 37% | 0.54% | 0.27 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.071% | 4.9% | 2328 |
| AXSM@2015-11-19 | AXSM | 0.069% | 4.8% | 695 |
| GME@2004-01-02 | GME | 0.068% | 4.7% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.067% | 4.6% | 985 |
| PCYC@2004-01-02 |  | 0.053% | 3.7% | 857 |
| BLNK@2018-02-14 | BLNK | 0.048% | 3.3% | 336 |
| SHOP@2015-05-21 | SHOP | 0.047% | 3.2% | 1407 |
| AEGR@2010-10-22 | AEGR | 0.046% | 3.2% | 817 |
| NVDA@2004-01-02 | NVDA | 0.041% | 2.8% | 2517 |
| BVSN@2004-01-02 | BVSN | -0.038% | -2.6% | 231 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00300 | 199.7% | 0.5989% | 4.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00208 | 140.1% | 0.2918% | 2.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00101 | 281.1% | 0.2842% | 2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00153 | 145.0% | 0.2215% | 1.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00185 | 103.9% | 0.1919% | 1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00141 | 134.8% | 0.1903% | 1.3% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00258 | 70.5% | 0.1821% | 1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00101 | 170.8% | -0.1731% | -1.2% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00276 | 61.9% | 0.1710% | 1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00126 | 130.0% | -0.1633% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: -2280% of the gross P&L (13% of the absolute contributions); top 10 names: 351%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.07% against 0.07%).
- Against the market: long side 0.31% a year (Sharpe 0.16), short side -0.21% (Sharpe -0.13; positive = its names lagged the market); long share 316%. Raw: long 8.15%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -559% | -0.37% | -0.32 | 0.32 |
| mid | 565% | 0.38% | 0.26 | 0.34 |
| high | 94% | 0.06% | 0.04 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.082% | 123.0% | 2285 |
| PBYI@2012-10-19 | PBYI | -0.040% | -60.5% | 1951 |
| PCYC@2004-01-02 |  | 0.035% | 52.3% | 857 |
| AXSM@2015-11-19 | AXSM | 0.033% | 49.1% | 695 |
| SPWRA@2008-09-30 | SPWR | 0.033% | 49.1% | 2331 |
| ICPT@2012-10-11 | ICPT | 0.032% | 48.4% | 2014 |
| MBI@2004-01-02 | MBI | -0.032% | -48.4% | 2517 |
| AEGR@2010-10-22 | AEGR | 0.032% | 47.7% | 817 |
| NVAX@2004-01-02 | NVAX | 0.030% | 45.5% | 985 |
| BLNK@2018-02-14 | BLNK | 0.030% | 44.7% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00197 | 199.7% | 0.3940% | 59.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00111 | 295.4% | -0.3266% | -49.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00085 | 281.1% | 0.2391% | 35.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00138 | 140.1% | 0.1935% | 29.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00195 | 95.2% | 0.1861% | 27.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00182 | 96.0% | 0.1748% | 26.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00098 | 172.2% | 0.1688% | 25.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00129 | 130.0% | -0.1682% | -25.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00121 | 134.8% | 0.1625% | 24.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00088 | 171.6% | -0.1508% | -22.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.58 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **37,592**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
