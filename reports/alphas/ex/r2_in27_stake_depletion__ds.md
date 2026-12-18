# r2_in27_stake_depletion__ds

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -DEP, carried (0 where no counted owner sold; no score where none counts); numerator: XS21's discretionary sales only (no plan flag, not exercise-linked; denominator unchanged), W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.38 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.03 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 539% / 12% / 27% |
| rank IC (1 session ahead), mean | -0.0030 |
| IC information ratio, annualised | -1.45 |
| IC t-stat (Newey-West, 10 lags) | -4.57 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 27% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / -0.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.29 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.04 | 0.25 |
| residual Sharpe after momentum and reversal | 0.38 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | 0.19 |
| rank IC x 100 | -0.30 | -0.34 |
| IC t-stat | -4.57 | -4.28 |
| P&L t-stat, gross, unsmoothed | 0.13 | 0.81 |
| Sharpe, gross, best-net half-life | 0.13 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.13 | **0.38** | -0.16 | 0.00 | 0.27 |
| unsmoothed (h0) | 0.04 | 0.38 | -0.20 | -0.01 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.09 | -0.05 | -0.09 | 0.05 | 0.02 | -0.50 | -0.00 | -0.48 | -0.05 | 0.31 | 0.29 | 0.09 | 0.24 | -0.25 | 0.41 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.04 | -0.55% | 0.36% | 2.9% |
| 2 | -0.38 | 0.02 | -0.53% | 0.31% | 2.5% |
| 5 | -0.37 | 0.02 | -0.51% | 0.29% | 2.3% |
| 10 | -0.35 | 0.03 | -0.48% | 0.28% | 2.2% |
| 20 | -0.31 | 0.07 | -0.42% | 0.27% | 2.1% |
| 40 | -0.26 | 0.12 | -0.35% | 0.26% | 2.0% |
| 60 | -0.24 | 0.13 | -0.33% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.30 | -0.31 | -0.31 | -0.31 | -0.31 | -0.30 | -0.30 | -0.30 | -0.30 | -0.30 | -0.30 | -0.29 | -0.30 | -0.29 | -0.29 | -0.29 | -0.29 | -0.30 | -0.30 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | 0.93 | 0.49 | 0.65 | 0.12 | 0.93 | 0.49 |
| 2013 | -0.21 | 1.00 | 0.51 | 0.58 | -0.02 | 1.00 | 0.51 |
| 2014 | -0.35 | -0.21 | -0.68 | -0.85 | -1.43 | -0.21 | -0.68 |
| 2015 | -0.49 | 0.14 | -0.26 | -0.54 | -0.98 | 0.14 | -0.26 |
| 2016 | -0.03 | 0.62 | 0.24 | 0.88 | 0.41 | 0.62 | 0.24 |
| 2017 | -0.50 | -0.53 | -0.95 | -0.56 | -1.05 | -0.53 | -0.95 |
| 2018 | -0.25 | -0.15 | -0.54 | 0.15 | -0.32 | -0.15 | -0.54 |
| 2019 | -0.10 | 0.78 | 0.42 | 1.34 | 0.93 | 0.78 | 0.42 |
| 2020 | -0.27 | -0.25 | -0.57 | -0.09 | -0.42 | -0.25 | -0.57 |
| 2021 | -0.63 | -0.46 | -0.75 | -0.94 | -1.31 | -0.46 | -0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.13

- Top 1% of name-days: 539% of the gross P&L (12% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.04% against 0.17%).
- Against the market: long side 0.27% a year (Sharpe 0.37), short side -0.08% (Sharpe -0.08; positive = its names lagged the market); long share 141%. Raw: long 8.12%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 387% | 0.66% | 0.80 | 0.34 |
| mid | -379% | -0.65% | -0.76 | 0.33 |
| high | 92% | 0.16% | 0.25 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.046% | -26.8% | 985 |
| ALGN@2004-01-02 | ALGN | -0.039% | -22.9% | 2517 |
| BAS@2005-12-09 | BAS | 0.037% | 21.4% | 1383 |
| MPWR@2004-11-19 | MPWR | -0.036% | -21.2% | 2517 |
| TTD@2016-09-21 | TTD | -0.036% | -20.9% | 1070 |
| NFLX@2004-01-02 | NFLX | 0.036% | 20.8% | 2517 |
| ALNY@2004-05-28 | ALNY | 0.034% | 20.1% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.032% | 18.9% | 2517 |
| AMHC@2004-01-02 | TVTY | 0.032% | 18.7% | 2517 |
| AEIS@2004-01-02 | AEIS | 0.032% | 18.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00129 | 199.7% | -0.2569% | -15.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00084 | 295.4% | 0.2496% | 14.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00086 | 281.1% | -0.2427% | -14.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00129 | 146.0% | -0.1880% | -11.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00088 | 168.1% | -0.1484% | -8.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00162 | -84.5% | 0.1370% | 8.0% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00052 | 230.9% | 0.1200% | 7.0% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00119 | 92.4% | -0.1103% | -6.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00064 | 172.2% | 0.1094% | 6.4% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00139 | 78.7% | -0.1094% | -6.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: 1340% of the gross P&L (11% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.10% against 0.06%).
- Against the market: long side 0.18% a year (Sharpe 0.25), short side -0.10% (Sharpe -0.11; positive = its names lagged the market); long share 234%. Raw: long 8.04%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1182% | 0.68% | 0.89 | 0.34 |
| mid | -1037% | -0.60% | -0.70 | 0.34 |
| high | -45% | -0.03% | -0.04 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.043% | -75.4% | 2285 |
| ALGN@2004-01-02 | ALGN | -0.034% | -59.5% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.034% | 58.6% | 1913 |
| MPWR@2004-11-19 | MPWR | -0.032% | -56.2% | 2517 |
| ALNY@2004-05-28 | ALNY | 0.031% | 54.1% | 2517 |
| AEIS@2004-01-02 | AEIS | 0.031% | 53.4% | 2517 |
| RGEN@2004-01-02 | RGEN | -0.030% | -52.6% | 1911 |
| AMZN@2004-01-02 | AMZN | 0.030% | 51.8% | 2517 |
| ABMD@2004-01-02 | ABMD | 0.029% | 51.0% | 2516 |
| ENPH@2012-03-30 | ENPH | -0.029% | -50.2% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00120 | 199.7% | -0.2400% | -41.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00156 | 146.0% | -0.2280% | -39.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00077 | 295.4% | 0.2275% | 39.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00075 | 281.1% | -0.2113% | -36.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00074 | 168.1% | -0.1237% | -21.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00090 | 134.8% | -0.1213% | -21.1% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00139 | -84.5% | 0.1174% | 20.4% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00130 | 87.7% | -0.1137% | -19.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00052 | 193.5% | 0.1003% | 17.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00114 | -87.3% | 0.0997% | 17.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.42 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **64,115**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
