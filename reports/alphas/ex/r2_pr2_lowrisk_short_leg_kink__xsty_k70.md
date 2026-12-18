# r2_pr2_lowrisk_short_leg_kink__xsty_k70

As __xsty with the kink at 0.7 (plateau check).

Family PX-R, catalogue idea PR2; neutralisation: industry+style:beta,vol,size,resvol,liquidity; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.12** |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.94 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.12 / 1.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 11% / 13% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.62 |
| IC t-stat (Newey-West, 10 lags) | 4.86 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 4.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.05 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 6.6% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 0.42% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style:beta,vol,size,resvol,liquidity** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.22.

| metric | **industry+style:beta,vol,size,resvol,liquidity** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.12 | 0.14 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 1.08 | 0.14 |
| residual Sharpe after momentum and reversal | 0.94 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.23 |
| rank IC x 100 | 0.38 | 0.86 |
| IC t-stat | 4.86 | 5.17 |
| P&L t-stat, gross, unsmoothed | 3.05 | 0.41 |
| Sharpe, gross, best-net half-life | 0.96 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | -0.12 |
| best-net half-life | 10 | 20 |
| style R² | 0.28 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style:beta,vol,size,resvol,liquidity): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.12 | **0.94** | -0.05 | 0.21 | 0.26 |
| unsmoothed (h0) | 1.08 | 0.82 | -0.03 | 0.27 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.11 | -0.16 | -0.04 | 0.02 | -0.03 | -0.27 | -0.29 | -0.01 | -0.21 | 0.18 | 0.21 | 0.22 | 0.18 | -0.11 | 0.28 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | 1.08 | -1.18% | 2.65% | 21.0% |
| 2 | -0.01 | 1.12 | -0.02% | 1.44% | 11.5% |
| 5 | 0.16 | 1.07 | 0.24% | 1.06% | 8.4% |
| 10 | 0.21 | 0.96 | 0.30% | 0.83% | 6.6% |
| 20 | 0.16 | 0.76 | 0.23% | 0.63% | 5.0% |
| 40 | 0.05 | 0.54 | 0.08% | 0.48% | 3.8% |
| 60 | -0.00 | 0.44 | -0.01% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.36 | 0.34 | 0.35 | 0.35 | 0.32 | 0.30 | 0.32 | 0.31 | 0.25 | 0.23 | 0.18 | 0.19 | 0.17 | 0.18 | 0.19 | 0.17 | 0.16 | 0.13 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.82 | 3.02 | 1.46 | 2.98 | 0.27 | 3.31 | 2.36 |
| 2013 | 0.12 | -0.93 | -2.62 | -0.83 | -3.88 | -0.47 | -1.47 |
| 2014 | 0.44 | 1.63 | -0.15 | 1.39 | -1.58 | 1.53 | 0.45 |
| 2015 | 0.23 | 0.69 | -0.84 | 0.84 | -1.65 | 0.75 | -0.22 |
| 2016 | 0.46 | 1.67 | 0.38 | 1.19 | -1.08 | 1.14 | 0.31 |
| 2017 | 0.51 | 0.25 | -1.29 | 0.36 | -2.24 | 0.22 | -0.76 |
| 2018 | 0.01 | 0.17 | -1.20 | 0.52 | -1.82 | 0.04 | -0.76 |
| 2019 | 0.54 | 2.11 | 0.69 | 1.94 | -0.59 | 1.35 | 0.50 |
| 2020 | 0.29 | 1.20 | 0.63 | 1.47 | 0.59 | 0.54 | 0.12 |
| 2021 | 0.38 | 2.04 | 0.92 | 1.52 | -0.31 | 2.22 | 1.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.12

- Top 1% of name-days: 31% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 1.68% against 1.67%).
- Against the market: long side 1.04% a year (Sharpe 1.04), short side 0.62% (Sharpe 0.53; positive = its names lagged the market); long share 63%. Raw: long 8.91%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.86% | 1.15 | 0.33 |
| mid | 44% | 0.73% | 0.88 | 0.32 |
| high | 5% | 0.08% | 0.10 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTSI@2012-03-15 | MTSI | 0.035% | 2.1% | 1677 |
| AEL@2004-01-02 | AEL | 0.029% | 1.7% | 2517 |
| WDAY@2012-10-12 | WDAY | 0.028% | 1.7% | 2032 |
| CYBX@2004-01-02 | LIVN | 0.026% | 1.5% | 2517 |
| GME@2004-01-02 | GME | 0.025% | 1.5% | 2285 |
| HCA@2011-03-10 | HCA | 0.025% | 1.5% | 2430 |
| NOW@2012-06-29 | NOW | 0.025% | 1.5% | 2096 |
| TPL@2004-01-02 | TPL | -0.024% | -1.4% | 1254 |
| SCS@2004-01-02 | SCS | 0.024% | 1.4% | 2517 |
| LRW@2004-01-02 | TBI | 0.023% | 1.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00095 | 168.1% | -0.1599% | -1.0% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00159 | 89.7% | 0.1425% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00068 | 193.5% | -0.1318% | -0.8% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00175 | 66.3% | 0.1162% | 0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00100 | 99.8% | 0.1000% | 0.6% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00123 | 80.4% | 0.0985% | 0.6% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00131 | 72.9% | 0.0954% | 0.6% |  |
| 2016-02-23 | NEWP@2004-01-02 | NEWP | -0.00179 | 51.3% | -0.0919% | -0.6% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00165 | -52.5% | -0.0865% | -0.5% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00193 | -44.4% | 0.0856% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.08

- Top 1% of name-days: 33% of the gross P&L (11% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 1.75% against 1.72%).
- Against the market: long side 1.09% a year (Sharpe 1.04), short side 0.61% (Sharpe 0.46; positive = its names lagged the market); long share 64%. Raw: long 8.96%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.85% | 1.11 | 0.33 |
| mid | 49% | 0.84% | 1.00 | 0.32 |
| high | 2% | 0.03% | 0.04 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTSI@2012-03-15 | MTSI | 0.033% | 1.9% | 1677 |
| WDAY@2012-10-12 | WDAY | 0.028% | 1.7% | 2032 |
| NOW@2012-06-29 | NOW | 0.027% | 1.6% | 2096 |
| GME@2004-01-02 | GME | 0.026% | 1.5% | 2285 |
| AEL@2004-01-02 | AEL | 0.025% | 1.5% | 2517 |
| SCS@2004-01-02 | SCS | 0.023% | 1.4% | 2517 |
| HCA@2011-03-10 | HCA | 0.023% | 1.3% | 2430 |
| RGEN@2004-01-02 | RGEN | 0.023% | 1.3% | 1865 |
| CYBX@2004-01-02 | LIVN | 0.023% | 1.3% | 2517 |
| ATVI@2004-01-02 | ATVI | 0.023% | 1.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00094 | 168.1% | -0.1587% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00062 | 230.9% | -0.1433% | -0.8% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00156 | 89.7% | 0.1397% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00063 | 193.5% | -0.1220% | -0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00109 | 99.8% | 0.1091% | 0.6% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00162 | 66.3% | 0.1074% | 0.6% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00109 | 80.4% | 0.0878% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00086 | 95.1% | -0.0820% | -0.5% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00155 | -52.5% | -0.0814% | -0.5% |  |
| 2016-02-23 | NEWP@2004-01-02 | NEWP | -0.00158 | 51.3% | -0.0810% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.46 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **9,592**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
