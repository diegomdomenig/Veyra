# r2_pa1_etf_resid_s__exj

PA1 with no position for 5 sessions after a JUMP day ([exJ]).

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.18** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.91 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.24 / 1.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.73 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.46 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 8.8% |
| cost-model cost a year | 2.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / 0.96% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.18 | 0.97 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 1.03 | 0.89 |
| residual Sharpe after momentum and reversal | 0.91 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 1.24 | 1.03 |
| rank IC x 100 | 0.18 | 0.23 |
| IC t-stat | 1.73 | 2.00 |
| P&L t-stat, gross, unsmoothed | 2.46 | 2.34 |
| Sharpe, gross, best-net half-life | 1.11 | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.41 |
| best-net half-life | 10 | 20 |
| style R² | 0.28 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.18 | **0.91** | 0.01 | 0.30 | 0.32 |
| unsmoothed (h0) | 1.03 | 0.67 | 0.04 | 0.49 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.29 | 0.04 | -0.09 | 0.03 | 0.20 | 0.00 | -0.44 | 0.10 | -0.16 | 0.00 | 0.13 | 0.07 | 0.02 | 0.04 | 0.28 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 1.03 | -1.65% | 3.93% | 31.2% |
| 2 | 0.17 | 1.16 | 0.36% | 1.89% | 15.0% |
| 5 | 0.37 | 1.18 | 0.72% | 1.36% | 10.8% |
| 10 | 0.39 | 1.11 | 0.72% | 1.12% | 8.8% |
| 20 | 0.35 | 1.00 | 0.65% | 0.96% | 7.6% |
| 40 | 0.26 | 0.81 | 0.51% | 0.85% | 6.7% |
| 60 | 0.21 | 0.71 | 0.43% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.19 | 0.21 | 0.20 | 0.22 | 0.22 | 0.19 | 0.15 | 0.10 | 0.14 | 0.13 | 0.10 | 0.10 | 0.07 | 0.08 | 0.08 | 0.05 | 0.04 | 0.03 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 2.05 | 0.73 | 1.82 | -1.79 | 2.19 | 1.14 |
| 2013 | 0.05 | -0.86 | -2.45 | 0.12 | -4.00 | -0.75 | -2.08 |
| 2014 | 0.32 | -0.22 | -1.35 | 0.01 | -2.74 | -0.72 | -1.63 |
| 2015 | 0.15 | 0.31 | -0.82 | 1.47 | -1.54 | -0.19 | -1.13 |
| 2016 | 0.30 | 2.08 | 0.99 | 1.37 | -1.33 | 2.11 | 1.17 |
| 2017 | 0.20 | 1.16 | -0.21 | 0.69 | -2.79 | 1.27 | 0.13 |
| 2018 | 0.02 | 1.04 | -0.17 | 1.37 | -1.62 | 0.57 | -0.46 |
| 2019 | -0.24 | 1.41 | 0.33 | -0.39 | -3.17 | 1.63 | 0.72 |
| 2020 | 0.41 | 2.01 | 1.62 | 1.99 | 1.27 | 2.03 | 1.67 |
| 2021 | 0.45 | 2.14 | 1.42 | 1.69 | 0.08 | 2.00 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.18

- Top 1% of name-days: 49% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.24 (return a year 2.39% against 2.33%).
- Against the market: long side 1.24% a year (Sharpe 1.23), short side 1.09% (Sharpe 1.02; positive = its names lagged the market); long share 53%. Raw: long 9.09%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.72% | 0.82 | 0.33 |
| mid | 40% | 0.93% | 1.09 | 0.33 |
| high | 29% | 0.68% | 0.65 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.049% | -2.1% | 2014 |
| PTCT@2013-06-20 | PTCT | 0.030% | 1.3% | 1826 |
| GKOS@2015-06-25 | GKOS | 0.026% | 1.1% | 1342 |
| INSM@2004-01-02 | INSM | 0.025% | 1.1% | 2055 |
| FOSL@2004-01-02 | FOSL | -0.025% | -1.1% | 2053 |
| CLR@2007-05-15 | CLR | -0.024% | -1.0% | 2517 |
| PETD@2004-01-02 | PDCE | 0.024% | 1.0% | 2517 |
| HRTX@2014-01-23 | HRTX | 0.024% | 1.0% | 1616 |
| HP@2004-01-02 | HP | 0.024% | 1.0% | 2517 |
| UCO@2004-01-02 | AROC | 0.023% | 1.0% | 2011 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00122 | 281.1% | -0.3436% | -1.5% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00076 | 229.0% | -0.1746% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00097 | 171.6% | 0.1658% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00116 | 130.4% | 0.1513% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00075 | 193.5% | -0.1451% | -0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00094 | 151.2% | -0.1417% | -0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00119 | 109.7% | 0.1300% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00076 | 170.8% | 0.1290% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00084 | 140.1% | 0.1181% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00103 | 112.2% | -0.1156% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.03

- Top 1% of name-days: 51% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 2.62% against 2.53%).
- Against the market: long side 1.51% a year (Sharpe 1.22), short side 1.02% (Sharpe 0.78; positive = its names lagged the market); long share 60%. Raw: long 9.36%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.74% | 0.74 | 0.33 |
| mid | 40% | 1.00% | 0.98 | 0.33 |
| high | 31% | 0.79% | 0.71 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.041% | -1.6% | 1901 |
| INSM@2004-01-02 | INSM | 0.037% | 1.5% | 1988 |
| CSTM@2013-05-23 | CSTM | 0.029% | 1.1% | 1636 |
| AHC@2004-01-02 | HES | 0.026% | 1.0% | 2486 |
| TK@2004-01-02 | TK | -0.026% | -1.0% | 1689 |
| GBX@2004-01-02 | GBX | 0.026% | 1.0% | 2444 |
| LL@2007-11-09 | LL | 0.025% | 1.0% | 1887 |
| GKOS@2015-06-25 | GKOS | 0.025% | 1.0% | 1262 |
| SPB@2010-03-18 | SPB | 0.024% | 0.9% | 2426 |
| USM@2004-01-02 | USM | 0.024% | 0.9% | 2400 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00105 | 281.1% | -0.2945% | -1.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00077 | 229.0% | -0.1765% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00100 | 170.8% | 0.1705% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00087 | 193.5% | -0.1685% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00097 | 171.6% | 0.1668% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00108 | 130.4% | 0.1408% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00086 | 151.2% | -0.1304% | -0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00112 | 112.2% | -0.1259% | -0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00114 | 108.0% | -0.1232% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00120 | 95.1% | -0.1145% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.09 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **1,038**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
