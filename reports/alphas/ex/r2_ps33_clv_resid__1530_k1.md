# r2_ps33_clv_resid__1530_k1

Minus u of t to 15:30 alone (CLV of the 15:30 price in the 09:30-15:30 range).

Family PS, catalogue idea PS33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.01** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.93 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.98 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 119% / 13% / 13% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.76 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.83 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.26 |
| Sharpe, net, traded one session later | -0.74 |
| Sharpe, net of the cost model ($100M) | -2.55 |
| annual return, net of 5 bps | -1.93% |
| daily turnover | 15.2% |
| cost-model cost a year | 5.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.04% / 0.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.61 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.51 | 0.31 |
| residual Sharpe after momentum and reversal | 0.93 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.55 |
| rank IC x 100 | -0.06 | -0.15 |
| IC t-stat | -0.76 | -1.75 |
| P&L t-stat, gross, unsmoothed | 1.45 | 0.94 |
| Sharpe, gross, best-net half-life | 0.10 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.83 | -0.60 |
| best-net half-life | 60 | 60 |
| style R² | 0.55 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.01 | **0.93** | -0.06 | 0.10 | 0.12 |
| unsmoothed (h0) | 0.51 | 0.49 | -0.02 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.11 | 0.03 | -0.07 | -0.00 | 0.17 | -0.63 | -0.05 | -0.35 | -0.23 | 0.30 | 0.28 | 0.11 | 0.20 | -0.20 | 0.55 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -12.98 | 0.51 | -16.37% | 16.76% | 133.0% |
| 2 | -6.26 | 1.01 | -8.44% | 9.55% | 75.8% |
| 5 | -3.57 | 0.92 | -5.22% | 6.32% | 50.2% |
| 10 | -2.21 | 0.72 | -3.58% | 4.49% | 35.7% |
| 20 | -1.42 | 0.42 | -2.64% | 3.18% | 25.2% |
| 40 | -0.97 | 0.20 | -2.09% | 2.28% | 18.1% |
| 60 | -0.83 | 0.10 | -1.93% | 1.91% | 15.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.11 | -0.08 | -0.10 | -0.18 | -0.20 | -0.10 | -0.01 | -0.13 | -0.17 | -0.12 | -0.01 | -0.12 | -0.14 | -0.07 | -0.00 | -0.04 | -0.02 | -0.15 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 2.75 | -6.05 | 0.42 | -17.88 | 1.63 | 0.58 |
| 2013 | -0.81 | 0.14 | -9.63 | -2.15 | -19.85 | 0.95 | -0.41 |
| 2014 | -0.30 | 0.70 | -8.67 | -0.89 | -16.64 | 0.13 | -1.42 |
| 2015 | 0.43 | 2.13 | -4.93 | 2.91 | -10.26 | -0.81 | -1.65 |
| 2016 | 0.56 | 1.52 | -6.01 | 2.50 | -10.93 | 0.66 | -0.43 |
| 2017 | -0.02 | -0.43 | -9.12 | -0.19 | -17.02 | -0.49 | -1.81 |
| 2018 | -0.49 | -0.98 | -8.92 | -1.89 | -17.54 | -1.23 | -2.26 |
| 2019 | 0.15 | 1.57 | -6.32 | 1.31 | -13.70 | 1.04 | -0.04 |
| 2020 | -0.02 | 1.20 | -3.49 | 1.08 | -7.76 | -0.47 | -1.07 |
| 2021 | 0.08 | 1.22 | -5.15 | 0.48 | -10.70 | 0.35 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.01

- Top 1% of name-days: 119% of the gross P&L (13% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 1.29% against 1.36%).
- Against the market: long side 0.68% a year (Sharpe 0.89), short side 0.67% (Sharpe 0.83; positive = its names lagged the market); long share 50%. Raw: long 8.56%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.61% | 0.74 | 0.33 |
| mid | 16% | 0.21% | 0.26 | 0.34 |
| high | 39% | 0.53% | 0.74 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.073% | 5.3% | 2285 |
| OSTK@2004-01-02 | OSTK | 0.038% | 2.8% | 2181 |
| RETA@2016-05-26 | RETA | 0.037% | 2.7% | 838 |
| ICPT@2012-10-11 | ICPT | 0.035% | 2.6% | 2014 |
| STRP@2013-08-01 |  | -0.034% | -2.5% | 565 |
| AVII@2004-01-02 | SRPT | -0.033% | -2.4% | 2328 |
| INSM@2004-01-02 | INSM | 0.033% | 2.4% | 2055 |
| IGT@2004-01-02 | IGT | 0.031% | 2.3% | 2517 |
| OMI@2004-01-02 | OMI | 0.031% | 2.3% | 2367 |
| DCPH@2017-09-28 | DCPH | -0.029% | -2.1% | 756 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00191 | 151.2% | -0.2885% | -2.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00138 | 170.8% | -0.2352% | -1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00154 | 134.8% | 0.2074% | 1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00100 | 199.7% | -0.2003% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00098 | 171.6% | 0.1686% | 1.2% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.00246 | 57.0% | -0.1400% | -1.0% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00175 | 77.5% | -0.1358% | -1.0% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00201 | -62.8% | 0.1265% | 0.9% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00157 | 80.4% | -0.1263% | -0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00144 | 85.8% | 0.1240% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: 112% of the gross P&L (12% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.56% against 0.64%).
- Against the market: long side 0.27% a year (Sharpe 0.35), short side 0.37% (Sharpe 0.49; positive = its names lagged the market); long share 42%. Raw: long 8.15%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 113% | 0.72% | 0.97 | 0.33 |
| mid | -22% | -0.14% | -0.19 | 0.34 |
| high | 10% | 0.06% | 0.09 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.047% | 7.3% | 1951 |
| GME@2004-01-02 | GME | 0.036% | 5.6% | 2285 |
| MYGN@2004-01-02 | MYGN | -0.032% | -5.0% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.032% | -5.0% | 2517 |
| GPRE@2006-03-15 | GPRE | 0.030% | 4.7% | 1787 |
| RETA@2016-05-26 | RETA | 0.030% | 4.7% | 837 |
| INSM@2004-01-02 | INSM | 0.029% | 4.5% | 2054 |
| MGPI@2004-01-02 | MGPI | -0.028% | -4.4% | 1300 |
| GCO@2004-01-02 | GCO | -0.028% | -4.4% | 2517 |
| KORS@2011-12-15 | CPRI | 0.027% | 4.3% | 2286 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00139 | 170.8% | -0.2379% | -3.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00112 | 171.6% | 0.1915% | 3.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00141 | 134.8% | 0.1908% | 3.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00059 | 295.4% | 0.1751% | 2.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00106 | 151.2% | -0.1596% | -2.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00140 | 85.8% | 0.1203% | 1.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00120 | -92.8% | 0.1111% | 1.7% | yes |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00097 | 108.3% | 0.1045% | 1.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00111 | 92.6% | 0.1029% | 1.6% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00153 | -62.8% | 0.0961% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.21 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **80,026**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
