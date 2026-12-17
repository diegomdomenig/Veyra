# r2_pr2_lowrisk_short_leg_kink__xsty

Main score, neutral also to residual volatility and turnover (liquidity).

Family PX-R, catalogue idea PR2; neutralisation: industry+style:beta,vol,size,resvol,liquidity; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.75 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.98 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1% / 11% / 16% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.98 |
| IC t-stat (Newey-West, 10 lags) | 5.84 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 5.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.75 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.42% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style:beta,vol,size,resvol,liquidity** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.25.

| metric | **industry+style:beta,vol,size,resvol,liquidity** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.10 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.10 |
| residual Sharpe after momentum and reversal | 0.75 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.21 |
| rank IC x 100 | 0.43 | 0.78 |
| IC t-stat | 5.84 | 5.62 |
| P&L t-stat, gross, unsmoothed | 2.75 | 0.30 |
| Sharpe, gross, best-net half-life | 0.82 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | -0.12 |
| best-net half-life | 10 | 60 |
| style R² | 0.25 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style:beta,vol,size,resvol,liquidity): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.95 | **0.75** | -0.03 | 0.18 | 0.21 |
| unsmoothed (h0) | 0.93 | 0.65 | -0.02 | 0.24 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.11 | -0.20 | -0.02 | 0.01 | -0.09 | -0.20 | -0.26 | 0.04 | -0.16 | 0.11 | 0.16 | 0.22 | 0.07 | -0.07 | 0.25 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | 0.93 | -1.35% | 2.49% | 19.8% |
| 2 | -0.18 | 0.95 | -0.26% | 1.39% | 11.0% |
| 5 | 0.01 | 0.91 | 0.01% | 1.02% | 8.1% |
| 10 | 0.08 | 0.82 | 0.12% | 0.79% | 6.3% |
| 20 | 0.08 | 0.67 | 0.12% | 0.61% | 4.8% |
| 40 | 0.03 | 0.51 | 0.04% | 0.47% | 3.7% |
| 60 | 0.01 | 0.44 | 0.01% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.40 | 0.40 | 0.40 | 0.40 | 0.37 | 0.36 | 0.35 | 0.34 | 0.31 | 0.28 | 0.25 | 0.25 | 0.25 | 0.25 | 0.27 | 0.26 | 0.24 | 0.21 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.79 | 3.03 | 1.46 | 3.15 | 0.43 | 3.05 | 2.12 |
| 2013 | 0.20 | -0.50 | -2.11 | -0.54 | -3.39 | 0.20 | -0.74 |
| 2014 | 0.39 | 1.33 | -0.34 | 1.17 | -1.60 | 1.21 | 0.20 |
| 2015 | 0.30 | 0.59 | -0.83 | 0.67 | -1.60 | 0.69 | -0.22 |
| 2016 | 0.24 | 0.33 | -0.92 | -0.29 | -2.39 | 0.20 | -0.59 |
| 2017 | 0.55 | 0.24 | -1.18 | 0.02 | -2.36 | 0.50 | -0.40 |
| 2018 | 0.14 | 0.16 | -1.16 | 0.48 | -1.77 | 0.08 | -0.71 |
| 2019 | 0.59 | 1.59 | 0.28 | 1.83 | -0.50 | 0.65 | -0.15 |
| 2020 | 0.53 | 1.27 | 0.64 | 1.52 | 0.56 | 0.68 | 0.25 |
| 2021 | 0.58 | 1.68 | 0.63 | 1.34 | -0.34 | 1.63 | 0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.95

- Top 1% of name-days: -1% of the gross P&L (11% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 1.43% against 1.37%).
- Against the market: long side 0.74% a year (Sharpe 0.86), short side 0.62% (Sharpe 0.60; positive = its names lagged the market); long share 54%. Raw: long 8.58%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.63% | 0.82 | 0.32 |
| mid | 49% | 0.67% | 0.79 | 0.33 |
| high | 6% | 0.08% | 0.10 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NOW@2012-06-29 | NOW | 0.030% | 2.2% | 2096 |
| CYBX@2004-01-02 | LIVN | 0.029% | 2.1% | 2517 |
| RNG@2013-09-27 | RNG | 0.027% | 2.0% | 1570 |
| EXAS@2004-01-02 | EXAS | -0.027% | -1.9% | 2517 |
| NBIX@2004-01-02 | NBIX | 0.026% | 1.9% | 2454 |
| WDAY@2012-10-12 | WDAY | 0.026% | 1.9% | 2032 |
| HUBS@2014-10-09 | HUBS | 0.026% | 1.9% | 1528 |
| GTLS@2006-07-26 | GTLS | 0.025% | 1.8% | 2517 |
| CRR@2004-01-02 | CRR | 0.025% | 1.8% | 1721 |
| AEL@2004-01-02 | AEL | 0.025% | 1.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00167 | 112.2% | 0.1869% | 1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00103 | 168.1% | -0.1729% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00081 | 193.5% | -0.1564% | -1.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00131 | 89.7% | 0.1175% | 0.9% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00157 | 72.9% | 0.1146% | 0.8% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00126 | 83.9% | 0.1057% | 0.8% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00129 | -81.4% | -0.1047% | -0.8% | yes |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00067 | 151.2% | -0.1011% | -0.7% |  |
| 2016-02-23 | NEWP@2004-01-02 | NEWP | -0.00188 | 51.3% | -0.0966% | -0.7% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00041 | 229.0% | -0.0949% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.93

- Top 1% of name-days: 4% of the gross P&L (11% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.46% against 1.39%).
- Against the market: long side 0.76% a year (Sharpe 0.87), short side 0.61% (Sharpe 0.52; positive = its names lagged the market); long share 55%. Raw: long 8.60%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.61% | 0.80 | 0.32 |
| mid | 54% | 0.76% | 0.88 | 0.33 |
| high | 2% | 0.03% | 0.04 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NOW@2012-06-29 | NOW | 0.030% | 2.2% | 2096 |
| RNG@2013-09-27 | RNG | 0.030% | 2.1% | 1570 |
| EXAS@2004-01-02 | EXAS | -0.027% | -2.0% | 2517 |
| WDAY@2012-10-12 | WDAY | 0.027% | 2.0% | 2032 |
| CYBX@2004-01-02 | LIVN | 0.027% | 1.9% | 2517 |
| CNC@2004-01-02 | CNC | 0.027% | 1.9% | 2517 |
| FIVN@2014-04-04 | FIVN | 0.026% | 1.9% | 1254 |
| GTLS@2006-07-26 | GTLS | 0.026% | 1.9% | 2517 |
| VECO@2004-01-02 | VECO | 0.026% | 1.9% | 2517 |
| BKE@2004-01-02 | BKE | 0.024% | 1.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00104 | 168.1% | -0.1755% | -1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00147 | 112.2% | 0.1653% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00075 | 193.5% | -0.1458% | -1.0% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00124 | 89.7% | 0.1112% | 0.8% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00123 | 83.9% | 0.1034% | 0.7% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00141 | 72.9% | 0.1026% | 0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00066 | 151.2% | -0.1005% | -0.7% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00117 | -81.4% | -0.0955% | -0.7% | yes |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00119 | 78.7% | 0.0934% | 0.7% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00123 | -69.4% | -0.0853% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.47 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **2,032**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
