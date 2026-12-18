# r2_pr2_lowrisk_short_leg_kink__xsty_xrev

As __xsty, after removing the 5- and 21-session returns cross-sectionally.

Family PX-R, catalogue idea PR2; neutralisation: industry+style:beta,vol,size,resvol,liquidity; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.30** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.16 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.35 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -269% / 12% / -36% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.64 |
| IC t-stat (Newey-West, 10 lags) | 5.23 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 5.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / 0.02% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style:beta,vol,size,resvol,liquidity** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.29.

| metric | **industry+style:beta,vol,size,resvol,liquidity** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.03 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.11 | -0.20 |
| residual Sharpe after momentum and reversal | 0.16 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.13 |
| rank IC x 100 | 0.33 | 0.73 |
| IC t-stat | 5.23 | 5.12 |
| P&L t-stat, gross, unsmoothed | -0.35 | -0.53 |
| Sharpe, gross, best-net half-life | 0.30 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style:beta,vol,size,resvol,liquidity): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.30 | **0.16** | 0.09 | 0.02 | 0.07 |
| unsmoothed (h0) | -0.11 | -0.28 | 0.06 | 0.05 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.07 | -0.08 | 0.13 | -0.12 | -0.17 | 0.26 | -0.07 | 0.25 | 0.08 | -0.15 | -0.11 | 0.05 | -0.02 | 0.13 | 0.21 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.78 | -0.11 | -5.34% | 4.94% | 39.2% |
| 2 | -1.75 | -0.08 | -2.48% | 2.12% | 16.9% |
| 5 | -1.13 | 0.02 | -1.58% | 1.36% | 10.8% |
| 10 | -0.74 | 0.14 | -1.03% | 0.98% | 7.8% |
| 20 | -0.44 | 0.24 | -0.62% | 0.71% | 5.6% |
| 40 | -0.25 | 0.29 | -0.36% | 0.53% | 4.2% |
| 60 | -0.20 | 0.30 | -0.28% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.30 | 0.29 | 0.29 | 0.27 | 0.28 | 0.27 | 0.28 | 0.26 | 0.24 | 0.20 | 0.22 | 0.26 | 0.23 | 0.26 | 0.29 | 0.28 | 0.31 | 0.28 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 1.80 | 1.14 | 0.54 | -4.68 | 1.80 | 1.14 |
| 2013 | 0.04 | 0.26 | -0.45 | -1.49 | -7.18 | 0.26 | -0.45 |
| 2014 | 0.41 | 1.04 | 0.39 | 0.65 | -4.60 | 1.04 | 0.39 |
| 2015 | 0.17 | 1.14 | 0.60 | 0.76 | -4.14 | 1.14 | 0.60 |
| 2016 | 0.11 | -1.09 | -1.59 | -1.97 | -5.90 | -1.09 | -1.59 |
| 2017 | 0.28 | 1.45 | 0.82 | -0.98 | -5.97 | 1.45 | 0.82 |
| 2018 | 0.38 | 0.32 | -0.27 | 0.05 | -4.20 | 0.32 | -0.27 |
| 2019 | 0.41 | -0.39 | -0.96 | 0.77 | -4.24 | -0.39 | -0.96 |
| 2020 | 0.54 | -0.76 | -1.10 | -0.21 | -2.12 | -0.76 | -1.10 |
| 2021 | 0.61 | 0.78 | 0.41 | 0.44 | -2.59 | 0.78 | 0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.30

- Top 1% of name-days: -269% of the gross P&L (12% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.49% against 0.43%).
- Against the market: long side 0.39% a year (Sharpe 0.39), short side 0.02% (Sharpe 0.03; positive = its names lagged the market); long share 94%. Raw: long 8.26%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | -0.10% | -0.11 | 0.31 |
| mid | 143% | 0.61% | 0.63 | 0.33 |
| high | -19% | -0.08% | -0.10 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MU@2004-01-02 | MU | -0.045% | -10.5% | 2517 |
| URI@2004-01-02 | URI | -0.040% | -9.5% | 2517 |
| EDMC@2009-10-02 | EDMC | 0.039% | 9.2% | 147 |
| NBIX@2004-01-02 | NBIX | 0.039% | 9.1% | 2454 |
| CD@2004-01-02 | CAR | -0.038% | -9.0% | 1059 |
| TTD@2016-09-21 | TTD | -0.038% | -9.0% | 1024 |
| TWLO@2016-06-23 | TWLO | -0.037% | -8.7% | 1087 |
| GME@2004-01-02 | GME | 0.037% | 8.6% | 2285 |
| EXAS@2004-01-02 | EXAS | -0.035% | -8.3% | 2517 |
| PRTA@2012-12-21 | PRTA | -0.035% | -8.3% | 1865 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00447 | -41.2% | -0.1842% | -4.3% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00208 | -81.4% | -0.1690% | -4.0% | yes |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00205 | -72.0% | -0.1474% | -3.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00122 | 119.6% | 0.1463% | 3.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00116 | 124.5% | -0.1450% | -3.4% |  |
| 2017-03-23 | FLXN@2014-02-12 | FLXN | 0.00414 | 33.4% | 0.1382% | 3.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00124 | 103.9% | 0.1284% | 3.0% |  |
| 2015-12-08 | TXMD@2013-04-23 | TXMD | 0.00328 | 38.7% | 0.1272% | 3.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00093 | 121.7% | 0.1125% | 2.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00058 | 193.5% | -0.1118% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: 323% of the gross P&L (12% of the absolute contributions); top 10 names: -45%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.11% against -0.15%).
- Against the market: long side 0.06% a year (Sharpe 0.04), short side -0.21% (Sharpe -0.21; positive = its names lagged the market); long share -36%. Raw: long 7.94%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | -0.08% | -0.09 | 0.34 |
| mid | -231% | 0.35% | 0.40 | 0.33 |
| high | 279% | -0.42% | -0.58 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTSI@2012-03-15 | MTSI | 0.033% | -22.0% | 1677 |
| GME@2004-01-02 | GME | 0.033% | -21.9% | 2285 |
| GTLS@2006-07-26 | GTLS | 0.029% | -19.6% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.028% | 18.7% | 2517 |
| ISIS@2004-01-02 | IONS | -0.027% | 17.7% | 2517 |
| BC@2004-01-02 | BC | 0.026% | -17.3% | 2517 |
| RNG@2013-09-27 | RNG | 0.026% | -17.2% | 1570 |
| AGIO@2013-07-24 | AGIO | -0.025% | 16.6% | 1822 |
| ZGNX@2010-11-23 | ZGNX | -0.024% | 16.3% | 1528 |
| WAL@2005-06-30 | WAL | 0.024% | -16.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00223 | 134.8% | 0.3002% | -20.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00190 | 120.1% | 0.2285% | -15.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00196 | 112.2% | 0.2201% | -14.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00187 | 92.7% | 0.1731% | -11.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00245 | 67.9% | 0.1665% | -11.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00071 | 230.9% | 0.1636% | -10.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00129 | 99.8% | 0.1291% | -8.6% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.00257 | -49.7% | -0.1279% | 8.5% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00211 | -60.0% | -0.1268% | 8.5% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00160 | 78.7% | 0.1258% | -8.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.41 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **9,718**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
