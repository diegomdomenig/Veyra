# r2_pr2_lowrisk_short_leg_kink__xsty_k90

As __xsty with the kink at 0.9 (plateau check).

Family PX-R, catalogue idea PR2; neutralisation: industry+style:beta,vol,size,resvol,liquidity; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.38 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -121% / 12% / -14% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 3.85 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 3.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.80 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.24% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style:beta,vol,size,resvol,liquidity** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.49.

| metric | **industry+style:beta,vol,size,resvol,liquidity** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 0.08 |
| residual Sharpe after momentum and reversal | 0.38 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.20 |
| rank IC x 100 | 0.32 | 0.56 |
| IC t-stat | 3.85 | 5.44 |
| P&L t-stat, gross, unsmoothed | 2.13 | 0.26 |
| Sharpe, gross, best-net half-life | 0.34 | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style:beta,vol,size,resvol,liquidity): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.70 | **0.38** | 0.02 | 0.21 | 0.21 |
| unsmoothed (h0) | 0.70 | 0.38 | 0.02 | 0.21 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.01 | -0.29 | 0.12 | -0.04 | -0.21 | -0.20 | -0.10 | 0.11 | -0.02 | 0.02 | 0.05 | 0.23 | 0.12 | -0.02 | 0.24 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.70 | -1.31% | 2.20% | 17.5% |
| 2 | -0.24 | 0.70 | -0.39% | 1.26% | 10.0% |
| 5 | -0.13 | 0.61 | -0.20% | 0.93% | 7.4% |
| 10 | -0.10 | 0.52 | -0.16% | 0.73% | 5.8% |
| 20 | -0.09 | 0.41 | -0.14% | 0.57% | 4.6% |
| 40 | -0.07 | 0.35 | -0.12% | 0.46% | 3.7% |
| 60 | -0.04 | 0.34 | -0.07% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.29 | 0.31 | 0.29 | 0.29 | 0.26 | 0.28 | 0.26 | 0.24 | 0.24 | 0.24 | 0.21 | 0.21 | 0.18 | 0.19 | 0.20 | 0.17 | 0.20 | 0.16 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 2.12 | -0.05 | 2.12 | -0.05 | 2.42 | 1.92 |
| 2013 | 0.03 | -0.63 | -2.82 | -0.63 | -2.82 | 0.66 | 0.19 |
| 2014 | 0.19 | 0.82 | -1.30 | 0.82 | -1.30 | 0.60 | 0.15 |
| 2015 | 0.11 | 0.47 | -1.41 | 0.47 | -1.41 | 0.66 | 0.22 |
| 2016 | 0.09 | -0.29 | -1.86 | -0.29 | -1.86 | -0.36 | -0.77 |
| 2017 | 0.78 | 1.12 | -0.68 | 1.12 | -0.68 | 0.84 | 0.43 |
| 2018 | 0.10 | -0.06 | -1.89 | -0.06 | -1.89 | -0.96 | -1.36 |
| 2019 | 0.48 | 1.12 | -0.71 | 1.12 | -0.71 | 0.21 | -0.21 |
| 2020 | 0.58 | 1.49 | 0.60 | 1.49 | 0.60 | -0.03 | -0.34 |
| 2021 | 0.41 | 0.60 | -0.56 | 0.60 | -0.56 | 0.31 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.70

- Top 1% of name-days: -121% of the gross P&L (12% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.27% against 1.15%).
- Against the market: long side 0.35% a year (Sharpe 0.31), short side 0.77% (Sharpe 0.54; positive = its names lagged the market); long share 31%. Raw: long 8.22%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.08% | 0.09 | 0.32 |
| mid | 94% | 1.08% | 1.06 | 0.34 |
| high | -1% | -0.01% | -0.02 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWH@2016-10-07 | CWH | -0.042% | -3.6% | 1024 |
| TSLA@2010-06-29 | TSLA | -0.042% | -3.6% | 2517 |
| AMD@2004-01-02 | AMD | -0.039% | -3.4% | 1532 |
| TGI@2004-01-02 | TGI | -0.039% | -3.4% | 2517 |
| WLL@2004-01-02 | WLL | 0.038% | 3.3% | 2077 |
| NBIX@2004-01-02 | NBIX | 0.036% | 3.1% | 2454 |
| TTD@2016-09-21 | TTD | -0.034% | -3.0% | 1024 |
| MRO@2004-01-02 | MRO | -0.034% | -3.0% | 2454 |
| MGNX@2013-10-10 | MGNX | 0.031% | 2.7% | 1696 |
| ZGNX@2010-11-23 | ZGNX | -0.031% | -2.7% | 1528 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00109 | 193.5% | -0.2111% | -1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00107 | 168.1% | -0.1803% | -1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00076 | 230.9% | 0.1746% | 1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00132 | 130.0% | 0.1715% | 1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00092 | 172.2% | -0.1584% | -1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00047 | 295.4% | -0.1390% | -1.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00119 | 108.0% | 0.1289% | 1.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00114 | 112.2% | 0.1276% | 1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00107 | 119.6% | 0.1274% | 1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00084 | 151.2% | -0.1273% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.44 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **9,648**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
