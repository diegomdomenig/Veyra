# r2_sh26_svr_deretailed_proxy__noret

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; w = 10, dsv from the regression without the return terms (are they what takes the signal out?).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.31 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.63 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -21% / 14% / -19% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.62 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -1.18 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 6.4% |
| cost-model cost a year | 2.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / -0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.34 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.35 | 0.24 |
| residual Sharpe after momentum and reversal | 0.31 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.48 |
| rank IC x 100 | -0.03 | -0.04 |
| IC t-stat | -0.62 | -0.74 |
| P&L t-stat, gross, unsmoothed | 1.08 | 0.76 |
| Sharpe, gross, best-net half-life | 0.44 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.44 | **0.31** | 0.04 | 0.04 | 0.03 |
| unsmoothed (h0) | 0.35 | 0.23 | 0.01 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.18 | -0.00 | 0.03 | -0.00 | 0.02 | 0.12 | -0.16 | 0.04 | 0.07 | -0.09 | -0.09 | -0.09 | -0.04 | 0.08 | 0.10 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.82 | 0.35 | -2.88% | 2.99% | 23.7% |
| 2 | -1.75 | 0.27 | -1.82% | 1.86% | 14.8% |
| 5 | -1.21 | 0.35 | -1.31% | 1.44% | 11.4% |
| 10 | -0.87 | 0.39 | -0.98% | 1.18% | 9.3% |
| 20 | -0.63 | 0.39 | -0.76% | 0.99% | 7.8% |
| 40 | -0.41 | 0.44 | -0.53% | 0.86% | 6.8% |
| 60 | -0.31 | 0.44 | -0.44% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.04 | -0.05 | -0.03 | -0.01 | 0.01 | 0.03 | 0.04 | 0.04 | 0.04 | 0.04 | 0.03 | 0.04 | 0.04 | 0.04 | 0.06 | 0.07 | 0.07 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.42 | 0.11 | -0.97 | -0.07 | -3.93 | -0.10 | -1.10 |
| 2013 | 0.26 | 1.06 | -0.05 | 1.31 | -3.31 | 0.77 | -0.17 |
| 2014 | 0.55 | 2.47 | 1.47 | 2.93 | -0.64 | 2.34 | 1.47 |
| 2015 | 0.25 | 0.24 | -0.81 | 1.05 | -2.31 | 0.34 | -0.59 |
| 2016 | -0.18 | -0.54 | -1.43 | 0.03 | -3.28 | -0.52 | -1.33 |
| 2017 | 0.15 | 0.16 | -0.91 | 1.27 | -2.52 | 0.26 | -0.69 |
| 2018 | -0.42 | 0.51 | -0.45 | -0.32 | -3.51 | 0.61 | -0.25 |
| 2019 | -0.28 | 0.12 | -0.74 | -2.06 | -5.12 | 0.36 | -0.40 |
| 2020 | 0.01 | 0.94 | 0.42 | 1.00 | -1.13 | 0.91 | 0.45 |
| 2021 | -0.27 | -0.49 | -1.18 | -1.11 | -3.73 | -0.46 | -1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.44

- Top 1% of name-days: -21% of the gross P&L (14% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 0.80% against 0.58%).
- Against the market: long side 0.76% a year (Sharpe 0.94), short side -0.18% (Sharpe -0.21; positive = its names lagged the market); long share 130%. Raw: long 8.61%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -32% | -0.18% | -0.22 | 0.33 |
| mid | 81% | 0.47% | 0.57 | 0.33 |
| high | 51% | 0.29% | 0.39 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.052% | -9.1% | 1535 |
| MRTX@2013-07-15 | MRTX | -0.046% | -8.0% | 1034 |
| CLR@2007-05-15 | CLR | -0.044% | -7.7% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.038% | 6.6% | 868 |
| ACAD@2004-05-27 | ACAD | -0.036% | -6.2% | 2206 |
| NBR@2004-01-02 | NBR | 0.035% | 6.0% | 2039 |
| IRBT@2005-11-09 | IRBT | -0.032% | -5.6% | 2517 |
| HEES@2006-01-31 | HEES | 0.031% | 5.3% | 2373 |
| PBYI@2012-10-19 | PBYI | -0.029% | -5.1% | 1912 |
| CLVS@2011-11-16 | CLVS | 0.029% | 5.1% | 1833 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00098 | 295.4% | -0.2889% | -5.0% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00426 | 64.4% | -0.2740% | -4.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00128 | 193.5% | -0.2470% | -4.3% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | -0.00373 | 50.7% | -0.1889% | -3.3% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00197 | 92.4% | -0.1818% | -3.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00105 | 171.6% | -0.1804% | -3.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00174 | 95.9% | -0.1673% | -2.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00143 | 114.4% | 0.1634% | 2.8% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | -0.00323 | 47.1% | -0.1525% | -2.7% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00171 | 86.9% | -0.1488% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: 10% of the gross P&L (11% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 0.56% against 0.36%).
- Against the market: long side 0.57% a year (Sharpe 0.87), short side -0.22% (Sharpe -0.33; positive = its names lagged the market); long share 163%. Raw: long 8.45%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.03% | -0.05 | 0.33 |
| mid | 55% | 0.20% | 0.29 | 0.33 |
| high | 55% | 0.20% | 0.34 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.046% | -12.8% | 1535 |
| YELL@2004-01-02 | YRCW | -0.037% | -10.3% | 1347 |
| HP@2004-01-02 | HP | 0.035% | 9.9% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.030% | -8.3% | 1703 |
| ICPT@2012-10-11 | ICPT | 0.029% | 8.1% | 1975 |
| HEES@2006-01-31 | HEES | 0.028% | 7.7% | 2373 |
| SNTA@2007-02-06 | MDGL | -0.026% | -7.3% | 1195 |
| IIVI@2004-01-02 | IIVI | 0.026% | 7.2% | 2517 |
| MNTA@2004-06-22 |  | -0.026% | -7.2% | 2206 |
| EXPR@2010-05-13 | EXPR | -0.025% | -7.1% | 1822 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00111 | 230.9% | -0.2574% | -7.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00104 | 193.5% | -0.2010% | -5.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00103 | 146.0% | -0.1498% | -4.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00105 | 119.6% | -0.1260% | -3.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00104 | 112.2% | -0.1162% | -3.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00101 | 114.4% | 0.1161% | 3.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00067 | 171.6% | -0.1148% | -3.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00079 | 130.4% | -0.1036% | -2.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00099 | 101.1% | 0.1004% | 2.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00108 | 92.4% | -0.0996% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | 0.04 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **65,214**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
