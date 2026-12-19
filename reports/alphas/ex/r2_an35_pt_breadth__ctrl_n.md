# r2_an35_pt_breadth__ctrl_n

Control: the number of live brokers (any direction, latest item in the last 42 sessions) on the main's names, rank transform (attention, not direction).

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.10** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.04 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.08 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 15% / 22% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.18 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.69 |
| Sharpe, net, traded one session later | 0.67 |
| Sharpe, net of the cost model ($100M) | 0.37 |
| annual return, net of 5 bps | 1.10% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 0.68% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.59.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.48 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | 0.96 | 0.40 |
| residual Sharpe after momentum and reversal | 1.04 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 0.52 |
| rank IC x 100 | 0.06 | 0.09 |
| IC t-stat | 1.18 | 1.14 |
| P&L t-stat, gross, unsmoothed | 2.86 | 1.40 |
| Sharpe, gross, best-net half-life | 1.10 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.69 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.10 | **1.04** | 0.08 | -0.00 | 0.06 |
| unsmoothed (h0) | 0.96 | 0.89 | 0.04 | 0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.03 | 0.01 | 0.09 | -0.08 | 0.33 | 0.19 | 0.03 | 0.15 | 0.05 | -0.25 | -0.20 | -0.20 | -0.12 | 0.17 | 0.23 | 0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.96 | -0.63% | 1.74% | 13.8% |
| 2 | -0.04 | 0.97 | -0.06% | 1.18% | 9.3% |
| 5 | 0.18 | 1.00 | 0.25% | 0.93% | 7.4% |
| 10 | 0.34 | 1.04 | 0.49% | 0.74% | 5.9% |
| 20 | 0.48 | 1.05 | 0.70% | 0.58% | 4.6% |
| 40 | 0.61 | 1.07 | 0.93% | 0.45% | 3.6% |
| 60 | 0.69 | 1.10 | 1.10% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.07 | 0.09 | 0.11 | 0.10 | 0.09 | 0.09 | 0.11 | 0.13 | 0.13 | 0.16 | 0.15 | 0.15 | 0.14 | 0.13 | 0.11 | 0.11 | 0.06 | 0.09 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 0.63 | 0.22 | 1.36 | -0.26 | 0.63 | 0.22 |
| 2013 | 0.24 | 1.77 | 1.32 | 1.28 | -0.43 | 1.77 | 1.32 |
| 2014 | -0.02 | -0.22 | -0.67 | -0.37 | -1.93 | -0.22 | -0.67 |
| 2015 | -0.09 | 0.34 | -0.14 | -0.09 | -1.51 | 0.34 | -0.14 |
| 2016 | -0.25 | -0.76 | -1.22 | 0.18 | -1.30 | -0.76 | -1.22 |
| 2017 | -0.03 | 0.76 | 0.29 | 0.03 | -1.47 | 0.76 | 0.29 |
| 2018 | 0.26 | 2.92 | 2.46 | 2.48 | 0.94 | 2.92 | 2.46 |
| 2019 | 0.11 | 1.92 | 1.49 | 0.57 | -0.85 | 1.92 | 1.49 |
| 2020 | 0.08 | 2.04 | 1.75 | 1.31 | 0.31 | 2.04 | 1.75 |
| 2021 | 0.35 | 1.13 | 0.75 | 2.67 | 1.40 | 1.13 | 0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.10

- Top 1% of name-days: 67% of the gross P&L (15% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 1.65% against 1.75%).
- Against the market: long side 1.05% a year (Sharpe 0.71), short side 0.68% (Sharpe 0.69; positive = its names lagged the market); long share 61%. Raw: long 8.92%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.17% | -0.15 | 0.19 |
| mid | 26% | 0.45% | 0.41 | 0.34 |
| high | 84% | 1.47% | 0.77 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.102% | 5.8% | 2328 |
| SQ@2015-11-19 | SQ | 0.069% | 4.0% | 1279 |
| GPRO@2014-06-26 | GPRO | -0.064% | -3.7% | 1244 |
| MU@2004-01-02 | MU | 0.063% | 3.6% | 2517 |
| DPZ@2004-07-13 | DPZ | 0.058% | 3.3% | 2517 |
| KBH@2004-01-02 | KBH | 0.053% | 3.0% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.051% | 2.9% | 2517 |
| ROKU@2017-09-28 | ROKU | 0.051% | 2.9% | 819 |
| NVDA@2004-01-02 | NVDA | 0.051% | 2.9% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.046% | -2.6% | 1951 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00153 | 295.4% | -0.4535% | -2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00119 | 230.9% | 0.2746% | 1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00220 | 112.4% | 0.2471% | 1.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00200 | 120.1% | 0.2402% | 1.4% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00271 | 73.9% | 0.2003% | 1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00108 | 171.6% | 0.1855% | 1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00132 | 140.1% | 0.1843% | 1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00109 | 145.0% | 0.1580% | 0.9% |  |
| 2021-12-08 | VIH@2020-11-19 | BKKT | -0.00524 | 29.8% | -0.1560% | -0.9% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | 0.00228 | 67.1% | 0.1531% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.96

- Top 1% of name-days: 78% of the gross P&L (11% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 1.34% against 1.36%).
- Against the market: long side 1.00% a year (Sharpe 0.73), short side 0.35% (Sharpe 0.32; positive = its names lagged the market); long share 74%. Raw: long 8.88%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.03% | 0.03 | 0.17 |
| mid | 11% | 0.15% | 0.14 | 0.34 |
| high | 87% | 1.19% | 0.80 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.072% | 5.3% | 2202 |
| GPRO@2014-06-26 | GPRO | -0.051% | -3.7% | 966 |
| GDOT@2010-07-22 | GDOT | 0.043% | 3.1% | 1959 |
| PBYI@2012-10-19 | PBYI | -0.042% | -3.1% | 1120 |
| INSM@2004-01-02 | INSM | 0.039% | 2.8% | 1111 |
| RUBI@2014-04-02 | MGNI | 0.037% | 2.7% | 714 |
| SM@2004-01-02 | SM | -0.036% | -2.7% | 1993 |
| FTI@2004-01-02 | FTI | 0.036% | 2.6% | 2165 |
| TSLA@2010-06-29 | TSLA | 0.035% | 2.6% | 2517 |
| LEAP@2005-06-29 | LEAP | 0.035% | 2.6% | 491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00165 | 295.4% | -0.4863% | -3.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00201 | 112.4% | 0.2265% | 1.7% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00236 | 82.0% | 0.1937% | 1.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00160 | 119.6% | 0.1918% | 1.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00099 | 172.2% | -0.1705% | -1.3% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.00280 | 52.5% | 0.1468% | 1.1% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00198 | 73.9% | 0.1463% | 1.1% |  |
| 2017-08-04 | EFII@2004-01-02 | EFII | 0.00301 | -45.3% | -0.1365% | -1.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00140 | 97.6% | 0.1364% | 1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00097 | 140.1% | 0.1353% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.03 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **92,815**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
