# r2_pr2_lowrisk_short_leg_kink__xliq

Main score, neutral also to turnover (liquidity), not residual volatility.

Family PX-R, catalogue idea PR2; neutralisation: industry+style:beta,vol,size,liquidity; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.73 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.90 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -20% / 11% / 1% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.85 |
| IC t-stat (Newey-West, 10 lags) | 5.45 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0048 / 5.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.47 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 6.1% |
| cost-model cost a year | 1.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.40% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style:beta,vol,size,liquidity** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.25.

| metric | **industry+style:beta,vol,size,liquidity** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.11 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.86 | 0.11 |
| residual Sharpe after momentum and reversal | 0.73 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.21 |
| rank IC x 100 | 0.48 | 0.77 |
| IC t-stat | 5.45 | 5.60 |
| P&L t-stat, gross, unsmoothed | 2.47 | 0.33 |
| Sharpe, gross, best-net half-life | 0.77 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | -0.11 |
| best-net half-life | 10 | 60 |
| style R² | 0.40 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style:beta,vol,size,liquidity): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.88 | **0.73** | -0.09 | 0.21 | 0.24 |
| unsmoothed (h0) | 0.86 | 0.61 | -0.06 | 0.27 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.23 | -0.30 | -0.01 | 0.01 | -0.07 | -0.31 | -0.25 | -0.06 | -0.18 | 0.20 | 0.26 | 0.32 | 0.25 | -0.17 | 0.40 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | 0.86 | -1.12% | 2.40% | 19.1% |
| 2 | -0.03 | 0.88 | -0.06% | 1.35% | 10.7% |
| 5 | 0.12 | 0.85 | 0.21% | 0.99% | 7.9% |
| 10 | 0.17 | 0.77 | 0.30% | 0.77% | 6.1% |
| 20 | 0.16 | 0.63 | 0.29% | 0.59% | 4.7% |
| 40 | 0.12 | 0.49 | 0.22% | 0.46% | 3.7% |
| 60 | 0.09 | 0.43 | 0.18% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.45 | 0.45 | 0.44 | 0.43 | 0.41 | 0.40 | 0.38 | 0.37 | 0.34 | 0.31 | 0.28 | 0.28 | 0.27 | 0.27 | 0.28 | 0.27 | 0.25 | 0.22 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.84 | 2.46 | 1.13 | 2.53 | 0.25 | 2.36 | 1.55 |
| 2013 | 0.27 | -0.51 | -2.00 | -0.61 | -3.21 | 0.12 | -0.77 |
| 2014 | 0.36 | 0.98 | -0.49 | 0.71 | -1.73 | 0.98 | 0.09 |
| 2015 | 0.28 | 0.42 | -0.85 | 0.61 | -1.46 | 0.30 | -0.49 |
| 2016 | 0.53 | 0.89 | -0.19 | 0.42 | -1.40 | 0.71 | 0.03 |
| 2017 | 0.58 | 0.25 | -0.95 | 0.02 | -1.99 | 0.52 | -0.21 |
| 2018 | 0.09 | -0.34 | -1.56 | 0.11 | -1.93 | -0.49 | -1.22 |
| 2019 | 0.64 | 1.44 | 0.51 | 1.53 | -0.16 | 0.79 | 0.24 |
| 2020 | 0.51 | 1.16 | 0.68 | 1.36 | 0.64 | 0.69 | 0.35 |
| 2021 | 0.65 | 1.94 | 1.06 | 1.58 | 0.15 | 2.04 | 1.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.88

- Top 1% of name-days: -20% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 1.58% against 1.54%).
- Against the market: long side 0.90% a year (Sharpe 0.98), short side 0.60% (Sharpe 0.53; positive = its names lagged the market); long share 60%. Raw: long 8.77%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.66% | 0.82 | 0.33 |
| mid | 47% | 0.72% | 0.76 | 0.33 |
| high | 10% | 0.15% | 0.17 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.041% | 2.7% | 985 |
| EXAS@2004-01-02 | EXAS | -0.031% | -2.0% | 2517 |
| CYBX@2004-01-02 | LIVN | 0.029% | 1.9% | 2517 |
| CROX@2006-02-08 | CROX | -0.029% | -1.9% | 2517 |
| CUTR@2004-03-31 | CUTR | -0.026% | -1.7% | 1007 |
| MU@2004-01-02 | MU | -0.026% | -1.7% | 2517 |
| AEL@2004-01-02 | AEL | 0.026% | 1.7% | 2517 |
| WDAY@2012-10-12 | WDAY | 0.026% | 1.7% | 2032 |
| NOW@2012-06-29 | NOW | 0.026% | 1.7% | 2096 |
| AGIO@2013-07-24 | AGIO | -0.025% | -1.6% | 1822 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00167 | 112.2% | 0.1869% | 1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00105 | 168.1% | -0.1768% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00084 | 193.5% | -0.1627% | -1.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00130 | 89.7% | 0.1170% | 0.8% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00132 | 83.9% | 0.1104% | 0.7% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00139 | 72.9% | 0.1012% | 0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00081 | 124.5% | -0.1011% | -0.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00057 | 172.2% | -0.0990% | -0.6% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00121 | -81.4% | -0.0982% | -0.6% | yes |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | 0.00156 | 60.5% | 0.0942% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.86

- Top 1% of name-days: -10% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 1.59% against 1.54%).
- Against the market: long side 0.88% a year (Sharpe 0.98), short side 0.61% (Sharpe 0.47; positive = its names lagged the market); long share 59%. Raw: long 8.76%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.63% | 0.78 | 0.33 |
| mid | 53% | 0.81% | 0.85 | 0.33 |
| high | 6% | 0.09% | 0.10 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.038% | 2.5% | 985 |
| EXAS@2004-01-02 | EXAS | -0.029% | -1.9% | 2517 |
| VECO@2004-01-02 | VECO | 0.028% | 1.8% | 2517 |
| CROX@2006-02-08 | CROX | -0.028% | -1.8% | 2517 |
| WDAY@2012-10-12 | WDAY | 0.028% | 1.8% | 2032 |
| CYBX@2004-01-02 | LIVN | 0.027% | 1.8% | 2517 |
| NOW@2012-06-29 | NOW | 0.027% | 1.7% | 2096 |
| AEL@2004-01-02 | AEL | 0.026% | 1.7% | 2517 |
| BKE@2004-01-02 | BKE | 0.026% | 1.7% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.025% | -1.7% | 1528 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00107 | 168.1% | -0.1791% | -1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00151 | 112.2% | 0.1689% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00078 | 193.5% | -0.1505% | -1.0% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00123 | 89.7% | 0.1099% | 0.7% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00122 | 83.9% | 0.1025% | 0.7% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00124 | 72.9% | 0.0906% | 0.6% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00111 | -81.4% | -0.0901% | -0.6% | yes |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00114 | 78.7% | 0.0899% | 0.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00051 | 172.2% | -0.0875% | -0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00069 | 124.5% | -0.0861% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.50 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **9,396**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
