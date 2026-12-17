# r2_pr2_lowrisk_short_leg_kink__xsty_xrev

As __xsty, after removing the 5- and 21-session returns cross-sectionally.

Family PX-R, catalogue idea PR2; neutralisation: industry+style:beta,vol,size,resvol,liquidity; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.33** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.17 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.38 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -220% / 12% / -15% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.66 |
| IC t-stat (Newey-West, 10 lags) | 5.30 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 5.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / -0.00% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style:beta,vol,size,resvol,liquidity** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.28.

| metric | **industry+style:beta,vol,size,resvol,liquidity** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.02 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.07 | -0.18 |
| residual Sharpe after momentum and reversal | 0.17 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.12 |
| rank IC x 100 | 0.34 | 0.74 |
| IC t-stat | 5.30 | 5.17 |
| P&L t-stat, gross, unsmoothed | -0.23 | -0.47 |
| Sharpe, gross, best-net half-life | 0.32 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style:beta,vol,size,resvol,liquidity): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.33 | **0.17** | 0.09 | 0.03 | 0.09 |
| unsmoothed (h0) | -0.07 | -0.23 | 0.06 | 0.04 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.06 | -0.09 | 0.11 | -0.12 | -0.16 | 0.26 | -0.09 | 0.25 | 0.08 | -0.12 | -0.10 | 0.06 | -0.03 | 0.13 | 0.20 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.76 | -0.07 | -5.28% | 4.93% | 39.1% |
| 2 | -1.75 | -0.05 | -2.45% | 2.12% | 16.8% |
| 5 | -1.10 | 0.05 | -1.54% | 1.36% | 10.8% |
| 10 | -0.70 | 0.18 | -0.97% | 0.98% | 7.8% |
| 20 | -0.40 | 0.29 | -0.56% | 0.71% | 5.6% |
| 40 | -0.22 | 0.33 | -0.32% | 0.53% | 4.2% |
| 60 | -0.17 | 0.32 | -0.25% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.30 | 0.29 | 0.28 | 0.27 | 0.28 | 0.27 | 0.27 | 0.26 | 0.24 | 0.21 | 0.22 | 0.26 | 0.22 | 0.27 | 0.29 | 0.28 | 0.32 | 0.28 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 1.43 | 0.71 | 0.79 | -4.53 | 1.50 | 0.86 |
| 2013 | 0.03 | 0.47 | -0.33 | -1.64 | -7.21 | 0.43 | -0.27 |
| 2014 | 0.42 | 0.76 | 0.00 | 0.98 | -4.36 | 0.87 | 0.21 |
| 2015 | 0.21 | 1.23 | 0.61 | 0.84 | -3.97 | 1.21 | 0.66 |
| 2016 | 0.10 | -0.93 | -1.48 | -2.10 | -6.06 | -0.80 | -1.31 |
| 2017 | 0.22 | 1.12 | 0.39 | -1.23 | -6.13 | 1.31 | 0.69 |
| 2018 | 0.43 | 0.57 | -0.10 | 0.30 | -3.94 | 0.52 | -0.08 |
| 2019 | 0.40 | -0.23 | -0.88 | 0.79 | -4.26 | -0.35 | -0.93 |
| 2020 | 0.52 | -0.49 | -0.85 | -0.24 | -2.21 | -0.77 | -1.12 |
| 2021 | 0.62 | 0.73 | 0.32 | 0.53 | -2.48 | 0.80 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.33

- Top 1% of name-days: -220% of the gross P&L (12% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.53% against 0.46%).
- Against the market: long side 0.45% a year (Sharpe 0.45), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 8.29%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.01% | -0.01 | 0.31 |
| mid | 111% | 0.51% | 0.53 | 0.33 |
| high | -9% | -0.04% | -0.05 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MU@2004-01-02 | MU | -0.041% | -8.9% | 2517 |
| NBIX@2004-01-02 | NBIX | 0.038% | 8.1% | 2454 |
| EDMC@2004-01-02 | EDMC | 0.036% | 7.8% | 147 |
| HUBS@2014-10-09 | HUBS | 0.035% | 7.6% | 1528 |
| TTD@2016-09-21 | TTD | -0.035% | -7.6% | 1024 |
| URI@2004-01-02 | URI | -0.035% | -7.5% | 2517 |
| PRTA@2012-12-21 | PRTA | -0.035% | -7.5% | 1886 |
| TWLO@2016-06-23 | TWLO | -0.034% | -7.3% | 1087 |
| EXAS@2004-01-02 | EXAS | -0.033% | -7.2% | 2517 |
| GME@2004-01-02 | GME | 0.033% | 7.1% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00207 | -81.4% | -0.1687% | -3.7% | yes |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00390 | -41.2% | -0.1607% | -3.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00122 | 124.5% | -0.1518% | -3.3% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00200 | -72.0% | -0.1439% | -3.1% |  |
| 2017-03-23 | FLXN@2014-02-12 | FLXN | 0.00389 | 33.4% | 0.1297% | 2.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00123 | 103.9% | 0.1276% | 2.8% |  |
| 2015-12-08 | TXMD@2013-04-23 | TXMD | 0.00311 | 38.7% | 0.1206% | 2.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00077 | 151.2% | -0.1168% | -2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00057 | 193.5% | -0.1102% | -2.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00124 | -87.3% | -0.1084% | -2.3% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: 445% of the gross P&L (12% of the absolute contributions); top 10 names: -117%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.05% against -0.10%).
- Against the market: long side 0.19% a year (Sharpe 0.15), short side -0.29% (Sharpe -0.29; positive = its names lagged the market); long share -179%. Raw: long 8.04%, short -8.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | -0.04% | -0.04 | 0.33 |
| mid | -343% | 0.34% | 0.39 | 0.33 |
| high | 406% | -0.40% | -0.55 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTSI@2012-03-15 | MTSI | 0.033% | -33.5% | 1677 |
| GME@2004-01-02 | GME | 0.033% | -32.8% | 2285 |
| EXAS@2004-01-02 | EXAS | -0.030% | 30.0% | 2517 |
| GTLS@2006-07-26 | GTLS | 0.029% | -29.0% | 2517 |
| BC@2004-01-02 | BC | 0.027% | -26.8% | 2517 |
| ISIS@2004-01-02 | IONS | -0.026% | 26.2% | 2517 |
| RNG@2013-09-27 | RNG | 0.026% | -25.9% | 1570 |
| CNC@2004-01-02 | CNC | 0.025% | -25.2% | 2517 |
| AGIO@2013-07-24 | AGIO | -0.025% | 24.9% | 1822 |
| WAL@2005-06-30 | WAL | 0.025% | -24.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00223 | 134.8% | 0.3008% | -30.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00201 | 120.1% | 0.2410% | -24.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00199 | 112.2% | 0.2234% | -22.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00193 | 92.7% | 0.1790% | -18.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00075 | 230.9% | 0.1730% | -17.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00248 | 67.9% | 0.1684% | -16.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00086 | 151.2% | -0.1303% | 13.1% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.00261 | -49.7% | -0.1296% | 13.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00130 | 99.8% | 0.1295% | -13.0% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00213 | -60.0% | -0.1281% | 12.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.40 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **2,494**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
