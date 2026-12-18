# r2_pr37_max_on_vs_id__k1

As the main one with the single largest return of each piece in 21 sessions.

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.02 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.56 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -43% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.05 |
| IC t-stat (Newey-West, 10 lags) | 3.07 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 3.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.50 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -1.50 |
| annual return, net of 5 bps | -0.72% |
| daily turnover | 10.1% |
| cost-model cost a year | 3.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.30% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.32 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.37 | 0.23 |
| residual Sharpe after momentum and reversal | 0.02 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.37 |
| rank IC x 100 | 0.23 | 0.22 |
| IC t-stat | 3.07 | 2.48 |
| P&L t-stat, gross, unsmoothed | 1.01 | 0.70 |
| Sharpe, gross, best-net half-life | 0.47 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 | -0.41 |
| best-net half-life | 5 | 5 |
| style R² | 0.30 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.48 | **0.02** | 0.03 | 0.28 | 0.32 |
| unsmoothed (h0) | 0.37 | -0.20 | 0.04 | 0.33 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.05 | -0.05 | -0.08 | 0.07 | 0.21 | 0.05 | -0.46 | 0.05 | -0.14 | 0.02 | 0.09 | 0.13 | 0.06 | 0.09 | 0.30 | -1.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.96 | 0.37 | -1.85% | 2.32% | 18.4% |
| 2 | -0.50 | 0.48 | -0.91% | 1.54% | 12.2% |
| 5 | -0.42 | 0.47 | -0.72% | 1.27% | 10.1% |
| 10 | -0.42 | 0.37 | -0.70% | 1.07% | 8.5% |
| 20 | -0.49 | 0.19 | -0.83% | 0.89% | 7.1% |
| 40 | -0.62 | -0.05 | -1.07% | 0.73% | 5.8% |
| 60 | -0.69 | -0.17 | -1.21% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.22 | 0.24 | 0.26 | 0.25 | 0.20 | 0.18 | 0.18 | 0.16 | 0.12 | 0.13 | 0.09 | 0.07 | 0.08 | 0.09 | 0.08 | 0.05 | 0.06 | 0.04 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 1.34 | -0.39 | 1.01 | -1.44 | 1.70 | 0.25 |
| 2013 | 0.17 | -0.49 | -2.32 | -0.43 | -3.08 | -0.63 | -2.10 |
| 2014 | 0.32 | 0.41 | -1.26 | 0.27 | -2.00 | 0.02 | -1.46 |
| 2015 | 0.10 | 0.70 | -0.70 | 0.13 | -1.94 | 1.17 | -0.01 |
| 2016 | 0.57 | 1.05 | -0.20 | 1.15 | -0.60 | 0.74 | -0.31 |
| 2017 | 0.42 | -0.81 | -2.46 | -0.61 | -2.98 | -0.69 | -2.11 |
| 2018 | -0.08 | -1.38 | -2.93 | -1.39 | -3.70 | -1.10 | -2.34 |
| 2019 | 0.28 | 1.27 | -0.24 | 0.39 | -1.85 | 1.23 | -0.04 |
| 2020 | 0.03 | 0.88 | 0.44 | 0.94 | 0.36 | 0.79 | 0.38 |
| 2021 | 0.15 | 1.20 | 0.14 | 0.86 | -0.51 | 1.03 | 0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.48

- Top 1% of name-days: -43% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 0.99% against 0.88%).
- Against the market: long side 0.60% a year (Sharpe 0.55), short side 0.31% (Sharpe 0.34; positive = its names lagged the market); long share 66%. Raw: long 8.44%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.52% | 0.60 | 0.34 |
| mid | 32% | 0.28% | 0.32 | 0.34 |
| high | 8% | 0.07% | 0.08 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.045% | -5.2% | 2014 |
| TGI@2004-01-02 | TGI | 0.030% | 3.4% | 2517 |
| BBBY@2004-01-02 | BBBY | -0.028% | -3.2% | 2496 |
| SRNE@2013-10-25 | SRNE | 0.028% | 3.2% | 885 |
| ECPG@2004-01-02 | ECPG | 0.026% | 3.0% | 2517 |
| ABH@2010-12-20 | RFP | 0.025% | 2.9% | 1175 |
| MNTA@2004-06-22 |  | 0.025% | 2.8% | 2219 |
| MWK@2019-06-12 | ATER | -0.024% | -2.8% | 169 |
| MGNX@2013-10-10 | MGNX | -0.024% | -2.7% | 1742 |
| HCM@2004-01-02 | WAC | -0.023% | -2.7% | 1110 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00094 | 281.1% | -0.2635% | -3.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00109 | 230.9% | -0.2508% | -2.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00137 | 146.0% | -0.1994% | -2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00107 | 171.6% | 0.1831% | 2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00080 | 193.5% | -0.1540% | -1.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00106 | 140.1% | -0.1483% | -1.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00078 | 172.2% | -0.1341% | -1.5% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00208 | 60.8% | -0.1268% | -1.4% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00178 | 65.2% | -0.1163% | -1.3% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00113 | -91.8% | -0.1036% | -1.2% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: -64% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.83% against 0.72%).
- Against the market: long side 0.50% a year (Sharpe 0.44), short side 0.24% (Sharpe 0.26; positive = its names lagged the market); long share 67%. Raw: long 8.35%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.37% | 0.42 | 0.34 |
| mid | 46% | 0.33% | 0.35 | 0.34 |
| high | 3% | 0.02% | 0.02 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.046% | -6.4% | 2014 |
| MNTA@2004-06-22 |  | 0.030% | 4.2% | 2215 |
| MGNX@2013-10-10 | MGNX | -0.028% | -3.8% | 1742 |
| BBBY@2004-01-02 | BBBY | -0.027% | -3.7% | 2496 |
| TGI@2004-01-02 | TGI | 0.027% | 3.7% | 2517 |
| SRNE@2013-10-25 | SRNE | 0.026% | 3.6% | 885 |
| TLRY@2018-07-19 | TLRY | -0.025% | -3.5% | 588 |
| MWK@2019-06-12 | ATER | -0.025% | -3.5% | 169 |
| PCR@2004-01-02 | TPC | 0.025% | 3.5% | 2517 |
| ABH@2010-12-20 | RFP | 0.025% | 3.5% | 1175 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00087 | 281.1% | -0.2432% | -3.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 230.9% | -0.2090% | -2.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00097 | 171.6% | 0.1672% | 2.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00081 | 193.5% | -0.1569% | -2.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00098 | 140.1% | -0.1375% | -1.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00097 | 121.7% | 0.1183% | 1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00079 | 146.0% | -0.1147% | -1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00061 | 172.2% | -0.1052% | -1.5% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00121 | -85.4% | 0.1035% | 1.4% | yes |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00103 | -91.8% | -0.0949% | -1.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.25 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **18,384**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
