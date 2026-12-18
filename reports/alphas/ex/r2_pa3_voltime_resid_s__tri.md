# r2_pa3_voltime_resid_s__tri

Minus the linearly weighted (newest 1, oldest 1/60) in-window PCA residual sum of trading-time returns over sd, no OU fit.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.38** |
| Sharpe, gross, unsmoothed | 1.26 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.17 / 0.99 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.46 / 1.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 12% / 10% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.17 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.11 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 10.8% |
| cost-model cost a year | 3.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 1.11% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.38 | 1.10 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.26 | 1.02 |
| residual Sharpe after momentum and reversal | 1.17 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 1.46 | 1.15 |
| rank IC x 100 | 0.09 | 0.08 |
| IC t-stat | 1.17 | 0.91 |
| P&L t-stat, gross, unsmoothed | 3.11 | 2.78 |
| Sharpe, gross, best-net half-life | 1.25 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.22 |
| best-net half-life | 5 | 10 |
| style R² | 0.27 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.38 | **1.17** | -0.02 | 0.23 | 0.29 |
| unsmoothed (h0) | 1.26 | 0.99 | -0.01 | 0.27 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.28 | -0.01 | -0.10 | 0.06 | 0.15 | -0.09 | -0.44 | 0.03 | -0.17 | 0.07 | 0.14 | 0.13 | 0.12 | 0.00 | 0.27 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.27 | 1.26 | -2.18% | 4.10% | 32.5% |
| 2 | 0.05 | 1.38 | 0.08% | 1.88% | 14.9% |
| 5 | 0.23 | 1.25 | 0.36% | 1.36% | 10.8% |
| 10 | 0.20 | 1.04 | 0.32% | 1.12% | 8.9% |
| 20 | 0.11 | 0.82 | 0.20% | 0.97% | 7.7% |
| 40 | 0.04 | 0.63 | 0.08% | 0.86% | 6.8% |
| 60 | 0.00 | 0.52 | 0.01% | 0.80% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.14 | 0.17 | 0.17 | 0.15 | 0.12 | 0.12 | 0.11 | 0.10 | 0.13 | 0.13 | 0.08 | 0.07 | 0.03 | 0.05 | 0.04 | 0.02 | -0.03 | -0.03 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | 0.74 | -1.15 | 0.32 | -3.61 | 1.16 | -0.22 |
| 2013 | 0.26 | 1.40 | -0.93 | 1.56 | -3.11 | 0.85 | -0.91 |
| 2014 | 0.30 | 1.10 | -0.69 | 1.13 | -2.45 | 0.67 | -0.65 |
| 2015 | 0.17 | 1.99 | 0.21 | 1.98 | -1.66 | 1.33 | 0.03 |
| 2016 | -0.16 | 0.94 | -0.70 | 0.67 | -2.64 | 1.36 | 0.12 |
| 2017 | 0.39 | 2.49 | 0.40 | 2.38 | -2.09 | 2.63 | 1.12 |
| 2018 | 0.32 | 1.81 | 0.16 | 2.65 | -0.73 | 1.25 | -0.01 |
| 2019 | -0.35 | 0.39 | -1.37 | -0.40 | -4.07 | 0.67 | -0.61 |
| 2020 | 0.07 | 1.28 | 0.64 | 1.30 | 0.19 | 1.01 | 0.50 |
| 2021 | 0.13 | 3.11 | 1.87 | 2.64 | 0.28 | 2.93 | 1.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.38

- Top 1% of name-days: 59% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.46 (return a year 2.23% against 2.21%).
- Against the market: long side 1.02% a year (Sharpe 1.18), short side 1.18% (Sharpe 1.41; positive = its names lagged the market); long share 46%. Raw: long 8.90%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.56% | 0.58 | 0.34 |
| mid | 43% | 0.94% | 1.18 | 0.33 |
| high | 32% | 0.71% | 0.91 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.033% | 1.5% | 669 |
| TGI@2004-01-02 | TGI | 0.031% | 1.4% | 2517 |
| INSM@2004-01-02 | INSM | 0.030% | 1.4% | 2054 |
| WRLD@2004-01-02 | WRLD | 0.030% | 1.3% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.030% | 1.3% | 1825 |
| SNTA@2007-02-06 | MDGL | 0.027% | 1.2% | 1319 |
| GME@2004-01-02 | GME | 0.025% | 1.2% | 2285 |
| RVNC@2014-02-06 | RVNC | 0.025% | 1.1% | 1510 |
| HP@2004-01-02 | HP | 0.025% | 1.1% | 2517 |
| SNCR@2006-06-15 | SNCR | -0.024% | -1.1% | 1606 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00108 | 281.1% | -0.3047% | -1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00120 | 151.2% | -0.1809% | -0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00105 | 168.1% | 0.1767% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00108 | 130.4% | 0.1408% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00082 | 171.6% | 0.1401% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00115 | 119.6% | 0.1376% | 0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00056 | 199.7% | -0.1116% | -0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00117 | 92.6% | -0.1083% | -0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00094 | 112.2% | -0.1053% | -0.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00093 | 110.5% | 0.1031% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.26

- Top 1% of name-days: 64% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.33 (return a year 2.21% against 2.17%).
- Against the market: long side 1.06% a year (Sharpe 1.14), short side 1.11% (Sharpe 1.24; positive = its names lagged the market); long share 49%. Raw: long 8.95%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.50% | 0.52 | 0.34 |
| mid | 41% | 0.88% | 1.09 | 0.33 |
| high | 37% | 0.79% | 0.96 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.030% | 1.4% | 669 |
| SNCR@2006-06-15 | SNCR | -0.030% | -1.4% | 1602 |
| SNTA@2007-02-06 | MDGL | 0.030% | 1.4% | 1319 |
| TGI@2004-01-02 | TGI | 0.030% | 1.4% | 2517 |
| INSM@2004-01-02 | INSM | 0.025% | 1.2% | 2050 |
| CLVS@2011-11-16 | CLVS | 0.025% | 1.1% | 1913 |
| GEB@2004-01-02 | INO | -0.024% | -1.1% | 1305 |
| TEX@2004-01-02 | TEX | 0.023% | 1.1% | 2517 |
| TRUP@2014-07-18 | TRUP | -0.023% | -1.1% | 946 |
| LL@2007-11-09 | LL | 0.023% | 1.0% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00104 | 281.1% | -0.2927% | -1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00110 | 151.2% | -0.1664% | -0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00094 | 168.1% | 0.1587% | 0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00073 | 199.7% | -0.1465% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00108 | 130.4% | 0.1405% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00073 | 171.6% | 0.1256% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1248% | 0.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00103 | 96.0% | -0.0992% | -0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00079 | 124.5% | 0.0978% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00085 | 112.2% | -0.0956% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.07 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **11,216**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
