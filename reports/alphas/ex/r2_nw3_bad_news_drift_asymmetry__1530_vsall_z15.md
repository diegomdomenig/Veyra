# r2_nw3_bad_news_drift_asymmetry__1530_vsall_z15

[1530] __1530_vsall with |z1530| >= 1.5.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.76 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.71 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -103% / 17% / -1% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.34 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / 0.72% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.77 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.45 | 0.45 |
| residual Sharpe after momentum and reversal | 0.76 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.71 |
| rank IC x 100 | -0.06 | -0.03 |
| IC t-stat | -0.34 | -0.25 |
| P&L t-stat, gross, unsmoothed | 1.49 | 1.46 |
| Sharpe, gross, best-net half-life | 0.71 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.28 |
| best-net half-life | 60 | 40 |
| style R² | 0.16 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.80 | **0.76** | 0.02 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.45 | 0.46 | -0.02 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.15 | 0.07 | 0.12 | -0.20 | -0.11 | 0.13 | 0.00 | 0.03 | -0.10 | -0.04 | 0.01 | 0.04 | -0.02 | -0.02 | 0.16 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.45 | -1.98% | 2.83% | 22.5% |
| 2 | -0.39 | 0.63 | -0.82% | 1.91% | 15.2% |
| 5 | -0.16 | 0.75 | -0.29% | 1.44% | 11.4% |
| 10 | 0.02 | 0.79 | 0.04% | 1.04% | 8.3% |
| 20 | 0.17 | 0.80 | 0.27% | 0.74% | 5.8% |
| 40 | 0.24 | 0.75 | 0.37% | 0.54% | 4.3% |
| 60 | 0.25 | 0.71 | 0.39% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.12 | -0.13 | -0.13 | -0.17 | -0.15 | -0.15 | -0.15 | -0.13 | -0.10 | -0.10 | -0.02 | -0.04 | 0.05 | 0.05 | 0.08 | 0.06 | 0.07 | 0.07 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | 0.65 | -0.03 | 0.14 | -1.17 | 0.16 | -0.33 |
| 2013 | -0.45 | -0.86 | -1.62 | 1.54 | -0.00 | -1.78 | -2.33 |
| 2014 | 0.76 | 0.85 | 0.05 | 1.80 | 0.09 | 0.62 | 0.05 |
| 2015 | 0.46 | 1.03 | 0.34 | 0.90 | -0.46 | 1.28 | 0.76 |
| 2016 | -0.97 | 0.05 | -0.54 | 0.54 | -0.70 | 0.52 | 0.11 |
| 2017 | 0.65 | 2.12 | 1.42 | 1.10 | -0.32 | 2.27 | 1.77 |
| 2018 | 0.38 | 0.30 | -0.37 | 0.56 | -0.80 | 0.82 | 0.33 |
| 2019 | -0.21 | 0.42 | -0.20 | -2.63 | -3.82 | 0.21 | -0.29 |
| 2020 | 0.32 | 2.22 | 1.75 | 1.03 | 0.02 | 1.88 | 1.51 |
| 2021 | -1.27 | 0.65 | 0.12 | 0.34 | -0.62 | 0.47 | 0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.80

- Top 1% of name-days: -103% of the gross P&L (17% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.08% against 1.25%).
- Against the market: long side 0.14% a year (Sharpe 0.13), short side 1.08% (Sharpe 0.69; positive = its names lagged the market); long share 12%. Raw: long 8.02%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.06% | -0.07 | 0.24 |
| mid | 80% | 1.00% | 1.04 | 0.32 |
| high | 25% | 0.31% | 0.31 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARWR@2004-09-03 | ARWR | 0.085% | 6.8% | 1429 |
| TSLA@2010-06-29 | TSLA | -0.075% | -6.0% | 2517 |
| NKTR@2004-01-02 | NKTR | 0.072% | 5.7% | 2517 |
| AAPL@2004-01-02 | AAPL | -0.067% | -5.3% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.065% | -5.2% | 525 |
| CSIQ@2006-11-09 | CSIQ | -0.048% | -3.8% | 2142 |
| OMER@2009-10-08 | OMER | -0.047% | -3.7% | 1742 |
| RIMM@2004-01-02 | BB | 0.045% | 3.6% | 2307 |
| WFR@2004-01-02 | SUNE | 0.044% | 3.5% | 671 |
| ITCI@2014-01-31 | ITCI | 0.043% | 3.5% | 1595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00332 | 77.5% | -0.2572% | -2.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00084 | 281.1% | 0.2370% | 1.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00316 | 74.6% | -0.2360% | -1.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00113 | 199.7% | 0.2249% | 1.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00215 | 103.9% | -0.2237% | -1.8% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00492 | -44.4% | 0.2184% | 1.7% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | -0.00414 | 51.3% | -0.2125% | -1.7% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | -0.00370 | 56.9% | -0.2107% | -1.7% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00454 | -44.4% | 0.2017% | 1.6% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.00915 | -21.1% | 0.1926% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: -320% of the gross P&L (32% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.19% against 1.11%).
- Against the market: long side -0.21% a year (Sharpe -0.15), short side 1.31% (Sharpe 0.46; positive = its names lagged the market); long share -19%. Raw: long 7.70%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.15% | 0.11 | 0.24 |
| mid | 59% | 0.65% | 0.41 | 0.31 |
| high | 28% | 0.31% | 0.20 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.142% | -12.9% | 2505 |
| IMMU@2004-01-02 |  | -0.127% | -11.5% | 914 |
| PTCT@2013-06-20 | PTCT | 0.124% | 11.2% | 1814 |
| RETA@2016-05-26 | RETA | -0.117% | -10.6% | 826 |
| ALNY@2004-05-28 | ALNY | -0.112% | -10.1% | 2505 |
| NKTR@2004-01-02 | NKTR | 0.107% | 9.7% | 2505 |
| OMER@2009-10-08 | OMER | -0.086% | -7.7% | 1730 |
| CSIQ@2006-11-09 | CSIQ | -0.084% | -7.6% | 2130 |
| CYTK@2004-04-29 | CYTK | 0.077% | 7.0% | 1143 |
| HAQ.U@2005-07-29 | ALT | 0.077% | 7.0% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00520 | 134.8% | -0.7010% | -6.3% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.01095 | -62.3% | 0.6824% | 6.2% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00895 | -61.9% | 0.5546% | 5.0% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00634 | 87.0% | -0.5517% | -5.0% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00710 | 77.5% | -0.5502% | -5.0% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00960 | 57.0% | -0.5473% | -5.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00515 | 103.9% | -0.5350% | -4.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00415 | 124.5% | -0.5169% | -4.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00407 | 121.7% | -0.4956% | -4.5% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00677 | 72.0% | -0.4877% | -4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.48 | -0.23 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **34,960**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
