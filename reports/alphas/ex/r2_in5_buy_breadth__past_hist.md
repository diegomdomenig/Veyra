# r2_in5_buy_breadth__past_hist

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; past buying in general: -(mean NB of the windows ending every 63 sessions from 63 to 756 before) where NB = 0, else 0; W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.62 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.78 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -114% / 11% / -12% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 2.17 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 61% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 0.32% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.42 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.67 | 0.41 |
| residual Sharpe after momentum and reversal | 0.62 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.49 |
| rank IC x 100 | 0.11 | 0.22 |
| IC t-stat | 2.17 | 3.53 |
| P&L t-stat, gross, unsmoothed | 2.12 | 1.28 |
| Sharpe, gross, best-net half-life | 0.58 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.70 | **0.62** | 0.03 | 0.01 | 0.02 |
| unsmoothed (h0) | 0.67 | 0.59 | 0.03 | 0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.02 | 0.15 | 0.19 | -0.11 | -0.05 | 0.08 | 0.03 | 0.27 | -0.03 | -0.15 | -0.24 | -0.17 | -0.35 | 0.14 | 0.26 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | 0.67 | -0.76% | 1.22% | 9.7% |
| 2 | -0.38 | 0.70 | -0.41% | 0.92% | 7.3% |
| 5 | -0.28 | 0.64 | -0.31% | 0.77% | 6.1% |
| 10 | -0.19 | 0.57 | -0.22% | 0.63% | 5.0% |
| 20 | -0.09 | 0.51 | -0.11% | 0.47% | 3.7% |
| 40 | 0.04 | 0.54 | 0.05% | 0.36% | 2.8% |
| 60 | 0.12 | 0.58 | 0.15% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.10 | 0.09 | 0.10 | 0.09 | 0.09 | 0.09 | 0.08 | 0.07 | 0.06 | 0.05 | 0.03 | 0.02 | 0.02 | 0.02 | 0.04 | 0.04 | 0.01 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | -0.26 | -1.48 | -0.37 | -1.93 | -0.47 | -1.01 |
| 2013 | 0.15 | 0.16 | -1.16 | 0.15 | -1.49 | -1.73 | -2.32 |
| 2014 | 0.08 | 0.61 | -0.76 | 0.61 | -1.18 | 0.56 | 0.01 |
| 2015 | 0.18 | 1.35 | 0.09 | 0.99 | -0.64 | 1.10 | 0.55 |
| 2016 | 0.20 | 1.10 | -0.13 | 1.20 | -0.33 | 1.03 | 0.47 |
| 2017 | -0.13 | -0.35 | -1.62 | -0.36 | -2.00 | 0.64 | 0.09 |
| 2018 | 0.22 | 1.89 | 0.67 | 1.58 | 0.01 | 1.97 | 1.46 |
| 2019 | 0.01 | 1.48 | 0.45 | 1.56 | 0.17 | 0.69 | 0.21 |
| 2020 | 0.28 | 1.58 | 0.77 | 1.87 | 0.83 | 1.59 | 1.23 |
| 2021 | 0.02 | -0.51 | -1.32 | -0.63 | -1.69 | -0.13 | -0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.70

- Top 1% of name-days: -114% of the gross P&L (11% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 0.81% against 0.76%).
- Against the market: long side 0.38% a year (Sharpe 0.66), short side 0.37% (Sharpe 0.41; positive = its names lagged the market); long share 51%. Raw: long 8.25%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.31% | 0.45 | 0.35 |
| mid | 35% | 0.26% | 0.34 | 0.33 |
| high | 24% | 0.18% | 0.29 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.051% | -6.8% | 2517 |
| GME@2004-01-02 | GME | -0.038% | -5.0% | 2285 |
| AXK@2004-01-02 | AXDX | 0.033% | 4.4% | 1302 |
| ITCI@2014-01-31 | ITCI | -0.033% | -4.3% | 1595 |
| EXAS@2004-01-02 | EXAS | -0.033% | -4.3% | 2517 |
| PAYC@2014-04-15 | PAYC | -0.031% | -4.1% | 1701 |
| MTDR@2012-02-02 | MTDR | 0.029% | 3.9% | 1992 |
| ICPT@2012-10-11 | ICPT | 0.028% | 3.6% | 2014 |
| VRX@2004-01-02 | BHC | 0.027% | 3.6% | 2517 |
| HQY@2014-07-31 | HQY | -0.026% | -3.5% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00072 | 295.4% | 0.2113% | 2.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00121 | 168.1% | -0.2042% | -2.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00068 | 281.1% | 0.1918% | 2.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00144 | 112.2% | -0.1620% | -2.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00089 | 170.8% | 0.1519% | 2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00064 | 230.9% | 0.1483% | 2.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00116 | 114.4% | -0.1328% | -1.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00118 | 97.6% | -0.1156% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00060 | 193.5% | -0.1152% | -1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00055 | 199.7% | 0.1094% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: -147% of the gross P&L (11% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 0.77% against 0.71%).
- Against the market: long side 0.36% a year (Sharpe 0.61), short side 0.35% (Sharpe 0.39; positive = its names lagged the market); long share 50%. Raw: long 8.22%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.38% | 0.57 | 0.35 |
| mid | 23% | 0.17% | 0.22 | 0.33 |
| high | 23% | 0.16% | 0.27 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.051% | -7.2% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.041% | -5.8% | 1595 |
| AXK@2004-01-02 | AXDX | 0.038% | 5.3% | 1302 |
| GME@2004-01-02 | GME | -0.031% | -4.4% | 2285 |
| PAYC@2014-04-15 | PAYC | -0.030% | -4.3% | 1701 |
| ICPT@2012-10-11 | ICPT | 0.029% | 4.1% | 2014 |
| EXAS@2004-01-02 | EXAS | -0.029% | -4.0% | 2517 |
| DBD@2004-01-02 | DBD | 0.028% | 3.9% | 1932 |
| VRX@2004-01-02 | BHC | 0.027% | 3.8% | 2517 |
| STMP@2004-01-02 |  | -0.027% | -3.7% | 2475 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00117 | 168.1% | -0.1974% | -2.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00066 | 295.4% | 0.1956% | 2.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00065 | 281.1% | 0.1821% | 2.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00088 | 171.6% | -0.1502% | -2.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00132 | 112.2% | -0.1475% | -2.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00086 | 170.8% | 0.1473% | 2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00052 | 230.9% | 0.1203% | 1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00058 | 193.5% | -0.1123% | -1.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00114 | 97.6% | -0.1114% | -1.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00055 | 199.7% | 0.1099% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.08 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **32,748**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
