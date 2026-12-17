# r2_ps3_rev_open_to_open__cvx

Diagnostic: minus cvx(t-1) alone over sigma (yesterday's close against its VWAP, traded a day later): the other half of __v2o.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.27** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.11 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.31 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 76% / 13% / -0% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.20 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.45 |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -1.60 |
| annual return, net of 5 bps | -0.99% |
| daily turnover | 15.0% |
| cost-model cost a year | 5.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 0.62% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.27 | 1.01 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.82 | 0.41 |
| residual Sharpe after momentum and reversal | 1.11 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 1.31 | 1.05 |
| rank IC x 100 | 0.02 | 0.03 |
| IC t-stat | 0.20 | 0.18 |
| P&L t-stat, gross, unsmoothed | 2.02 | 1.18 |
| Sharpe, gross, best-net half-life | 0.39 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.62 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.27 | **1.11** | -0.04 | 0.53 | 0.55 |
| unsmoothed (h0) | 0.82 | 0.52 | -0.00 | 0.30 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.26 | 0.02 | -0.11 | 0.04 | 0.22 | -0.59 | -0.35 | -0.33 | -0.23 | 0.25 | 0.36 | 0.27 | 0.15 | -0.21 | 0.62 | -0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.59 | 0.82 | -15.07% | 16.70% | 132.5% |
| 2 | -2.45 | 1.27 | -6.57% | 9.74% | 77.3% |
| 5 | -1.24 | 1.26 | -3.31% | 6.45% | 51.2% |
| 10 | -0.70 | 1.11 | -1.86% | 4.55% | 36.1% |
| 20 | -0.45 | 0.83 | -1.21% | 3.19% | 25.3% |
| 40 | -0.35 | 0.54 | -0.99% | 2.27% | 18.0% |
| 60 | -0.34 | 0.39 | -0.99% | 1.89% | 15.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.05 | 0.14 | -0.13 | -0.07 | 0.19 | -0.10 | 0.05 | -0.15 | -0.10 | 0.15 | 0.07 | 0.06 | -0.02 | 0.06 | 0.01 | -0.04 | 0.05 | -0.07 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 2.02 | -4.34 | 2.06 | -9.72 | 1.35 | 0.43 |
| 2013 | 0.12 | 2.83 | -5.57 | 2.26 | -13.47 | 0.81 | -0.47 |
| 2014 | -0.25 | 0.09 | -5.21 | -0.86 | -10.97 | -0.05 | -1.16 |
| 2015 | 0.37 | 2.60 | -2.35 | 1.45 | -7.33 | -0.90 | -1.58 |
| 2016 | -0.07 | 0.93 | -4.03 | 1.19 | -7.76 | 1.56 | 0.44 |
| 2017 | 0.42 | 1.14 | -5.26 | 1.23 | -10.92 | 0.44 | -0.47 |
| 2018 | 0.25 | 0.46 | -5.68 | 1.30 | -10.16 | -1.07 | -1.91 |
| 2019 | -0.85 | 0.00 | -6.00 | -2.00 | -13.27 | 0.72 | -0.04 |
| 2020 | 0.25 | 2.42 | 0.78 | 1.80 | -1.74 | 0.51 | 0.08 |
| 2021 | -0.45 | 0.94 | -2.33 | 0.20 | -5.51 | 1.09 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.27

- Top 1% of name-days: 76% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 3.38% against 3.42%).
- Against the market: long side 1.92% a year (Sharpe 1.26), short side 1.50% (Sharpe 1.15; positive = its names lagged the market); long share 56%. Raw: long 9.77%, short -6.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.95% | 0.77 | 0.35 |
| mid | 43% | 1.47% | 1.21 | 0.34 |
| high | 29% | 1.01% | 0.87 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.050% | -1.5% | 2328 |
| CZR@2004-01-06 | CZR | -0.037% | -1.1% | 2162 |
| PCR@2004-01-02 | TPC | 0.036% | 1.1% | 2517 |
| LAZ@2005-05-05 | LAZ | 0.033% | 1.0% | 2517 |
| INSM@2004-01-02 | INSM | 0.033% | 1.0% | 2055 |
| ALNY@2004-05-28 | ALNY | -0.031% | -0.9% | 2517 |
| AIMT@2015-08-06 |  | 0.031% | 0.9% | 936 |
| ONCE@2015-01-30 |  | -0.030% | -0.9% | 982 |
| NAHC@2005-04-21 | HOLI | 0.028% | 0.8% | 2390 |
| MXWL@2004-01-02 | MXWL | -0.028% | -0.8% | 901 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00204 | 171.6% | 0.3500% | 1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00121 | 199.7% | -0.2416% | -0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00172 | 120.1% | -0.2068% | -0.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00172 | 84.4% | 0.1453% | 0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00153 | 92.7% | -0.1422% | -0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00133 | 95.2% | -0.1271% | -0.4% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00156 | 80.4% | -0.1255% | -0.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00182 | 67.9% | -0.1235% | -0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00072 | 168.1% | 0.1215% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00101 | 119.6% | 0.1210% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.82

- Top 1% of name-days: 76% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.79% against 1.88%).
- Against the market: long side 0.91% a year (Sharpe 0.69), short side 0.98% (Sharpe 0.86; positive = its names lagged the market); long share 48%. Raw: long 8.76%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.43% | 0.42 | 0.34 |
| mid | 48% | 0.91% | 0.79 | 0.34 |
| high | 29% | 0.54% | 0.51 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.044% | -2.3% | 2285 |
| ALNY@2004-05-28 | ALNY | -0.030% | -1.6% | 2517 |
| MBI@2004-01-02 | MBI | -0.029% | -1.5% | 2517 |
| RAD@2004-01-02 | RAD | -0.028% | -1.5% | 1488 |
| CHRS@2014-11-06 | CHRS | 0.028% | 1.5% | 1491 |
| CENX@2004-01-02 | CENX | 0.027% | 1.4% | 2078 |
| ICPT@2004-01-02 | ICPT | -0.026% | -1.4% | 2013 |
| MHO@2004-01-02 | MHO | -0.026% | -1.4% | 2517 |
| GIII@2004-01-02 | GIII | 0.025% | 1.4% | 2517 |
| WTW@2004-01-02 | WW | -0.024% | -1.3% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00113 | 281.1% | -0.3184% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00098 | 193.5% | 0.1905% | 1.0% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00092 | 188.8% | 0.1741% | 0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00124 | 134.8% | 0.1673% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00094 | 168.1% | 0.1585% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00087 | 171.6% | 0.1492% | 0.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00131 | 103.9% | -0.1360% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00104 | 130.4% | -0.1357% | -0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00092 | 146.0% | 0.1339% | 0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00105 | 124.5% | 0.1310% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.09 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **1,052**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
