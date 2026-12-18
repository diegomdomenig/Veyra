# r2_fl31_voluntary_disclosure_abnormal

FL31 abnormal voluntary disclosure: (V - base) / sqrt(base + 1), V the firm's count of voluntary 8-Ks (items within 7.01, 8.01, 9.01; no earnings 2.02 within a session, no M&A event within 5 sessions before) known on rows t-63 .. t-1, base its count over the 504 sessions before scaled to 63.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.34** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.24 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.29 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -103% / 13% / -17% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.30 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 20% |
| event IC (scored names only), mean / t-stat | 0.0010 / 2.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 0.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.18 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.03 | -0.15 |
| residual Sharpe after momentum and reversal | 0.24 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.10 |
| rank IC x 100 | 0.06 | 0.02 |
| IC t-stat | 1.30 | 0.47 |
| P&L t-stat, gross, unsmoothed | -0.10 | -0.50 |
| Sharpe, gross, best-net half-life | 0.34 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.34 | **0.24** | 0.06 | 0.01 | 0.07 |
| unsmoothed (h0) | -0.03 | -0.07 | 0.03 | -0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.08 | 0.11 | -0.01 | 0.01 | -0.05 | 0.24 | -0.06 | 0.16 | 0.03 | -0.12 | -0.18 | -0.12 | -0.23 | 0.13 | 0.12 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | -0.03 | -1.03% | 0.75% | 6.0% |
| 2 | -0.90 | -0.04 | -0.85% | 0.56% | 4.5% |
| 5 | -0.80 | -0.02 | -0.77% | 0.49% | 3.9% |
| 10 | -0.67 | 0.05 | -0.65% | 0.45% | 3.6% |
| 20 | -0.51 | 0.14 | -0.52% | 0.41% | 3.2% |
| 40 | -0.32 | 0.25 | -0.35% | 0.37% | 2.9% |
| 60 | -0.18 | 0.34 | -0.21% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.05 | 0.05 | 0.04 | 0.05 | 0.04 | 0.04 | 0.05 | 0.05 | 0.05 | 0.03 | 0.04 | 0.05 | 0.06 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.82 | 0.23 | 0.52 | -0.65 | 0.82 | 0.23 |
| 2013 | -0.24 | 0.14 | -0.50 | -1.90 | -3.20 | 0.14 | -0.50 |
| 2014 | 0.23 | 0.52 | -0.09 | 0.92 | -0.31 | 0.52 | -0.09 |
| 2015 | 0.05 | 0.05 | -0.56 | -0.70 | -1.88 | 0.05 | -0.56 |
| 2016 | -0.15 | -0.89 | -1.45 | -1.30 | -2.35 | -0.89 | -1.45 |
| 2017 | 0.17 | 0.35 | -0.26 | 0.47 | -0.64 | 0.35 | -0.26 |
| 2018 | 0.17 | 1.15 | 0.61 | 0.65 | -0.44 | 1.15 | 0.61 |
| 2019 | -0.07 | 0.80 | 0.24 | -0.49 | -1.51 | 0.80 | 0.24 |
| 2020 | 0.10 | 0.81 | 0.40 | 1.52 | 0.60 | 0.81 | 0.40 |
| 2021 | -0.01 | -0.33 | -0.77 | -0.48 | -1.37 | -0.33 | -0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.34

- Top 1% of name-days: -103% of the gross P&L (13% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.30% against 0.39%).
- Against the market: long side 0.14% a year (Sharpe 0.21), short side 0.26% (Sharpe 0.33; positive = its names lagged the market); long share 36%. Raw: long 7.99%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 0.25% | 0.37 | 0.33 |
| mid | 20% | 0.08% | 0.10 | 0.33 |
| high | 14% | 0.06% | 0.07 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.087% | -22.5% | 2285 |
| AMC@2013-12-18 | AMC | -0.039% | -10.1% | 1491 |
| WTW@2004-01-02 | WW | -0.034% | -8.7% | 2411 |
| FOLD@2007-05-31 | FOLD | 0.034% | 8.7% | 1783 |
| NVAX@2004-01-02 | NVAX | 0.033% | 8.7% | 985 |
| BWS@2004-01-02 | CAL | -0.033% | -8.6% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.033% | 8.5% | 1911 |
| OSTK@2004-01-02 | OSTK | -0.032% | -8.4% | 2181 |
| NKTR@2004-01-02 | NKTR | 0.031% | 8.1% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.031% | 7.9% | 695 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00137 | 295.4% | 0.4037% | 10.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00169 | 199.7% | 0.3377% | 8.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00198 | 95.2% | -0.1883% | -4.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00107 | 171.6% | -0.1843% | -4.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00123 | 145.0% | -0.1777% | -4.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00126 | 134.8% | -0.1696% | -4.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00193 | 86.9% | 0.1678% | 4.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00171 | 92.5% | -0.1577% | -4.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00067 | 230.9% | -0.1541% | -4.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00130 | 108.0% | 0.1401% | 3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 567% of the gross P&L (12% of the absolute contributions); top 10 names: -295%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.05% against -0.03%).
- Against the market: long side -0.06% a year (Sharpe -0.09), short side 0.06% (Sharpe 0.09; positive = its names lagged the market); long share -7565%. Raw: long 7.79%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -161% | 0.05% | 0.07 | 0.31 |
| mid | 204% | -0.06% | -0.09 | 0.33 |
| high | 57% | -0.02% | -0.03 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.052% | 185.5% | 2285 |
| CRC@2014-12-01 | CRC | -0.034% | 120.2% | 943 |
| VECO@2004-01-02 | VECO | 0.030% | -106.4% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.030% | -106.4% | 1911 |
| ZONA@2004-01-02 | RPRX | 0.029% | -101.4% | 674 |
| OMI@2004-01-02 | OMI | 0.028% | -100.5% | 2367 |
| AXSM@2015-11-19 | AXSM | 0.027% | -94.2% | 695 |
| YELL@2004-01-02 | YRCW | 0.026% | -90.7% | 1386 |
| MNTA@2004-06-22 |  | 0.026% | -90.6% | 2224 |
| ZGNX@2010-11-23 | ZGNX | -0.025% | 89.1% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00101 | 199.7% | 0.2027% | -72.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00097 | 193.5% | -0.1886% | 67.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00104 | 172.2% | -0.1783% | 63.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00077 | 171.6% | -0.1317% | 46.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00100 | 124.5% | -0.1245% | 44.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 130.4% | 0.1222% | -43.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00052 | 230.9% | 0.1196% | -42.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00116 | 95.2% | -0.1107% | 39.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00085 | 121.7% | -0.1038% | 36.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00079 | 130.0% | 0.1034% | -36.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.11 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **31,068**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
