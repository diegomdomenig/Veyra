# r2_pa1_etf_resid_s__tri_1530

__tri with the window moved to end at 15:30 of t (partial-day residual as the newest day).

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.11** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.82 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.18 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 2.31 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.16 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 1.10% |
| daily turnover | 10.5% |
| cost-model cost a year | 3.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.42% / 1.25% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 0.88 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.80 | 0.66 |
| residual Sharpe after momentum and reversal | 0.82 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 1.18 | 0.95 |
| rank IC x 100 | 0.29 | 0.31 |
| IC t-stat | 2.31 | 2.32 |
| P&L t-stat, gross, unsmoothed | 2.16 | 1.97 |
| Sharpe, gross, best-net half-life | 1.11 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.40 |
| best-net half-life | 5 | 10 |
| style R² | 0.49 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.11 | **0.82** | -0.03 | 0.42 | 0.42 |
| unsmoothed (h0) | 0.80 | 0.31 | 0.03 | 0.57 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.32 | 0.03 | -0.10 | 0.07 | 0.23 | -0.04 | -0.63 | 0.13 | -0.20 | 0.01 | 0.18 | 0.09 | 0.10 | 0.06 | 0.49 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.20 | 0.80 | -3.45% | 5.52% | 43.8% |
| 2 | 0.22 | 1.03 | 0.61% | 1.98% | 15.7% |
| 5 | 0.46 | 1.11 | 1.10% | 1.32% | 10.5% |
| 10 | 0.45 | 1.04 | 1.01% | 1.07% | 8.5% |
| 20 | 0.33 | 0.84 | 0.73% | 0.90% | 7.2% |
| 40 | 0.15 | 0.57 | 0.36% | 0.78% | 6.2% |
| 60 | 0.05 | 0.42 | 0.12% | 0.73% | 5.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.21 | 0.22 | 0.25 | 0.19 | 0.18 | 0.20 | 0.19 | 0.15 | 0.13 | 0.13 | 0.14 | 0.15 | 0.12 | 0.09 | 0.09 | 0.13 | 0.10 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 1.55 | 0.38 | 0.06 | -4.38 | 1.55 | 0.38 |
| 2013 | 0.06 | -0.95 | -2.32 | -0.89 | -6.09 | -0.95 | -2.32 |
| 2014 | 0.55 | -0.21 | -1.13 | 0.26 | -3.03 | -0.21 | -1.13 |
| 2015 | 0.13 | 0.29 | -0.62 | 0.75 | -2.70 | 0.29 | -0.62 |
| 2016 | 0.58 | 1.74 | 0.84 | 1.70 | -1.38 | 1.74 | 0.84 |
| 2017 | 0.34 | 0.89 | -0.27 | 0.79 | -3.64 | 0.89 | -0.27 |
| 2018 | 0.26 | 1.12 | 0.01 | 1.90 | -1.94 | 1.12 | 0.01 |
| 2019 | -0.11 | 1.23 | 0.26 | -0.56 | -3.88 | 1.23 | 0.26 |
| 2020 | 0.72 | 2.12 | 1.81 | 1.77 | 0.87 | 2.12 | 1.81 |
| 2021 | 0.41 | 2.18 | 1.56 | 0.98 | -0.82 | 2.18 | 1.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.11

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 2.76% against 2.67%).
- Against the market: long side 1.42% a year (Sharpe 1.10), short side 1.25% (Sharpe 0.97; positive = its names lagged the market); long share 53%. Raw: long 9.30%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.89% | 0.95 | 0.32 |
| mid | 38% | 1.01% | 0.99 | 0.34 |
| high | 29% | 0.78% | 0.63 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.045% | -1.7% | 2014 |
| PTCT@2013-06-20 | PTCT | 0.041% | 1.5% | 1826 |
| WLL@2004-01-02 | WLL | -0.034% | -1.3% | 2077 |
| MRTX@2013-07-15 | MRTX | -0.031% | -1.2% | 1096 |
| TGI@2004-01-02 | TGI | 0.029% | 1.1% | 2517 |
| PETD@2004-01-02 | PDCE | 0.027% | 1.0% | 2517 |
| INSM@2004-01-02 | INSM | 0.027% | 1.0% | 2055 |
| PBYI@2012-10-19 | PBYI | 0.026% | 1.0% | 1951 |
| ARRY@2004-01-02 | ARRY | -0.026% | -1.0% | 1014 |
| FOSL@2004-01-02 | FOSL | -0.025% | -0.9% | 2053 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00111 | 281.1% | -0.3129% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00107 | 193.5% | -0.2063% | -0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00121 | 170.8% | 0.2059% | 0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00056 | 295.4% | 0.1643% | 0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00079 | 199.7% | -0.1578% | -0.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00139 | 110.5% | 0.1532% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1509% | 0.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00157 | 85.8% | -0.1351% | -0.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00145 | -92.8% | -0.1342% | -0.5% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00100 | 130.4% | 0.1298% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.80

- Top 1% of name-days: 38% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 2.42% against 2.31%).
- Against the market: long side 1.29% a year (Sharpe 0.85), short side 1.02% (Sharpe 0.69; positive = its names lagged the market); long share 56%. Raw: long 9.18%, short -6.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 1.18% | 1.08 | 0.32 |
| mid | 30% | 0.69% | 0.56 | 0.34 |
| high | 19% | 0.44% | 0.36 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.035% | -1.5% | 2008 |
| WLL@2004-01-02 | WLL | -0.030% | -1.3% | 2077 |
| GLNG@2004-01-02 | GLNG | 0.029% | 1.3% | 2517 |
| CWEI@2004-01-02 |  | -0.029% | -1.2% | 1336 |
| GDOT@2010-07-22 | GDOT | 0.028% | 1.2% | 2517 |
| OAS@2010-06-17 | OAS | -0.028% | -1.2% | 1907 |
| TK@2004-01-02 | TK | -0.026% | -1.1% | 1742 |
| TMSTw@2014-06-19 | TMST | 0.026% | 1.1% | 1174 |
| INSM@2004-01-02 | INSM | 0.025% | 1.1% | 2049 |
| KRYS@2017-09-20 | KRYS | 0.024% | 1.1% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00091 | 281.1% | -0.2545% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00102 | 170.8% | 0.1747% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00084 | 193.5% | -0.1630% | -0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00083 | 168.1% | -0.1401% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00046 | 295.4% | 0.1362% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00103 | 130.4% | 0.1340% | 0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00063 | 199.7% | -0.1260% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1242% | 0.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00105 | 110.5% | 0.1155% | 0.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00130 | 85.8% | -0.1117% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.10 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **7,954**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
