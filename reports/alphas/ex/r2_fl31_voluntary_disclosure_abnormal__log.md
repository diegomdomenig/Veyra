# r2_fl31_voluntary_disclosure_abnormal__log

FL31 abnormal voluntary disclosure: log((V + 1) / (base + 1)), V the firm's count of voluntary 8-Ks (items within 7.01, 8.01, 9.01; no earnings 2.02 within a session, no M&A event within 5 sessions before) known on rows t-W .. t-1, base its count over the 504 sessions before scaled to W; W = 63.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.25** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.15 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.19 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -172% / 13% / -47% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.15 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 20% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / 0.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.10 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.07 | -0.17 |
| residual Sharpe after momentum and reversal | 0.15 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.01 |
| rank IC x 100 | 0.05 | 0.02 |
| IC t-stat | 1.15 | 0.36 |
| P&L t-stat, gross, unsmoothed | -0.21 | -0.58 |
| Sharpe, gross, best-net half-life | 0.25 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.25 | **0.15** | 0.06 | 0.01 | 0.05 |
| unsmoothed (h0) | -0.07 | -0.11 | 0.03 | -0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.06 | 0.11 | -0.01 | 0.01 | -0.05 | 0.22 | -0.07 | 0.15 | 0.02 | -0.11 | -0.17 | -0.12 | -0.22 | 0.12 | 0.11 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | -0.07 | -1.05% | 0.74% | 5.9% |
| 2 | -0.95 | -0.09 | -0.89% | 0.56% | 4.4% |
| 5 | -0.86 | -0.08 | -0.82% | 0.49% | 3.9% |
| 10 | -0.74 | -0.02 | -0.71% | 0.45% | 3.5% |
| 20 | -0.59 | 0.06 | -0.59% | 0.41% | 3.2% |
| 40 | -0.42 | 0.16 | -0.44% | 0.36% | 2.9% |
| 60 | -0.28 | 0.25 | -0.31% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.04 | 0.03 | 0.04 | 0.03 | 0.03 | 0.04 | 0.04 | 0.03 | 0.02 | 0.03 | 0.04 | 0.05 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 0.66 | 0.06 | 0.46 | -0.70 | 0.66 | 0.06 |
| 2013 | -0.26 | -0.00 | -0.65 | -2.04 | -3.33 | -0.00 | -0.65 |
| 2014 | 0.21 | 0.44 | -0.18 | 0.81 | -0.39 | 0.44 | -0.18 |
| 2015 | 0.03 | -0.19 | -0.83 | -0.84 | -2.01 | -0.19 | -0.83 |
| 2016 | -0.15 | -0.87 | -1.44 | -1.30 | -2.33 | -0.87 | -1.44 |
| 2017 | 0.17 | 0.32 | -0.30 | 0.44 | -0.65 | 0.32 | -0.30 |
| 2018 | 0.14 | 1.05 | 0.50 | 0.53 | -0.54 | 1.05 | 0.50 |
| 2019 | -0.06 | 0.86 | 0.29 | -0.43 | -1.44 | 0.86 | 0.29 |
| 2020 | 0.10 | 0.65 | 0.23 | 1.58 | 0.66 | 0.65 | 0.23 |
| 2021 | 0.01 | -0.39 | -0.84 | -0.47 | -1.35 | -0.39 | -0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.25

- Top 1% of name-days: -172% of the gross P&L (13% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.20% against 0.28%).
- Against the market: long side 0.17% a year (Sharpe 0.26), short side 0.12% (Sharpe 0.16; positive = its names lagged the market); long share 58%. Raw: long 8.02%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 0.22% | 0.31 | 0.33 |
| mid | 19% | 0.05% | 0.07 | 0.33 |
| high | 3% | 0.01% | 0.01 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.090% | -32.2% | 2285 |
| AMC@2013-12-18 | AMC | -0.040% | -14.4% | 1491 |
| BWS@2004-01-02 | CAL | -0.034% | -12.2% | 2517 |
| WTW@2004-01-02 | WW | -0.034% | -12.2% | 2411 |
| FOLD@2007-05-31 | FOLD | 0.033% | 11.8% | 1783 |
| PRTA@2012-12-21 | PRTA | 0.033% | 11.8% | 1911 |
| NVAX@2004-01-02 | NVAX | 0.032% | 11.6% | 985 |
| OSTK@2004-01-02 | OSTK | -0.032% | -11.6% | 2181 |
| NKTR@2004-01-02 | NKTR | 0.031% | 11.2% | 2517 |
| GMCR@2004-01-02 |  | -0.031% | -11.0% | 1068 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00136 | 295.4% | 0.4010% | 14.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00161 | 199.7% | 0.3208% | 11.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00109 | 171.6% | -0.1866% | -6.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00195 | 95.2% | -0.1860% | -6.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00128 | 145.0% | -0.1860% | -6.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00131 | 134.8% | -0.1772% | -6.3% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00193 | 86.9% | 0.1672% | 6.0% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00171 | 92.5% | -0.1586% | -5.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00068 | 230.9% | -0.1571% | -5.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00135 | 103.9% | -0.1401% | -5.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: 284% of the gross P&L (12% of the absolute contributions); top 10 names: -46%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.08% against -0.06%).
- Against the market: long side -0.02% a year (Sharpe -0.04), short side -0.01% (Sharpe -0.02; positive = its names lagged the market); long share 66%. Raw: long 7.82%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | 0.01% | 0.01 | 0.32 |
| mid | 88% | -0.05% | -0.08 | 0.33 |
| high | 24% | -0.01% | -0.02 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.055% | 88.4% | 2285 |
| CRC@2014-12-01 | CRC | -0.033% | 53.9% | 943 |
| VECO@2004-01-02 | VECO | 0.031% | -50.6% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.030% | -49.1% | 1911 |
| OMI@2004-01-02 | OMI | 0.029% | -46.3% | 2367 |
| MNTA@2004-06-22 |  | 0.026% | -42.2% | 2224 |
| YELL@2004-01-02 | YRCW | 0.026% | -41.5% | 1386 |
| RCII@2004-01-02 | RCII | -0.025% | 40.4% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.025% | 40.3% | 1574 |
| ZONA@2004-01-02 | RPRX | 0.024% | -39.1% | 674 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00097 | 199.7% | 0.1940% | -31.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00097 | 193.5% | -0.1876% | 30.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00103 | 172.2% | -0.1777% | 28.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00079 | 171.6% | -0.1348% | 21.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00103 | 124.5% | -0.1279% | 20.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00095 | 130.4% | 0.1235% | -20.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00053 | 230.9% | 0.1217% | -19.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00116 | 95.2% | -0.1106% | 17.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00085 | 130.0% | 0.1100% | -17.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00088 | 121.7% | -0.1068% | 17.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.10 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **31,600**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
