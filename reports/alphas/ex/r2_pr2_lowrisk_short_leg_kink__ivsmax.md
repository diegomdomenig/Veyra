# r2_pr2_lowrisk_short_leg_kink__ivsmax

The iv63 and SMAX hinges summed (no turnover), kink at 0.8.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.70 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.87 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -80% / 12% / -6% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 1.70 |
| IC t-stat (Newey-West, 10 lags) | 5.09 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0047 / 5.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.19 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / 0.24% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.53.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.23 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.76 | 0.23 |
| residual Sharpe after momentum and reversal | 0.70 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.35 |
| rank IC x 100 | 0.47 | 0.77 |
| IC t-stat | 5.09 | 6.62 |
| P&L t-stat, gross, unsmoothed | 2.19 | 0.70 |
| Sharpe, gross, best-net half-life | 0.56 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | -0.03 |
| best-net half-life | 40 | 40 |
| style R² | 0.47 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.81 | **0.70** | -0.09 | 0.15 | 0.14 |
| unsmoothed (h0) | 0.76 | 0.47 | -0.04 | 0.25 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.10 | -0.44 | 0.09 | 0.00 | -0.24 | -0.40 | -0.10 | -0.11 | -0.04 | 0.20 | 0.26 | 0.41 | 0.27 | -0.23 | 0.47 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | 0.76 | -1.43% | 2.58% | 20.4% |
| 2 | -0.13 | 0.81 | -0.23% | 1.46% | 11.6% |
| 5 | 0.08 | 0.81 | 0.15% | 1.09% | 8.6% |
| 10 | 0.16 | 0.75 | 0.30% | 0.86% | 6.8% |
| 20 | 0.19 | 0.66 | 0.38% | 0.67% | 5.3% |
| 40 | 0.20 | 0.56 | 0.42% | 0.53% | 4.2% |
| 60 | 0.19 | 0.51 | 0.43% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.44 | 0.44 | 0.45 | 0.44 | 0.41 | 0.41 | 0.40 | 0.40 | 0.36 | 0.32 | 0.30 | 0.30 | 0.30 | 0.28 | 0.28 | 0.27 | 0.26 | 0.23 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 1.83 | 0.80 | 2.03 | -0.34 | 1.51 | 0.99 |
| 2013 | 0.27 | 0.37 | -0.77 | -0.15 | -2.88 | 1.05 | 0.52 |
| 2014 | 0.26 | 0.59 | -0.48 | 0.13 | -2.31 | 0.71 | 0.24 |
| 2015 | 0.34 | 0.45 | -0.57 | 0.76 | -1.36 | 0.54 | 0.09 |
| 2016 | 0.65 | 1.26 | 0.47 | 0.89 | -0.87 | 0.99 | 0.61 |
| 2017 | 0.40 | -0.35 | -1.18 | -0.71 | -2.64 | 0.03 | -0.36 |
| 2018 | 0.24 | 0.10 | -0.83 | 0.40 | -1.71 | 0.21 | -0.22 |
| 2019 | 0.63 | 0.98 | 0.25 | 1.43 | -0.37 | 0.46 | 0.12 |
| 2020 | 0.70 | 1.21 | 0.79 | 1.30 | 0.50 | -0.15 | -0.41 |
| 2021 | 0.59 | 1.33 | 0.76 | 1.09 | -0.20 | 1.10 | 0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.81

- Top 1% of name-days: -80% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.61% against 1.48%).
- Against the market: long side 1.04% a year (Sharpe 1.10), short side 0.42% (Sharpe 0.34; positive = its names lagged the market); long share 71%. Raw: long 8.91%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 1.02% | 1.11 | 0.34 |
| mid | 22% | 0.33% | 0.38 | 0.33 |
| high | 9% | 0.13% | 0.11 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.043% | -2.9% | 2307 |
| TSLA@2010-06-29 | TSLA | -0.040% | -2.7% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.039% | -2.7% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.036% | 2.4% | 985 |
| ERI@2014-09-22 | CZR | -0.032% | -2.2% | 1131 |
| CVNA@2017-04-28 | CVNA | -0.031% | -2.1% | 857 |
| APA@2004-01-02 | APA | 0.030% | 2.1% | 2496 |
| CROX@2006-02-08 | CROX | -0.030% | -2.0% | 2517 |
| XEC@2004-01-02 |  | 0.029% | 2.0% | 2475 |
| UAUA@2006-02-02 | UAL | 0.028% | 1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00102 | 168.1% | -0.1720% | -1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00152 | 112.2% | 0.1709% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00085 | 193.5% | -0.1640% | -1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00112 | 146.0% | -0.1639% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1504% | 1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00073 | 172.2% | -0.1255% | -0.8% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00139 | -81.4% | -0.1134% | -0.8% | yes |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00124 | 83.4% | 0.1030% | 0.7% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00114 | 89.7% | 0.1025% | 0.7% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00133 | 76.2% | -0.1010% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.76

- Top 1% of name-days: -53% of the gross P&L (11% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.52% against 1.39%).
- Against the market: long side 0.97% a year (Sharpe 1.09), short side 0.40% (Sharpe 0.29; positive = its names lagged the market); long share 71%. Raw: long 8.85%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.80% | 0.92 | 0.34 |
| mid | 35% | 0.48% | 0.56 | 0.33 |
| high | 8% | 0.11% | 0.10 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.037% | -2.7% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.036% | -2.6% | 2517 |
| SM@2004-01-02 | SM | -0.033% | -2.4% | 2307 |
| CROX@2006-02-08 | CROX | -0.031% | -2.2% | 2517 |
| SKYW@2004-01-02 | SKYW | -0.030% | -2.2% | 2517 |
| VECO@2004-01-02 | VECO | 0.030% | 2.1% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.029% | -2.1% | 1528 |
| NVAX@2004-01-02 | NVAX | 0.027% | 1.9% | 985 |
| MED@2004-01-02 | MED | -0.027% | -1.9% | 2517 |
| CARA@2014-01-31 | CARA | 0.027% | 1.9% | 1336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00108 | 168.1% | -0.1820% | -1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00146 | 112.2% | 0.1640% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00083 | 193.5% | -0.1603% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00080 | 171.6% | 0.1381% | 1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00107 | 120.1% | 0.1284% | 0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00080 | 146.0% | -0.1171% | -0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00060 | 172.2% | -0.1038% | -0.7% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00215 | -44.4% | 0.0956% | 0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00075 | 124.5% | -0.0937% | -0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00083 | 112.4% | -0.0933% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.69 | 0.50 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **8,066**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
