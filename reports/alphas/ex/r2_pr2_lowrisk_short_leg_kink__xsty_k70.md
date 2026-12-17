# r2_pr2_lowrisk_short_leg_kink__xsty_k70

As __xsty with the kink at 0.7 (plateau check).

Family PX-R, catalogue idea PR2; neutralisation: industry+style:beta,vol,size,resvol,liquidity; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.09** |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.93 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.09 / 1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 11% / 17% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.63 |
| IC t-stat (Newey-West, 10 lags) | 4.88 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 4.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.04 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 6.6% |
| cost-model cost a year | 1.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / 0.35% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style:beta,vol,size,resvol,liquidity** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.22.

| metric | **industry+style:beta,vol,size,resvol,liquidity** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 0.13 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 1.07 | 0.13 |
| residual Sharpe after momentum and reversal | 0.93 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.23 |
| rank IC x 100 | 0.38 | 0.87 |
| IC t-stat | 4.88 | 5.20 |
| P&L t-stat, gross, unsmoothed | 3.04 | 0.38 |
| Sharpe, gross, best-net half-life | 0.93 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | -0.14 |
| best-net half-life | 10 | 20 |
| style R² | 0.28 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style:beta,vol,size,resvol,liquidity): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.09 | **0.93** | -0.05 | 0.21 | 0.27 |
| unsmoothed (h0) | 1.07 | 0.84 | -0.03 | 0.27 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.11 | -0.16 | -0.05 | 0.03 | -0.04 | -0.28 | -0.29 | -0.03 | -0.19 | 0.18 | 0.22 | 0.22 | 0.07 | -0.11 | 0.28 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | 1.07 | -1.20% | 2.65% | 21.0% |
| 2 | -0.05 | 1.09 | -0.07% | 1.44% | 11.5% |
| 5 | 0.13 | 1.04 | 0.19% | 1.06% | 8.4% |
| 10 | 0.18 | 0.93 | 0.26% | 0.83% | 6.6% |
| 20 | 0.14 | 0.74 | 0.21% | 0.63% | 5.0% |
| 40 | 0.04 | 0.52 | 0.06% | 0.48% | 3.8% |
| 60 | -0.01 | 0.43 | -0.01% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.36 | 0.35 | 0.34 | 0.35 | 0.31 | 0.30 | 0.31 | 0.30 | 0.26 | 0.23 | 0.18 | 0.18 | 0.16 | 0.17 | 0.19 | 0.17 | 0.15 | 0.13 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.80 | 3.01 | 1.44 | 2.97 | 0.22 | 3.21 | 2.26 |
| 2013 | 0.15 | -0.88 | -2.59 | -0.73 | -3.84 | -0.42 | -1.42 |
| 2014 | 0.43 | 1.48 | -0.28 | 1.29 | -1.65 | 1.44 | 0.38 |
| 2015 | 0.20 | 0.58 | -0.95 | 0.66 | -1.83 | 0.64 | -0.32 |
| 2016 | 0.47 | 1.68 | 0.38 | 1.22 | -1.06 | 1.16 | 0.32 |
| 2017 | 0.52 | 0.28 | -1.27 | 0.32 | -2.32 | 0.19 | -0.79 |
| 2018 | 0.05 | 0.23 | -1.14 | 0.71 | -1.63 | 0.06 | -0.74 |
| 2019 | 0.56 | 2.06 | 0.64 | 1.96 | -0.60 | 1.38 | 0.52 |
| 2020 | 0.26 | 1.13 | 0.55 | 1.43 | 0.55 | 0.49 | 0.08 |
| 2021 | 0.40 | 2.04 | 0.91 | 1.51 | -0.33 | 2.18 | 1.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.09

- Top 1% of name-days: 27% of the gross P&L (11% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 1.64% against 1.62%).
- Against the market: long side 1.06% a year (Sharpe 1.07), short side 0.55% (Sharpe 0.47; positive = its names lagged the market); long share 66%. Raw: long 8.90%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.82% | 1.09 | 0.32 |
| mid | 44% | 0.72% | 0.86 | 0.33 |
| high | 6% | 0.09% | 0.11 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTSI@2012-03-15 | MTSI | 0.035% | 2.2% | 1677 |
| AEL@2004-01-02 | AEL | 0.029% | 1.8% | 2517 |
| CYBX@2004-01-02 | LIVN | 0.028% | 1.7% | 2517 |
| WDAY@2012-10-12 | WDAY | 0.028% | 1.7% | 2032 |
| GME@2004-01-02 | GME | 0.026% | 1.6% | 2285 |
| NOW@2012-06-29 | NOW | 0.026% | 1.6% | 2096 |
| HCA@2004-01-02 | HCA | 0.026% | 1.6% | 2430 |
| SCS@2004-01-02 | SCS | 0.025% | 1.5% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.024% | 1.5% | 985 |
| AMC@2013-12-18 | AMC | 0.024% | 1.5% | 1445 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00094 | 168.1% | -0.1588% | -1.0% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00162 | 89.7% | 0.1457% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00069 | 193.5% | -0.1327% | -0.8% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00176 | 66.3% | 0.1168% | 0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00102 | 99.8% | 0.1021% | 0.6% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00121 | 80.4% | 0.0974% | 0.6% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00131 | 72.9% | 0.0957% | 0.6% |  |
| 2016-02-23 | NEWP@2004-01-02 | NEWP | -0.00181 | 51.3% | -0.0928% | -0.6% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00193 | -44.4% | 0.0856% | 0.5% |  |
| 2021-01-08 | AVII@2004-01-02 | SRPT | 0.00165 | -51.3% | -0.0847% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.07

- Top 1% of name-days: 33% of the gross P&L (11% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 1.73% against 1.70%).
- Against the market: long side 1.12% a year (Sharpe 1.09), short side 0.55% (Sharpe 0.41; positive = its names lagged the market); long share 67%. Raw: long 8.97%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.81% | 1.08 | 0.32 |
| mid | 49% | 0.84% | 0.99 | 0.32 |
| high | 3% | 0.05% | 0.06 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTSI@2012-03-15 | MTSI | 0.034% | 2.0% | 1677 |
| NOW@2012-06-29 | NOW | 0.029% | 1.7% | 2096 |
| WDAY@2012-10-12 | WDAY | 0.028% | 1.6% | 2032 |
| GME@2004-01-02 | GME | 0.026% | 1.5% | 2285 |
| SCS@2004-01-02 | SCS | 0.025% | 1.5% | 2517 |
| AEL@2004-01-02 | AEL | 0.025% | 1.5% | 2517 |
| CYBX@2004-01-02 | LIVN | 0.025% | 1.5% | 2517 |
| CNC@2004-01-02 | CNC | 0.024% | 1.4% | 2517 |
| HCA@2004-01-02 | HCA | 0.023% | 1.4% | 2430 |
| RGEN@2004-01-02 | RGEN | 0.023% | 1.4% | 1865 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00094 | 168.1% | -0.1578% | -0.9% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00159 | 89.7% | 0.1429% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00060 | 230.9% | -0.1383% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00063 | 193.5% | -0.1227% | -0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00111 | 99.8% | 0.1104% | 0.7% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00162 | 66.3% | 0.1076% | 0.6% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00108 | 80.4% | 0.0865% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00085 | 95.1% | -0.0811% | -0.5% |  |
| 2016-02-23 | NEWP@2004-01-02 | NEWP | -0.00158 | 51.3% | -0.0810% | -0.5% |  |
| 2012-07-27 | GDOT@2010-07-22 | GDOT | -0.00130 | -61.1% | 0.0796% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.46 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **2,648**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
