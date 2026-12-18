# r2_pr46_lottery_x_cgo__hi_gain

Lot x max(xr(gain against the 252-session high), 0): near the high.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.25 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.54 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -116% / 12% / 19% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.77 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / 0.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.33.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.38 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.08 | 0.01 |
| residual Sharpe after momentum and reversal | 0.25 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.35 |
| rank IC x 100 | 0.05 | -0.15 |
| IC t-stat | 0.77 | -1.54 |
| P&L t-stat, gross, unsmoothed | -0.22 | 0.04 |
| Sharpe, gross, best-net half-life | 0.44 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.25** | 0.31 | -0.01 | 0.59 |
| unsmoothed (h0) | -0.08 | 0.24 | 0.16 | -0.24 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.18 | -0.06 | 0.05 | 0.01 | -0.15 | 0.69 | -0.02 | 0.26 | 0.31 | -0.30 | -0.25 | -0.07 | -0.14 | 0.20 | 0.63 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.79 | -0.08 | -2.96% | 2.58% | 20.5% |
| 2 | -1.08 | -0.11 | -1.78% | 1.35% | 10.7% |
| 5 | -0.79 | -0.07 | -1.31% | 0.95% | 7.5% |
| 10 | -0.51 | 0.06 | -0.86% | 0.71% | 5.7% |
| 20 | -0.21 | 0.24 | -0.36% | 0.54% | 4.3% |
| 40 | 0.02 | 0.38 | 0.03% | 0.41% | 3.3% |
| 60 | 0.10 | 0.44 | 0.19% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.04 | 0.01 | 0.01 | 0.04 | 0.04 | 0.03 | 0.02 | 0.04 | 0.08 | 0.05 | 0.06 | 0.06 | 0.08 | 0.07 | 0.06 | 0.09 | 0.14 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 1.00 | 0.53 | 0.70 | -1.80 | 1.00 | 0.53 |
| 2013 | 0.28 | 2.30 | 1.77 | 2.28 | -1.37 | 2.30 | 1.77 |
| 2014 | 0.01 | 0.47 | -0.02 | 0.60 | -2.24 | 0.47 | -0.02 |
| 2015 | -0.10 | 0.46 | 0.13 | 0.33 | -1.79 | 0.46 | 0.13 |
| 2016 | -0.12 | -0.65 | -1.09 | -1.54 | -4.09 | -0.65 | -1.09 |
| 2017 | -0.13 | 0.69 | 0.26 | -0.22 | -2.76 | 0.69 | 0.26 |
| 2018 | 0.09 | 0.48 | 0.08 | 0.24 | -2.26 | 0.48 | 0.08 |
| 2019 | 0.12 | 0.42 | 0.07 | 0.51 | -1.75 | 0.42 | 0.07 |
| 2020 | -0.24 | -0.05 | -0.26 | -1.39 | -2.13 | -0.05 | -0.26 |
| 2021 | 0.38 | 0.64 | 0.36 | 0.84 | -1.08 | 0.64 | 0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: -116% of the gross P&L (12% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.98% against 0.81%).
- Against the market: long side 0.79% a year (Sharpe 0.38), short side 0.03% (Sharpe 0.02; positive = its names lagged the market); long share 97%. Raw: long 8.65%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.43% | 0.46 | 0.30 |
| mid | 36% | 0.29% | 0.34 | 0.32 |
| high | 11% | 0.09% | 0.10 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.049% | 6.1% | 2517 |
| GME@2004-01-02 | GME | -0.046% | -5.7% | 2285 |
| RNG@2013-09-27 | RNG | 0.044% | 5.4% | 1435 |
| GNRC@2010-02-11 | GNRC | 0.038% | 4.7% | 2400 |
| NVAX@2004-01-02 | NVAX | -0.036% | -4.5% | 985 |
| SQ@2015-11-19 | SQ | 0.036% | 4.4% | 1100 |
| WTW@2004-01-02 | WW | 0.033% | 4.1% | 2411 |
| IPHI@2010-11-11 |  | 0.033% | 4.1% | 1351 |
| CNC@2004-01-02 | CNC | 0.033% | 4.0% | 2517 |
| SNPS@2004-01-02 | SNPS | -0.032% | -4.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00204 | 98.0% | 0.2003% | 2.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00094 | 151.2% | -0.1428% | -1.8% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00170 | 83.4% | 0.1419% | 1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00080 | 168.1% | -0.1352% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00068 | 193.5% | -0.1312% | -1.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00136 | 95.9% | -0.1304% | -1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00056 | 230.9% | -0.1301% | -1.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00127 | 95.2% | -0.1212% | -1.5% |  |
| 2018-08-10 | TTD@2016-09-21 | TTD | -0.00301 | 37.1% | -0.1117% | -1.4% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00138 | -75.9% | -0.1046% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: 457% of the gross P&L (11% of the absolute contributions); top 10 names: -85%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.05% against -0.13%).
- Against the market: long side -0.06% a year (Sharpe -0.02), short side -0.07% (Sharpe -0.04; positive = its names lagged the market); long share 44%. Raw: long 7.82%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | -0.11% | -0.13 | 0.29 |
| mid | 71% | -0.09% | -0.12 | 0.33 |
| high | -54% | 0.07% | 0.09 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.029% | -22.3% | 2517 |
| WTW@2004-01-02 | WW | 0.027% | -20.9% | 2411 |
| CREE@2004-01-02 | WOLF | 0.027% | -20.5% | 2517 |
| LOGI@2004-01-02 | LOGI | 0.026% | -19.9% | 2517 |
| PNK@2004-01-02 |  | 0.025% | -19.4% | 1719 |
| BWS@2004-01-02 | CAL | -0.025% | 19.1% | 2517 |
| GNRC@2010-02-11 | GNRC | 0.025% | -19.0% | 2400 |
| IACI@2004-01-02 |  | 0.024% | -18.4% | 2139 |
| MYGN@2004-01-02 | MYGN | -0.024% | 18.3% | 2517 |
| ECPG@2004-01-02 | ECPG | -0.023% | 17.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00074 | 170.8% | -0.1268% | 9.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00129 | 98.0% | 0.1265% | -9.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00063 | 151.2% | -0.0953% | 7.3% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00103 | -82.8% | -0.0851% | 6.5% | yes |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00109 | -75.9% | -0.0830% | 6.4% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00132 | 62.9% | 0.0829% | -6.4% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00096 | 85.3% | 0.0822% | -6.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00088 | 92.6% | 0.0815% | -6.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00072 | 112.4% | 0.0810% | -6.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00033 | 230.9% | -0.0761% | 5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.14 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **28,296**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
