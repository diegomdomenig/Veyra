# r2_nw19_news_day_momentum__soft

Main with NMOM over soft-only days (no hard corporate or analyst item), names with 10+ news days.

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.47** |
| Sharpe, gross, unsmoothed | -0.56 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.31 / -0.43 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.49 / -0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -133% / 16% / -11% |
| rank IC (1 session ahead), mean | -0.0072 |
| IC information ratio, annualised | -1.87 |
| IC t-stat (Newey-West, 10 lags) | -6.68 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0072 / -6.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.68 |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -2.15% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.79% / -0.76% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.47 | -0.46 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.56 | -0.58 |
| residual Sharpe after momentum and reversal | -0.31 | -0.59 |
| Sharpe, gross, returns clipped at ±30% | -0.49 | -0.51 |
| rank IC x 100 | -0.72 | -0.83 |
| IC t-stat | -6.68 | -6.29 |
| P&L t-stat, gross, unsmoothed | -1.81 | -1.82 |
| Sharpe, gross, best-net half-life | -0.49 | -0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 | -0.63 |
| best-net half-life | 60 | 60 |
| style R² | 0.54 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.47 | **-0.31** | -0.55 | 0.02 | 0.58 |
| unsmoothed (h0) | -0.56 | -0.43 | -0.56 | 0.01 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.13 | -0.00 | -0.04 | 0.01 | 0.17 | -0.66 | -0.01 | -0.37 | -0.16 | 0.29 | 0.30 | 0.16 | 0.23 | -0.22 | 0.54 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | -0.56 | -3.34% | 1.23% | 9.8% |
| 2 | -0.82 | -0.54 | -2.72% | 0.67% | 5.3% |
| 5 | -0.73 | -0.50 | -2.41% | 0.52% | 4.2% |
| 10 | -0.68 | -0.47 | -2.24% | 0.45% | 3.6% |
| 20 | -0.73 | -0.53 | -2.38% | 0.40% | 3.2% |
| 40 | -0.70 | -0.51 | -2.25% | 0.36% | 2.9% |
| 60 | -0.68 | -0.49 | -2.15% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.72 | -0.71 | -0.70 | -0.71 | -0.71 | -0.71 | -0.70 | -0.71 | -0.71 | -0.70 | -0.71 | -0.70 | -0.69 | -0.70 | -0.69 | -0.69 | -0.68 | -0.68 | -0.66 | -0.66 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.54 | -1.29 | -1.59 | -1.38 | -2.00 | -1.20 | -1.47 |
| 2013 | -0.50 | -0.49 | -0.81 | -0.58 | -1.27 | -0.66 | -0.94 |
| 2014 | -0.60 | -1.63 | -1.99 | -2.16 | -2.91 | -1.19 | -1.51 |
| 2015 | -1.29 | -1.93 | -2.12 | -1.89 | -2.30 | -2.34 | -2.52 |
| 2016 | -0.46 | 0.09 | -0.14 | -0.03 | -0.49 | 0.36 | 0.18 |
| 2017 | -0.63 | -0.11 | -0.40 | -0.60 | -1.20 | -0.29 | -0.57 |
| 2018 | -1.00 | -0.76 | -0.99 | -0.84 | -1.31 | -0.58 | -0.80 |
| 2019 | -0.47 | 0.03 | -0.16 | -0.22 | -0.61 | 0.31 | 0.13 |
| 2020 | -0.80 | 0.39 | 0.23 | 0.52 | 0.20 | -0.22 | -0.36 |
| 2021 | -0.90 | -0.40 | -0.57 | -0.24 | -0.59 | -0.29 | -0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.47

- Top 1% of name-days: -133% of the gross P&L (16% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe -0.49 (return a year -1.56% against -1.55%).
- Against the market: long side -0.63% a year (Sharpe -0.22), short side -0.92% (Sharpe -0.31; positive = its names lagged the market); long share 41%. Raw: long 7.23%, short -8.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | -0.61% | -0.54 | 0.16 |
| mid | 39% | -0.61% | -0.36 | 0.33 |
| high | 21% | -0.33% | -0.17 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.161% | -10.4% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.136% | -8.8% | 985 |
| MU@2004-01-02 | MU | 0.088% | -5.7% | 2517 |
| PTCT@2013-06-20 | PTCT | -0.087% | 5.6% | 1826 |
| MRNA@2018-12-07 | MRNA | 0.084% | -5.4% | 525 |
| SHOP@2015-05-21 | SHOP | -0.080% | 5.2% | 1407 |
| ENPH@2012-03-30 | ENPH | -0.077% | 5.0% | 989 |
| FSLR@2006-11-17 | FSLR | 0.075% | -4.9% | 2442 |
| NVDA@2004-01-02 | NVDA | -0.067% | 4.3% | 2517 |
| WFR@2004-01-02 | SUNE | -0.063% | 4.1% | 671 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00280 | 199.7% | -0.5598% | 3.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00314 | 168.1% | 0.5276% | -3.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00437 | 103.9% | 0.4542% | -2.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00124 | 295.4% | -0.3654% | 2.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00400 | 88.3% | -0.3537% | 2.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00317 | 109.7% | -0.3482% | 2.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00496 | 68.6% | -0.3404% | 2.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00247 | 134.8% | 0.3325% | -2.2% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00446 | 69.6% | -0.3104% | 2.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00295 | 103.9% | 0.3066% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.56

- Top 1% of name-days: -106% of the gross P&L (16% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe -0.55 (return a year -1.79% against -1.85%).
- Against the market: long side -0.80% a year (Sharpe -0.27), short side -1.06% (Sharpe -0.35; positive = its names lagged the market); long share 43%. Raw: long 7.05%, short -8.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | -0.58% | -0.53 | 0.15 |
| mid | 49% | -0.90% | -0.53 | 0.32 |
| high | 20% | -0.37% | -0.18 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.166% | -9.0% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.135% | -7.3% | 985 |
| PTCT@2013-06-20 | PTCT | -0.113% | 6.1% | 1820 |
| MRNA@2018-12-07 | MRNA | 0.102% | -5.5% | 525 |
| FSLR@2006-11-17 | FSLR | 0.084% | -4.5% | 2420 |
| WTW@2004-01-02 | WW | 0.082% | -4.4% | 2123 |
| MU@2004-01-02 | MU | 0.082% | -4.4% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.074% | 4.0% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.074% | 4.0% | 989 |
| SHOP@2015-05-21 | SHOP | -0.073% | 3.9% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00296 | 199.7% | -0.5916% | 3.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00309 | 168.1% | 0.5201% | -2.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00353 | 134.8% | 0.4763% | -2.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00420 | 103.9% | 0.4360% | -2.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00428 | 88.3% | -0.3780% | 2.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00125 | 295.4% | -0.3688% | 2.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00525 | 68.6% | -0.3600% | 1.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00320 | 109.7% | -0.3511% | 1.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00333 | 103.9% | 0.3463% | -1.9% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00479 | 69.6% | -0.3338% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.81 | -0.75 | -0.74 |

## Trials

Trials in this window, every evaluation counted: **71,283**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
