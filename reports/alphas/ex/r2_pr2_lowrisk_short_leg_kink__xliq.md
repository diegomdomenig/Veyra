# r2_pr2_lowrisk_short_leg_kink__xliq

Main score, neutral also to turnover (liquidity), not residual volatility.

Family PX-R, catalogue idea PR2; neutralisation: industry+style:beta,vol,size,liquidity; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.72 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.88 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -25% / 11% / 5% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 1.81 |
| IC t-stat (Newey-West, 10 lags) | 5.35 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0047 / 5.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.41 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 6.1% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / 0.32% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style:beta,vol,size,liquidity** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.25.

| metric | **industry+style:beta,vol,size,liquidity** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.10 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.83 | 0.10 |
| residual Sharpe after momentum and reversal | 0.72 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.21 |
| rank IC x 100 | 0.47 | 0.78 |
| IC t-stat | 5.35 | 5.62 |
| P&L t-stat, gross, unsmoothed | 2.41 | 0.30 |
| Sharpe, gross, best-net half-life | 0.75 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | -0.12 |
| best-net half-life | 10 | 60 |
| style R² | 0.40 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style:beta,vol,size,liquidity): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.86 | **0.72** | -0.09 | 0.21 | 0.25 |
| unsmoothed (h0) | 0.83 | 0.60 | -0.06 | 0.27 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.23 | -0.29 | -0.01 | 0.01 | -0.08 | -0.32 | -0.25 | -0.08 | -0.17 | 0.17 | 0.26 | 0.32 | 0.13 | -0.17 | 0.40 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | 0.83 | -1.17% | 2.40% | 19.1% |
| 2 | -0.05 | 0.86 | -0.10% | 1.35% | 10.7% |
| 5 | 0.11 | 0.83 | 0.19% | 0.99% | 7.9% |
| 10 | 0.16 | 0.75 | 0.28% | 0.77% | 6.1% |
| 20 | 0.14 | 0.61 | 0.26% | 0.59% | 4.7% |
| 40 | 0.09 | 0.46 | 0.17% | 0.46% | 3.7% |
| 60 | 0.07 | 0.40 | 0.14% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.44 | 0.43 | 0.44 | 0.44 | 0.41 | 0.39 | 0.38 | 0.37 | 0.34 | 0.31 | 0.27 | 0.28 | 0.27 | 0.27 | 0.29 | 0.28 | 0.25 | 0.23 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.82 | 2.61 | 1.26 | 2.74 | 0.41 | 2.43 | 1.62 |
| 2013 | 0.31 | -0.50 | -1.97 | -0.52 | -3.11 | 0.15 | -0.72 |
| 2014 | 0.36 | 0.93 | -0.52 | 0.77 | -1.65 | 0.83 | -0.04 |
| 2015 | 0.27 | 0.40 | -0.84 | 0.50 | -1.51 | 0.34 | -0.44 |
| 2016 | 0.49 | 0.79 | -0.29 | 0.19 | -1.63 | 0.72 | 0.06 |
| 2017 | 0.58 | 0.17 | -1.03 | -0.04 | -2.07 | 0.38 | -0.36 |
| 2018 | 0.08 | -0.30 | -1.51 | 0.10 | -1.93 | -0.43 | -1.15 |
| 2019 | 0.65 | 1.45 | 0.51 | 1.52 | -0.16 | 0.85 | 0.30 |
| 2020 | 0.49 | 1.05 | 0.59 | 1.26 | 0.54 | 0.62 | 0.29 |
| 2021 | 0.67 | 2.01 | 1.13 | 1.68 | 0.23 | 2.03 | 1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.86

- Top 1% of name-days: -25% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 1.55% against 1.50%).
- Against the market: long side 0.94% a year (Sharpe 1.01), short side 0.52% (Sharpe 0.45; positive = its names lagged the market); long share 65%. Raw: long 8.79%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.60% | 0.74 | 0.32 |
| mid | 51% | 0.76% | 0.79 | 0.33 |
| high | 10% | 0.14% | 0.16 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.043% | 2.9% | 985 |
| EXAS@2004-01-02 | EXAS | -0.032% | -2.2% | 2517 |
| CYBX@2004-01-02 | LIVN | 0.029% | 1.9% | 2517 |
| HUBS@2014-10-09 | HUBS | 0.028% | 1.8% | 1528 |
| CROX@2006-02-08 | CROX | -0.027% | -1.8% | 2517 |
| AEL@2004-01-02 | AEL | 0.026% | 1.7% | 2517 |
| WDAY@2012-10-12 | WDAY | 0.026% | 1.7% | 2032 |
| NOW@2012-06-29 | NOW | 0.026% | 1.7% | 2096 |
| MU@2004-01-02 | MU | -0.026% | -1.7% | 2517 |
| AGIO@2013-07-24 | AGIO | -0.025% | -1.7% | 1822 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00167 | 112.2% | 0.1876% | 1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00103 | 168.1% | -0.1739% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00084 | 193.5% | -0.1619% | -1.1% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00060 | 229.0% | -0.1364% | -0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00089 | 151.2% | -0.1351% | -0.9% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00134 | 89.7% | 0.1205% | 0.8% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00126 | 83.9% | 0.1054% | 0.7% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00139 | 72.9% | 0.1015% | 0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00051 | 199.7% | 0.1011% | 0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00081 | 124.5% | -0.1007% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: -14% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.55% against 1.49%).
- Against the market: long side 0.92% a year (Sharpe 1.01), short side 0.52% (Sharpe 0.40; positive = its names lagged the market); long share 64%. Raw: long 8.77%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.58% | 0.72 | 0.33 |
| mid | 56% | 0.84% | 0.86 | 0.33 |
| high | 5% | 0.07% | 0.08 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.040% | 2.7% | 985 |
| EXAS@2004-01-02 | EXAS | -0.033% | -2.2% | 2517 |
| RNG@2013-09-27 | RNG | 0.027% | 1.8% | 1570 |
| WDAY@2012-10-12 | WDAY | 0.027% | 1.8% | 2032 |
| CYBX@2004-01-02 | LIVN | 0.027% | 1.8% | 2517 |
| NOW@2012-06-29 | NOW | 0.027% | 1.8% | 2096 |
| VECO@2004-01-02 | VECO | 0.026% | 1.8% | 2517 |
| AEL@2004-01-02 | AEL | 0.026% | 1.7% | 2517 |
| CROX@2006-02-08 | CROX | -0.026% | -1.7% | 2517 |
| AMG@2004-01-02 | AMG | 0.026% | 1.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00105 | 168.1% | -0.1765% | -1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00150 | 112.2% | 0.1681% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00078 | 193.5% | -0.1500% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00087 | 151.2% | -0.1317% | -0.9% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00050 | 229.0% | -0.1146% | -0.8% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00126 | 89.7% | 0.1134% | 0.8% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00123 | 83.9% | 0.1032% | 0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00047 | 199.7% | 0.0948% | 0.6% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00113 | -81.4% | -0.0917% | -0.6% | yes |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00125 | 72.9% | 0.0914% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.50 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **2,438**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
