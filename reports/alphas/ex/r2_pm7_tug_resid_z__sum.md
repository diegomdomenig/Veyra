# r2_pm7_tug_resid_z__sum

rk(Ri) - rk(Ro): unscaled industry-relative leg sums, 12-1.

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.81 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.85 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 13% / 8% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 3.25 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 3.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.56 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 0.95% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / 1.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.26 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.68 | 0.03 |
| residual Sharpe after momentum and reversal | 0.81 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.30 |
| rank IC x 100 | 0.27 | 0.37 |
| IC t-stat | 3.25 | 2.84 |
| P&L t-stat, gross, unsmoothed | 1.98 | 0.09 |
| Sharpe, gross, best-net half-life | 0.86 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.86 | **0.81** | 0.15 | -0.02 | 0.17 |
| unsmoothed (h0) | 0.68 | 0.60 | 0.17 | -0.02 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.04 | -0.19 | 0.03 | -0.02 | -0.28 | 0.38 | 0.06 | 0.10 | 0.19 | -0.11 | -0.12 | 0.05 | -0.04 | -0.03 | 0.31 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.68 | 0.01% | 0.95% | 7.6% |
| 2 | 0.26 | 0.69 | 0.46% | 0.51% | 4.0% |
| 5 | 0.34 | 0.71 | 0.60% | 0.40% | 3.2% |
| 10 | 0.39 | 0.73 | 0.69% | 0.34% | 2.7% |
| 20 | 0.44 | 0.76 | 0.76% | 0.31% | 2.5% |
| 40 | 0.51 | 0.82 | 0.88% | 0.29% | 2.3% |
| 60 | 0.55 | 0.86 | 0.95% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.26 | 0.28 | 0.27 | 0.28 | 0.29 | 0.31 | 0.31 | 0.31 | 0.32 | 0.32 | 0.32 | 0.31 | 0.32 | 0.33 | 0.33 | 0.34 | 0.35 | 0.35 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 2.07 | 1.76 | 1.62 | 0.94 | 2.07 | 1.76 |
| 2013 | 0.25 | 1.93 | 1.56 | 1.61 | 0.73 | 1.93 | 1.56 |
| 2014 | 0.14 | 1.22 | 0.84 | 1.33 | 0.40 | 1.22 | 0.84 |
| 2015 | 0.24 | 0.54 | 0.17 | 0.99 | 0.17 | 0.54 | 0.17 |
| 2016 | 0.18 | 2.25 | 1.92 | 2.27 | 1.55 | 2.25 | 1.92 |
| 2017 | -0.04 | 0.75 | 0.42 | 1.15 | 0.35 | 0.75 | 0.42 |
| 2018 | 1.11 | 2.46 | 2.14 | 2.58 | 1.87 | 2.46 | 2.14 |
| 2019 | 0.34 | -0.43 | -0.71 | 0.14 | -0.53 | -0.43 | -0.71 |
| 2020 | 0.00 | -0.42 | -0.70 | -1.38 | -1.86 | -0.42 | -0.70 |
| 2021 | 0.03 | -0.21 | -0.46 | -0.85 | -1.47 | -0.21 | -0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.86

- Top 1% of name-days: 14% of the gross P&L (13% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.44% against 1.49%).
- Against the market: long side 0.39% a year (Sharpe 0.38), short side 1.09% (Sharpe 0.92; positive = its names lagged the market); long share 26%. Raw: long 8.25%, short -6.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 1.06% | 1.11 | 0.36 |
| mid | 31% | 0.46% | 0.50 | 0.33 |
| high | -2% | -0.03% | -0.04 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.054% | -3.6% | 525 |
| NVAX@2004-01-02 | NVAX | -0.048% | -3.2% | 985 |
| CVNA@2017-04-28 | CVNA | 0.043% | 2.9% | 903 |
| TGH@2007-10-10 | TGH | 0.041% | 2.8% | 2517 |
| W@2014-10-02 | W | 0.041% | 2.7% | 1574 |
| CYTK@2004-04-29 | CYTK | 0.034% | 2.3% | 1155 |
| TEAM@2015-12-10 | TEAM | 0.034% | 2.3% | 1279 |
| MOXC@2016-11-15 | MOXC | -0.033% | -2.2% | 85 |
| UNFI@2004-01-02 | UNFI | 0.033% | 2.2% | 2517 |
| CGNX@2004-01-02 | CGNX | 0.033% | 2.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00163 | 171.6% | -0.2797% | -1.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00157 | 146.0% | -0.2297% | -1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00102 | 199.7% | -0.2040% | -1.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00064 | 281.1% | 0.1813% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00077 | 230.9% | -0.1774% | -1.2% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00221 | 74.3% | -0.1641% | -1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00134 | 120.1% | 0.1610% | 1.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00145 | 103.9% | -0.1508% | -1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00086 | 168.1% | -0.1445% | -1.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00121 | 110.5% | 0.1339% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 7% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.16% against 1.21%).
- Against the market: long side 0.32% a year (Sharpe 0.32), short side 0.86% (Sharpe 0.72; positive = its names lagged the market); long share 27%. Raw: long 8.19%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 0.86% | 0.88 | 0.36 |
| mid | 44% | 0.53% | 0.59 | 0.33 |
| high | -15% | -0.18% | -0.21 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.043% | -3.6% | 985 |
| MRNA@2018-12-07 | MRNA | -0.042% | -3.5% | 525 |
| CVNA@2017-04-28 | CVNA | 0.041% | 3.4% | 903 |
| TGH@2007-10-10 | TGH | 0.039% | 3.2% | 2517 |
| UNFI@2004-01-02 | UNFI | 0.036% | 3.0% | 2517 |
| TDSC@2004-01-02 | DDD | -0.035% | -2.9% | 2434 |
| EDIT@2016-02-03 | EDIT | -0.033% | -2.7% | 1219 |
| BE@2018-07-25 | BE | 0.033% | 2.7% | 547 |
| CYTK@2004-04-29 | CYTK | 0.032% | 2.7% | 1155 |
| W@2014-10-02 | W | 0.031% | 2.5% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00134 | 171.6% | -0.2295% | -1.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00146 | 146.0% | -0.2126% | -1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00093 | 199.7% | -0.1853% | -1.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00130 | 120.1% | 0.1563% | 1.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00102 | 151.2% | -0.1544% | -1.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00053 | 281.1% | 0.1497% | 1.2% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00201 | 74.3% | -0.1494% | -1.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00155 | 85.3% | 0.1321% | 1.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00129 | 91.1% | -0.1179% | -1.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00111 | 103.9% | -0.1153% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.26 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **18,720**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
