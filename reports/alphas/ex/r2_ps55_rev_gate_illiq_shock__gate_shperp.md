# r2_ps55_rev_gate_illiq_shock__gate_shperp

-Z_3 * 2 R(R(sh) net of R(path chop) and R(|Z_3|)).

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.04 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.03 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 13% / 10% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 2.05 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 2.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.07 |
| Sharpe, net, traded one session later | -0.79 |
| Sharpe, net of the cost model ($100M) | -2.57 |
| annual return, net of 5 bps | -0.97% |
| daily turnover | 12.3% |
| cost-model cost a year | 4.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 0.68% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.98 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.68 | 0.66 |
| residual Sharpe after momentum and reversal | 1.04 | 1.13 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 1.02 |
| rank IC x 100 | 0.09 | 0.09 |
| IC t-stat | 2.05 | 1.82 |
| P&L t-stat, gross, unsmoothed | 2.34 | 2.23 |
| Sharpe, gross, best-net half-life | 0.58 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 | -0.54 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.99 | **1.04** | 0.00 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.68 | 0.71 | -0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.04 | -0.09 | 0.02 | 0.04 | -0.04 | 0.15 | 0.11 | 0.09 | 0.12 | -0.07 | -0.05 | 0.04 | -0.04 | 0.03 | 0.07 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.99 | 0.68 | -10.82% | 11.31% | 89.8% |
| 2 | -5.12 | 0.90 | -5.90% | 6.69% | 53.1% |
| 5 | -3.18 | 0.98 | -3.70% | 4.58% | 36.4% |
| 10 | -2.07 | 0.99 | -2.43% | 3.35% | 26.6% |
| 20 | -1.31 | 0.88 | -1.61% | 2.45% | 19.4% |
| 40 | -0.85 | 0.70 | -1.14% | 1.82% | 14.4% |
| 60 | -0.68 | 0.58 | -0.97% | 1.56% | 12.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.13 | 0.16 | 0.10 | 0.05 | 0.05 | 0.11 | 0.01 | 0.00 | 0.01 | -0.02 | 0.01 | 0.02 | 0.06 | 0.10 | 0.11 | 0.09 | 0.12 | 0.14 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.05 | -1.97 | 0.71 | -12.79 | 0.36 | -0.60 |
| 2013 | 0.26 | 0.66 | -3.09 | 0.81 | -12.63 | 0.65 | -1.08 |
| 2014 | 0.05 | -0.30 | -3.87 | 0.51 | -12.75 | 0.05 | -1.27 |
| 2015 | -0.16 | -0.05 | -3.19 | -0.51 | -12.31 | -0.14 | -1.53 |
| 2016 | 0.25 | 0.75 | -2.94 | 1.03 | -10.57 | 0.52 | -1.12 |
| 2017 | -0.04 | 1.94 | -2.00 | 0.33 | -11.72 | 1.48 | -0.22 |
| 2018 | 0.29 | 1.21 | -2.14 | 2.68 | -9.35 | 0.40 | -0.91 |
| 2019 | 0.21 | 0.79 | -2.82 | 1.54 | -9.54 | -0.20 | -1.62 |
| 2020 | 0.02 | 2.70 | 0.67 | 1.04 | -5.93 | 1.82 | 0.84 |
| 2021 | -0.02 | 0.47 | -2.08 | -0.83 | -9.53 | 0.70 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.99

- Top 1% of name-days: 38% of the gross P&L (13% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 1.14% against 1.17%).
- Against the market: long side 0.62% a year (Sharpe 0.87), short side 0.54% (Sharpe 0.75; positive = its names lagged the market); long share 53%. Raw: long 8.49%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.48% | 0.56 | 0.33 |
| mid | -7% | -0.08% | -0.10 | 0.33 |
| high | 66% | 0.77% | 1.10 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.071% | 6.0% | 2328 |
| ZGNX@2010-11-23 | ZGNX | 0.044% | 3.8% | 1574 |
| ZONA@2004-01-02 | RPRX | 0.033% | 2.8% | 674 |
| UIS@2004-01-02 | UIS | 0.032% | 2.8% | 2517 |
| ALLK@2018-07-19 | ALLK | -0.032% | -2.7% | 610 |
| MTDR@2012-02-02 | MTDR | -0.030% | -2.6% | 1992 |
| ICPT@2012-10-11 | ICPT | 0.030% | 2.6% | 2014 |
| MGNX@2013-10-10 | MGNX | -0.030% | -2.5% | 1742 |
| FCEL@2004-01-02 | FCEL | 0.029% | 2.5% | 273 |
| NKTR@2004-01-02 | NKTR | -0.028% | -2.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00296 | 199.7% | 0.5913% | 5.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00163 | 172.2% | 0.2801% | 2.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00085 | 281.1% | 0.2376% | 2.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00211 | 110.5% | -0.2337% | -2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00095 | 230.9% | -0.2198% | -1.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00128 | 146.0% | -0.1871% | -1.6% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00179 | -91.8% | 0.1639% | 1.4% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00095 | 171.6% | 0.1635% | 1.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00113 | 140.1% | -0.1581% | -1.4% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00363 | -41.2% | 0.1497% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 96% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 0.75% against 0.74%).
- Against the market: long side 0.43% a year (Sharpe 0.66), short side 0.31% (Sharpe 0.46; positive = its names lagged the market); long share 58%. Raw: long 8.31%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.30% | 0.42 | 0.33 |
| mid | 30% | 0.23% | 0.34 | 0.33 |
| high | 29% | 0.21% | 0.34 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.035% | -4.7% | 1595 |
| ICPT@2012-10-11 | ICPT | 0.033% | 4.5% | 2009 |
| ZGNX@2010-11-23 | ZGNX | 0.029% | 3.9% | 1574 |
| KPTI@2013-11-06 | KPTI | 0.027% | 3.6% | 1699 |
| ONCE@2015-01-30 |  | 0.027% | 3.6% | 974 |
| CVEw@2009-11-17 | CVE | 0.026% | 3.6% | 2307 |
| KNDI@2008-03-18 | KNDI | -0.025% | -3.4% | 1007 |
| FANG@2012-10-12 | FANG | -0.025% | -3.4% | 2078 |
| SGMS@2004-01-02 | SGMS | 0.025% | 3.4% | 2517 |
| CPS@2013-10-17 | CPS | -0.025% | -3.4% | 1428 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00083 | 295.4% | -0.2459% | -3.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00080 | 281.1% | 0.2235% | 3.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00093 | 199.7% | 0.1866% | 2.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00119 | 146.0% | -0.1739% | -2.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00087 | 193.5% | -0.1678% | -2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00094 | 171.6% | 0.1611% | 2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00090 | 145.0% | 0.1306% | 1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00077 | 168.1% | 0.1291% | 1.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00097 | 119.6% | 0.1162% | 1.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00122 | 95.2% | -0.1159% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.10 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **58,970**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
