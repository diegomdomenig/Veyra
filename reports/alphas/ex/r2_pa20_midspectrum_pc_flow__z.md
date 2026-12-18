# r2_pa20_midspectrum_pc_flow__z

PA20 with loadings per unit of the stock's sd (correlation loadings, no tilt to volatile names).

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.04** |
| Sharpe, gross, unsmoothed | -0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.08 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.11 / -0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1417% / 16% / 60% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.31 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.01 |
| Sharpe, net, traded one session later | -0.93 |
| Sharpe, net of the cost model ($100M) | -2.79 |
| annual return, net of 5 bps | -1.82% |
| daily turnover | 13.0% |
| cost-model cost a year | 4.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.13% / 0.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.44 | -0.45 |
| residual Sharpe after momentum and reversal | 0.08 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.07 |
| rank IC x 100 | -0.02 | -0.04 |
| IC t-stat | -0.31 | -0.62 |
| P&L t-stat, gross, unsmoothed | -1.45 | -1.55 |
| Sharpe, gross, best-net half-life | 0.04 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.01 | -0.86 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.04 | **0.08** | 0.17 | -0.12 | 0.25 |
| unsmoothed (h0) | -0.44 | -0.17 | -0.02 | -0.13 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.17 | 0.03 | 0.02 | -0.05 | -0.07 | 0.41 | 0.21 | 0.08 | 0.23 | -0.13 | -0.21 | -0.10 | -0.12 | 0.08 | 0.27 | -1.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.76 | -0.44 | -12.76% | 11.88% | 94.3% |
| 2 | -5.11 | -0.57 | -8.29% | 7.12% | 56.5% |
| 5 | -3.65 | -0.52 | -6.00% | 4.90% | 38.9% |
| 10 | -2.84 | -0.47 | -4.59% | 3.59% | 28.5% |
| 20 | -2.04 | -0.31 | -3.36% | 2.61% | 20.7% |
| 40 | -1.36 | -0.11 | -2.36% | 1.92% | 15.3% |
| 60 | -1.01 | 0.04 | -1.82% | 1.64% | 13.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.07 | -0.01 | -0.05 | -0.06 | 0.03 | 0.01 | -0.07 | -0.01 | 0.06 | 0.05 | -0.01 | 0.01 | 0.08 | 0.11 | 0.08 | 0.07 | 0.07 | -0.07 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 0.08 | -1.21 | -0.63 | -12.87 | 0.08 | -1.21 |
| 2013 | -0.04 | 0.97 | -0.39 | -0.66 | -13.31 | 0.97 | -0.39 |
| 2014 | 0.19 | 0.66 | -0.67 | 1.15 | -10.30 | 0.66 | -0.67 |
| 2015 | 0.10 | 0.67 | -0.50 | 0.28 | -9.13 | 0.67 | -0.50 |
| 2016 | -0.02 | -1.48 | -2.87 | -1.03 | -10.19 | -1.48 | -2.87 |
| 2017 | -0.02 | 0.26 | -1.14 | -0.34 | -11.06 | 0.26 | -1.14 |
| 2018 | -0.21 | 2.01 | 0.89 | -1.39 | -11.49 | 2.01 | 0.89 |
| 2019 | 0.16 | -0.50 | -1.55 | 1.32 | -8.21 | -0.50 | -1.55 |
| 2020 | -0.35 | -1.12 | -1.77 | -1.81 | -6.48 | -1.12 | -1.77 |
| 2021 | 0.09 | -0.03 | -0.86 | -0.10 | -6.59 | -0.03 | -0.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.04

- Top 1% of name-days: -1417% of the gross P&L (16% of the absolute contributions); top 10 names: 60%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.20% against 0.07%).
- Against the market: long side -0.13% a year (Sharpe -0.10), short side 0.21% (Sharpe 0.19; positive = its names lagged the market); long share -165%. Raw: long 7.73%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 306% | 0.22% | 0.22 | 0.35 |
| mid | 236% | 0.17% | 0.17 | 0.34 |
| high | -442% | -0.31% | -0.33 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.060% | 84.7% | 2283 |
| DVAX@2004-02-19 | DVAX | 0.051% | 72.5% | 996 |
| SDRL@2010-04-15 | SDRL | 0.049% | 69.9% | 1150 |
| SRNE@2013-10-25 | SRNE | -0.044% | -62.1% | 875 |
| CLN@2004-01-02 | CLSN | -0.044% | -61.7% | 20 |
| MRTX@2013-07-15 | MRTX | 0.043% | 61.1% | 1107 |
| ATOS@2012-11-08 | ATOS | -0.038% | -53.4% | 17 |
| TWST@2018-10-31 | TWST | -0.037% | -52.5% | 459 |
| MVIS@2004-01-02 | MVIS | 0.036% | 51.6% | 228 |
| PACB@2010-10-27 | PACB | -0.036% | -50.4% | 876 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00511 | 68.6% | 0.3506% | 49.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00421 | -81.2% | -0.3416% | -48.5% | yes |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.00683 | 43.1% | -0.2942% | -41.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00099 | 295.4% | -0.2934% | -41.6% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00740 | 37.8% | 0.2794% | 39.6% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | 0.00874 | 31.8% | 0.2783% | 39.5% |  |
| 2021-06-09 | IPOC@2020-06-12 | CLOV | 0.01150 | -23.6% | -0.2716% | -38.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00177 | 134.8% | 0.2383% | 33.8% |  |
| 2019-08-13 | BE@2018-07-25 | BE | -0.00557 | -42.5% | 0.2369% | 33.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00084 | 281.1% | 0.2369% | 33.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.44

- Top 1% of name-days: 75% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe -0.40 (return a year -0.57% against -0.63%).
- Against the market: long side -0.51% a year (Sharpe -0.58), short side -0.13% (Sharpe -0.14; positive = its names lagged the market); long share 80%. Raw: long 7.37%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -41% | 0.26% | 0.31 | 0.34 |
| mid | 72% | -0.46% | -0.54 | 0.33 |
| high | 69% | -0.44% | -0.58 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.043% | 6.7% | 1501 |
| ICPT@2012-10-11 | ICPT | -0.032% | 5.0% | 2008 |
| GME@2004-01-02 | GME | 0.030% | -4.8% | 2279 |
| OSTK@2004-01-02 | OSTK | 0.030% | -4.7% | 2171 |
| CVNA@2017-04-28 | CVNA | -0.030% | 4.7% | 900 |
| NVAX@2004-01-02 | NVAX | 0.029% | -4.6% | 955 |
| RVNC@2014-02-06 | RVNC | -0.029% | 4.6% | 1509 |
| SNCR@2006-06-15 | SNCR | 0.027% | -4.3% | 1602 |
| CUTR@2004-03-31 | CUTR | -0.027% | 4.3% | 1005 |
| AVD@2004-01-02 | AVD | 0.027% | -4.2% | 2118 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00062 | 281.1% | -0.1757% | 2.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00066 | 230.9% | -0.1514% | 2.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00088 | 170.8% | -0.1511% | 2.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00099 | 151.2% | -0.1500% | 2.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00087 | 168.1% | -0.1469% | 2.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00095 | 130.4% | -0.1236% | 1.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00082 | 124.5% | -0.1018% | 1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00072 | 134.8% | 0.0971% | -1.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00100 | 96.0% | 0.0962% | -1.5% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00111 | -82.8% | 0.0922% | -1.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.01 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **36,934**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
