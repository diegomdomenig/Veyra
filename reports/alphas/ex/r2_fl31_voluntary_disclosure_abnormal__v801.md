# r2_fl31_voluntary_disclosure_abnormal__v801

FL31 abnormal voluntary disclosure: (V - base) / sqrt(base + 1), V the firm's count of voluntary 8-Ks (items within 8.01, 9.01: other events only; no earnings 2.02 within a session, no M&A event within 5 sessions before) known on rows t-W .. t-1, base its count over the 504 sessions before scaled to W; W = 63.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.28** |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.17 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.21 / -0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -141% / 13% / -37% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.23 |
| IC t-stat (Newey-West, 10 lags) | 0.75 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 30% |
| event IC (scored names only), mean / t-stat | 0.0005 / 1.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / 0.15% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.22 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.24 | -0.23 |
| residual Sharpe after momentum and reversal | 0.17 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.12 |
| rank IC x 100 | 0.03 | 0.00 |
| IC t-stat | 0.75 | 0.07 |
| P&L t-stat, gross, unsmoothed | -0.82 | -0.80 |
| Sharpe, gross, best-net half-life | 0.28 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.28 | **0.17** | 0.06 | 0.01 | 0.06 |
| unsmoothed (h0) | -0.24 | -0.30 | 0.03 | 0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.06 | 0.06 | 0.02 | 0.01 | -0.07 | 0.22 | -0.06 | 0.15 | 0.02 | -0.12 | -0.15 | -0.07 | -0.18 | 0.09 | 0.09 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | -0.24 | -1.07% | 0.60% | 4.7% |
| 2 | -0.91 | -0.16 | -0.88% | 0.47% | 3.8% |
| 5 | -0.77 | -0.08 | -0.76% | 0.43% | 3.4% |
| 10 | -0.64 | 0.02 | -0.63% | 0.40% | 3.2% |
| 20 | -0.51 | 0.11 | -0.51% | 0.37% | 3.0% |
| 40 | -0.36 | 0.20 | -0.38% | 0.34% | 2.7% |
| 60 | -0.25 | 0.28 | -0.27% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.05 | 0.04 | 0.05 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.05 | 0.05 | 0.06 | 0.07 | 0.07 | 0.05 | 0.07 | 0.08 | 0.08 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | -0.29 | -0.88 | -0.91 | -1.97 | -0.29 | -0.88 |
| 2013 | -0.26 | -0.05 | -0.64 | -2.03 | -3.11 | -0.05 | -0.64 |
| 2014 | 0.11 | 0.59 | 0.04 | 0.28 | -0.80 | 0.59 | 0.04 |
| 2015 | 0.01 | -0.26 | -0.88 | -1.01 | -2.01 | -0.26 | -0.88 |
| 2016 | -0.06 | 0.33 | -0.23 | -0.58 | -1.44 | 0.33 | -0.23 |
| 2017 | 0.16 | 0.36 | -0.22 | -0.18 | -1.11 | 0.36 | -0.22 |
| 2018 | 0.15 | 1.55 | 1.01 | 0.63 | -0.27 | 1.55 | 1.01 |
| 2019 | -0.07 | 0.21 | -0.36 | -0.90 | -1.75 | 0.21 | -0.36 |
| 2020 | 0.14 | 0.67 | 0.22 | 1.58 | 0.85 | 0.67 | 0.22 |
| 2021 | 0.03 | -0.42 | -0.87 | -0.41 | -1.17 | -0.42 | -0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.28

- Top 1% of name-days: -141% of the gross P&L (13% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.21% against 0.30%).
- Against the market: long side 0.17% a year (Sharpe 0.27), short side 0.15% (Sharpe 0.20; positive = its names lagged the market); long share 53%. Raw: long 8.02%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 114% | 0.34% | 0.53 | 0.33 |
| mid | 28% | 0.08% | 0.12 | 0.33 |
| high | -42% | -0.13% | -0.20 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.077% | -25.6% | 2285 |
| SPWRA@2008-09-30 | SPWR | -0.038% | -12.7% | 2331 |
| WTW@2004-01-02 | WW | -0.033% | -10.9% | 2411 |
| FOLD@2007-05-31 | FOLD | 0.032% | 10.7% | 1783 |
| PRTA@2012-12-21 | PRTA | 0.032% | 10.6% | 1911 |
| EDMC@2009-10-02 | EDMC | 0.030% | 10.0% | 147 |
| AMC@2013-12-18 | AMC | -0.030% | -9.9% | 1491 |
| AXSM@2015-11-19 | AXSM | 0.029% | 9.9% | 695 |
| STLD@2004-01-02 | STLD | -0.029% | -9.6% | 2517 |
| MW@2004-01-02 | TLRD | -0.029% | -9.5% | 1948 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00138 | 295.4% | 0.4077% | 13.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00142 | 199.7% | 0.2830% | 9.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00135 | 145.0% | -0.1960% | -6.6% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00183 | 86.9% | 0.1586% | 5.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00054 | 281.1% | 0.1521% | 5.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00112 | 134.8% | -0.1510% | -5.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00160 | 92.5% | -0.1484% | -5.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00060 | 230.9% | -0.1383% | -4.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00144 | 95.2% | -0.1370% | -4.6% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00176 | 76.3% | -0.1343% | -4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.24

- Top 1% of name-days: 82% of the gross P&L (12% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -0.29% against -0.23%).
- Against the market: long side -0.13% a year (Sharpe -0.21), short side -0.07% (Sharpe -0.11; positive = its names lagged the market); long share 64%. Raw: long 7.72%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -52% | 0.12% | 0.18 | 0.31 |
| mid | 93% | -0.21% | -0.31 | 0.33 |
| high | 59% | -0.13% | -0.23 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.038% | 16.9% | 2285 |
| CRC@2014-12-01 | CRC | -0.033% | 14.7% | 943 |
| PRTA@2012-12-21 | PRTA | 0.032% | -14.3% | 1911 |
| AXSM@2015-11-19 | AXSM | 0.030% | -13.3% | 695 |
| ZGNX@2010-11-23 | ZGNX | -0.029% | 12.9% | 1574 |
| ASPS@2009-08-10 | ASPS | -0.029% | 12.7% | 2223 |
| CWEI@2004-01-02 |  | -0.028% | 12.5% | 1340 |
| SEAS@2013-04-19 | SEAS | -0.028% | 12.5% | 1932 |
| STRP@2013-08-01 |  | 0.028% | -12.4% | 565 |
| ONCE@2015-01-30 |  | 0.027% | -12.0% | 987 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00097 | 193.5% | -0.1869% | 8.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00108 | 172.2% | -0.1866% | 8.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00087 | 199.7% | 0.1742% | -7.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00073 | 230.9% | 0.1688% | -7.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00083 | 171.6% | -0.1419% | 6.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00107 | 130.4% | 0.1399% | -6.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00040 | 295.4% | 0.1187% | -5.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00088 | 130.0% | 0.1148% | -5.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00074 | 151.2% | 0.1120% | -5.0% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00112 | 92.6% | 0.1042% | -4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.12 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **31,460**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
