# r2_ps55_rev_gate_illiq_shock__gate_spread

-Z_3 * 2 R(sh): the spread gate term alone.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.97 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.97 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 13% / 13% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 2.42 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 2.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.54 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.05 |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -2.44 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 12.3% |
| cost-model cost a year | 4.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / 0.68% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.95 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.76 | 0.68 |
| residual Sharpe after momentum and reversal | 0.97 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.97 |
| rank IC x 100 | 0.11 | 0.11 |
| IC t-stat | 2.42 | 2.14 |
| P&L t-stat, gross, unsmoothed | 2.54 | 2.31 |
| Sharpe, gross, best-net half-life | 0.61 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 | -0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.96 | **0.97** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.76 | 0.77 | 0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.02 | -0.08 | 0.02 | 0.04 | -0.03 | 0.15 | 0.10 | 0.09 | 0.12 | -0.06 | -0.04 | 0.05 | -0.03 | 0.04 | 0.07 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.78 | 0.76 | -10.56% | 11.12% | 88.3% |
| 2 | -5.04 | 0.90 | -5.83% | 6.62% | 52.6% |
| 5 | -3.18 | 0.94 | -3.70% | 4.55% | 36.1% |
| 10 | -2.05 | 0.96 | -2.44% | 3.33% | 26.4% |
| 20 | -1.27 | 0.88 | -1.58% | 2.43% | 19.3% |
| 40 | -0.79 | 0.71 | -1.08% | 1.80% | 14.3% |
| 60 | -0.60 | 0.61 | -0.90% | 1.55% | 12.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.12 | 0.17 | 0.10 | 0.05 | 0.05 | 0.09 | -0.00 | -0.00 | 0.01 | -0.01 | 0.00 | 0.01 | 0.04 | 0.09 | 0.11 | 0.12 | 0.13 | 0.14 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.20 | -1.74 | 1.23 | -11.49 | 0.52 | -0.40 |
| 2013 | 0.29 | 0.68 | -2.97 | 0.79 | -12.32 | 0.64 | -1.06 |
| 2014 | 0.07 | 0.02 | -3.22 | 0.62 | -12.48 | 0.42 | -0.64 |
| 2015 | -0.19 | -0.16 | -3.28 | -0.68 | -12.25 | -0.24 | -1.61 |
| 2016 | 0.25 | 1.05 | -2.65 | 1.32 | -10.16 | 0.72 | -0.92 |
| 2017 | 0.01 | 1.89 | -1.94 | 0.52 | -11.19 | 1.36 | -0.31 |
| 2018 | 0.32 | 0.90 | -2.40 | 2.88 | -8.93 | 0.38 | -0.90 |
| 2019 | 0.20 | 0.77 | -2.87 | 1.52 | -9.28 | -0.23 | -1.72 |
| 2020 | -0.03 | 2.51 | 0.46 | 0.72 | -6.43 | 1.68 | 0.73 |
| 2021 | -0.00 | 0.33 | -2.19 | -0.62 | -9.06 | 0.65 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.96

- Top 1% of name-days: 26% of the gross P&L (13% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 1.09% against 1.14%).
- Against the market: long side 0.63% a year (Sharpe 0.86), short side 0.51% (Sharpe 0.71; positive = its names lagged the market); long share 55%. Raw: long 8.49%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.47% | 0.54 | 0.33 |
| mid | -6% | -0.07% | -0.09 | 0.33 |
| high | 65% | 0.74% | 1.06 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.073% | 6.4% | 2328 |
| ICPT@2012-10-11 | ICPT | 0.054% | 4.8% | 2014 |
| ZGNX@2010-11-23 | ZGNX | 0.044% | 3.8% | 1574 |
| MGNX@2013-10-10 | MGNX | -0.032% | -2.8% | 1742 |
| UIS@2004-01-02 | UIS | 0.032% | 2.8% | 2517 |
| ZONA@2004-01-02 | RPRX | 0.032% | 2.8% | 674 |
| NKTR@2004-01-02 | NKTR | -0.031% | -2.7% | 2517 |
| MTDR@2012-02-02 | MTDR | -0.029% | -2.5% | 1992 |
| ALLK@2018-07-19 | ALLK | -0.028% | -2.5% | 610 |
| FCEL@2004-01-02 | FCEL | 0.028% | 2.5% | 273 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00304 | 199.7% | 0.6080% | 5.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00169 | 281.1% | 0.4760% | 4.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00168 | 172.2% | 0.2885% | 2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00102 | 230.9% | -0.2344% | -2.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00173 | 110.5% | -0.1917% | -1.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00123 | 146.0% | -0.1790% | -1.6% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00189 | -91.8% | 0.1734% | 1.5% | yes |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00114 | 140.1% | -0.1598% | -1.4% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00384 | -41.2% | 0.1581% | 1.4% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | 0.00219 | -60.9% | -0.1332% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.76

- Top 1% of name-days: 76% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 0.82% against 0.82%).
- Against the market: long side 0.50% a year (Sharpe 0.76), short side 0.32% (Sharpe 0.48; positive = its names lagged the market); long share 61%. Raw: long 8.38%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.36% | 0.50 | 0.33 |
| mid | 32% | 0.26% | 0.39 | 0.33 |
| high | 23% | 0.19% | 0.31 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.033% | -4.0% | 1595 |
| ICPT@2012-10-11 | ICPT | 0.030% | 3.7% | 2009 |
| ZGNX@2010-11-23 | ZGNX | 0.030% | 3.6% | 1574 |
| KNDI@2008-03-18 | KNDI | -0.027% | -3.3% | 1007 |
| CPS@2013-10-17 | CPS | -0.027% | -3.3% | 1428 |
| ONCE@2015-01-30 |  | 0.026% | 3.2% | 974 |
| CVEw@2009-11-17 | CVE | 0.025% | 3.1% | 2307 |
| ZONA@2004-01-02 | RPRX | 0.025% | 3.0% | 674 |
| ASPS@2009-08-10 | ASPS | 0.024% | 3.0% | 2223 |
| RETA@2016-05-26 | RETA | -0.024% | -3.0% | 833 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00080 | 295.4% | -0.2366% | -2.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00077 | 281.1% | 0.2156% | 2.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00098 | 199.7% | 0.1953% | 2.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00119 | 146.0% | -0.1732% | -2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1506% | 1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00085 | 168.1% | 0.1434% | 1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00069 | 193.5% | -0.1344% | -1.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00089 | 145.0% | 0.1286% | 1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00070 | 172.2% | 0.1200% | 1.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00098 | 121.7% | 0.1194% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.09 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **56,856**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
