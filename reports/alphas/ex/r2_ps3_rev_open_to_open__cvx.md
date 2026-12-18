# r2_ps3_rev_open_to_open__cvx

Diagnostic: minus cvx(t-1) alone over sigma (yesterday's close against its VWAP, traded a day later): the other half of __v2o.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.28** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.08 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.32 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 77% / 13% / -0% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.00 |
| IC t-stat (Newey-West, 10 lags) | 0.00 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.48 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -1.64 |
| annual return, net of 5 bps | -0.97% |
| daily turnover | 15.0% |
| cost-model cost a year | 5.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 0.64% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.28 | 1.02 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.81 | 0.40 |
| residual Sharpe after momentum and reversal | 1.08 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 1.32 | 1.05 |
| rank IC x 100 | 0.00 | 0.01 |
| IC t-stat | 0.00 | 0.07 |
| P&L t-stat, gross, unsmoothed | 1.98 | 1.16 |
| Sharpe, gross, best-net half-life | 0.40 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.28 | **1.08** | -0.04 | 0.52 | 0.55 |
| unsmoothed (h0) | 0.81 | 0.49 | -0.00 | 0.29 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.25 | -0.00 | -0.11 | 0.04 | 0.25 | -0.59 | -0.35 | -0.33 | -0.24 | 0.30 | 0.36 | 0.28 | 0.27 | -0.19 | 0.63 | -0.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.70 | 0.81 | -15.13% | 16.70% | 132.5% |
| 2 | -2.48 | 1.28 | -6.59% | 9.74% | 77.3% |
| 5 | -1.25 | 1.27 | -3.31% | 6.45% | 51.2% |
| 10 | -0.70 | 1.12 | -1.84% | 4.55% | 36.1% |
| 20 | -0.44 | 0.84 | -1.18% | 3.19% | 25.3% |
| 40 | -0.34 | 0.56 | -0.95% | 2.26% | 18.0% |
| 60 | -0.34 | 0.40 | -0.97% | 1.88% | 15.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.03 | 0.12 | -0.13 | -0.07 | 0.17 | -0.10 | 0.05 | -0.15 | -0.12 | 0.15 | 0.07 | 0.06 | -0.03 | 0.07 | 0.00 | -0.03 | 0.05 | -0.08 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 1.91 | -4.43 | 1.90 | -9.90 | 1.34 | 0.43 |
| 2013 | 0.07 | 2.81 | -5.44 | 2.06 | -13.42 | 0.82 | -0.44 |
| 2014 | -0.26 | 0.02 | -5.28 | -0.85 | -11.05 | -0.12 | -1.22 |
| 2015 | 0.37 | 2.54 | -2.42 | 1.40 | -7.47 | -1.07 | -1.76 |
| 2016 | -0.11 | 0.85 | -4.11 | 1.06 | -7.85 | 1.64 | 0.53 |
| 2017 | 0.35 | 1.04 | -5.42 | 1.06 | -11.17 | 0.37 | -0.52 |
| 2018 | 0.25 | 0.62 | -5.63 | 1.49 | -10.19 | -0.97 | -1.82 |
| 2019 | -0.90 | -0.15 | -6.10 | -2.09 | -13.41 | 0.79 | 0.02 |
| 2020 | 0.31 | 2.52 | 0.85 | 1.89 | -1.72 | 0.58 | 0.15 |
| 2021 | -0.45 | 1.01 | -2.29 | 0.20 | -5.55 | 1.11 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.28

- Top 1% of name-days: 77% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.32 (return a year 3.37% against 3.40%).
- Against the market: long side 1.92% a year (Sharpe 1.27), short side 1.48% (Sharpe 1.15; positive = its names lagged the market); long share 56%. Raw: long 9.79%, short -6.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.90% | 0.74 | 0.35 |
| mid | 44% | 1.50% | 1.23 | 0.34 |
| high | 29% | 1.00% | 0.87 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.049% | -1.4% | 2328 |
| CZR@2012-02-08 |  | -0.042% | -1.2% | 1823 |
| PCR@2004-01-02 | TPC | 0.036% | 1.1% | 2517 |
| LAZ@2005-05-05 | LAZ | 0.033% | 1.0% | 2517 |
| AIMT@2015-08-06 |  | 0.033% | 1.0% | 936 |
| INSM@2004-01-02 | INSM | 0.032% | 1.0% | 2055 |
| ZAGG@2009-11-10 | ZAGG | 0.032% | 0.9% | 1087 |
| ALNY@2004-05-28 | ALNY | -0.031% | -0.9% | 2517 |
| ONCE@2015-01-30 |  | -0.030% | -0.9% | 982 |
| GME@2004-01-02 | GME | -0.029% | -0.9% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00204 | 171.6% | 0.3501% | 1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00120 | 199.7% | -0.2397% | -0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00170 | 120.1% | -0.2036% | -0.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00153 | 92.7% | -0.1414% | -0.4% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00168 | 84.4% | 0.1414% | 0.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00047 | 281.1% | -0.1330% | -0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00132 | 95.2% | -0.1261% | -0.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00184 | 67.9% | -0.1252% | -0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00070 | 170.8% | 0.1200% | 0.4% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | -0.00336 | -35.6% | 0.1196% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.81

- Top 1% of name-days: 77% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 1.75% against 1.82%).
- Against the market: long side 0.89% a year (Sharpe 0.69), short side 0.93% (Sharpe 0.83; positive = its names lagged the market); long share 49%. Raw: long 8.77%, short -6.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.38% | 0.37 | 0.34 |
| mid | 51% | 0.92% | 0.79 | 0.34 |
| high | 29% | 0.52% | 0.50 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.045% | -2.5% | 2285 |
| ALNY@2004-05-28 | ALNY | -0.030% | -1.6% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.028% | 1.6% | 1491 |
| MBI@2004-01-02 | MBI | -0.028% | -1.5% | 2517 |
| RAD@2004-01-02 | RAD | -0.028% | -1.5% | 1488 |
| GIII@2004-01-02 | GIII | 0.027% | 1.5% | 2517 |
| MHO@2004-01-02 | MHO | -0.027% | -1.5% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.025% | -1.4% | 2013 |
| CVM@2004-01-02 | CVM | 0.025% | 1.4% | 588 |
| GBX@2004-01-02 | GBX | 0.024% | 1.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00111 | 281.1% | -0.3112% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00099 | 193.5% | 0.1912% | 1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00121 | 134.8% | 0.1637% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00092 | 168.1% | 0.1554% | 0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00087 | 171.6% | 0.1491% | 0.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00141 | 103.9% | -0.1464% | -0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00105 | 130.4% | -0.1370% | -0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00059 | 230.9% | -0.1369% | -0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00093 | 146.0% | 0.1357% | 0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00105 | 124.5% | 0.1302% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | 0.07 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **6,484**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
