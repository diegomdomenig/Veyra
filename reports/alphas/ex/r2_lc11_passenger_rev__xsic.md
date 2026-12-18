# r2_lc11_passenger_rev__xsic

[D], movers in another SIC2 than the passenger only.

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.02** |
| Sharpe, gross, unsmoothed | -0.23 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.10 / -0.29 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.01 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1303% / 34% / 2555% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.09 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0133 / 0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.69 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | -1.32% |
| daily turnover | 6.7% |
| cost-model cost a year | 2.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.54% / 0.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.02 | 0.01 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.23 | -0.33 |
| residual Sharpe after momentum and reversal | -0.10 | -0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | 0.02 |
| rank IC x 100 | -0.02 | -0.04 |
| IC t-stat | -0.09 | -0.25 |
| P&L t-stat, gross, unsmoothed | -0.69 | -1.02 |
| Sharpe, gross, best-net half-life | -0.08 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.34 |
| best-net half-life | 40 | 40 |
| style R² | 0.06 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.02 | **-0.10** | -0.06 | 0.12 | 0.03 |
| unsmoothed (h0) | -0.23 | -0.29 | 0.06 | 0.13 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.04 | -0.07 | 0.07 | -0.01 | -0.06 | -0.12 | -0.10 | 0.07 | -0.07 | -0.01 | 0.04 | 0.05 | 0.04 | 0.04 | 0.06 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.49 | -0.23 | -20.46% | 18.39% | 146.0% |
| 2 | -1.41 | -0.19 | -7.55% | 6.31% | 50.0% |
| 5 | -0.96 | -0.14 | -4.08% | 3.22% | 25.6% |
| 10 | -0.67 | -0.06 | -2.40% | 1.93% | 15.4% |
| 20 | -0.48 | -0.02 | -1.52% | 1.22% | 9.6% |
| 40 | -0.44 | -0.08 | -1.32% | 0.84% | 6.7% |
| 60 | -0.47 | -0.15 | -1.41% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.12 | -0.26 | -0.15 | 0.02 | -0.06 | -0.07 | -0.05 | 0.42 | 0.18 | -0.12 | 0.09 | -0.06 | 0.46 | -0.03 | 0.34 | 0.60 | 0.04 | 0.27 | -0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.86 | 0.37 | -0.28 | -1.64 | -3.75 | 0.51 | -0.01 |
| 2013 | -0.37 | 0.00 | -0.61 | -1.54 | -4.25 | 0.20 | -0.29 |
| 2014 | -0.88 | 0.78 | -0.06 | 0.61 | -2.38 | 0.84 | 0.17 |
| 2015 | 0.65 | -0.49 | -1.02 | -1.31 | -3.64 | -0.58 | -1.00 |
| 2016 | 0.69 | 0.35 | -0.30 | -0.80 | -3.67 | 0.45 | -0.08 |
| 2017 | 1.47 | 2.23 | 1.61 | 0.64 | -1.75 | 1.57 | 1.07 |
| 2018 | 0.07 | -0.10 | -0.68 | 0.92 | -1.66 | -0.33 | -0.82 |
| 2019 | -1.39 | -0.00 | -0.59 | 0.84 | -1.69 | 0.41 | -0.07 |
| 2020 | -1.62 | 0.25 | -0.11 | 0.46 | -1.05 | 0.30 | -0.02 |
| 2021 | -0.41 | -1.27 | -1.50 | 0.02 | -1.67 | -1.45 | -1.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.02

- Top 1% of name-days: 1303% of the gross P&L (34% of the absolute contributions); top 10 names: 2555%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.02% against -0.05%).
- Against the market: long side -0.56% a year (Sharpe -0.28), short side 0.48% (Sharpe 0.16; positive = its names lagged the market); long share 654%. Raw: long 7.29%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 419% | -0.22% | -0.16 | 0.19 |
| mid | -827% | 0.44% | 0.24 | 0.26 |
| high | 508% | -0.27% | -0.11 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APHA@2018-11-02 |  | -0.658% | 1243.1% | 142 |
| KOSS@2004-01-02 | KOSS | -0.187% | 352.3% | 168 |
| FDX@2004-01-02 | FDX | -0.175% | 330.2% | 2517 |
| CRON@2018-02-27 | CRON | 0.168% | -316.5% | 692 |
| GPRO@2014-06-26 | GPRO | -0.134% | 253.0% | 1241 |
| AMBA@2012-10-10 | AMBA | -0.131% | 246.8% | 2078 |
| AMC@2013-12-18 | AMC | -0.120% | 227.3% | 1491 |
| IPOA@2017-09-29 | SPCE | -0.116% | 219.5% | 545 |
| GME@2004-01-02 | GME | 0.105% | -197.3% | 2284 |
| GOOGL@2014-04-03 | GOOGL | -0.104% | 196.6% | 1534 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.05104 | 68.6% | -3.5019% | 662.0% |  |
| 2021-01-06 | APHA@2018-11-02 | APHA | -0.16377 | 11.9% | -1.9434% | 367.4% |  |
| 2021-01-14 | APHA@2018-11-02 | APHA | -0.07512 | 21.1% | -1.5849% | 299.6% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.03445 | -35.8% | 1.2341% | -233.3% |  |
| 2021-06-03 | KOSS@2004-01-02 | KOSS | -0.04696 | -24.3% | 1.1405% | -215.6% |  |
| 2015-09-02 | SCMP@2007-08-02 | SCMP | 0.14989 | 7.0% | 1.0491% | -198.3% |  |
| 2015-09-03 | SCMP@2007-08-02 | SCMP | 0.09077 | -11.3% | -1.0231% | 193.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.01104 | 83.0% | 0.9160% | -173.1% |  |
| 2021-02-16 | APHA@2018-11-02 | APHA | -0.03116 | 28.3% | -0.8812% | 166.6% |  |
| 2021-02-11 | ACB@2018-10-23 | ACB | -0.03553 | -23.5% | 0.8356% | -158.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.23

- Top 1% of name-days: 113% of the gross P&L (54% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -1.58% against -1.86%).
- Against the market: long side -0.77% a year (Sharpe -0.13), short side -0.98% (Sharpe -0.14; positive = its names lagged the market); long share 44%. Raw: long 4.10%, short -5.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | -1.09% | -0.27 | 0.21 |
| mid | 3% | -0.05% | -0.01 | 0.22 |
| high | 39% | -0.72% | -0.12 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MLNX@2007-02-08 |  | -0.665% | 35.8% | 1767 |
| CRON@2018-02-27 | CRON | 0.563% | -30.3% | 486 |
| CAS@2004-01-02 | CAS | -0.484% | 26.0% | 708 |
| AMC@2013-12-18 | AMC | -0.454% | 24.4% | 1194 |
| AA@2016-11-01 | AA | 0.448% | -24.1% | 738 |
| CGC@2018-05-24 | CGC | 0.428% | -23.0% | 465 |
| APO@2011-03-30 | APO | -0.423% | 22.7% | 407 |
| GPRO@2014-06-26 | GPRO | -0.389% | 20.9% | 1008 |
| FL@2004-01-02 | FL | -0.366% | 19.7% | 2064 |
| ACB@2018-10-23 | ACB | 0.365% | -19.6% | 249 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.11982 | 52.1% | -6.2439% | 33.6% |  |
| 2015-02-27 | CAS@2004-01-02 | CAS | 0.13149 | -36.0% | -4.7317% | 25.5% |  |
| 2020-01-16 | AA@2016-11-01 | AA | -0.34914 | -11.9% | 4.1523% | -22.4% |  |
| 2020-10-19 | CGC@2018-05-24 | CGC | 0.34714 | 11.5% | 4.0069% | -21.6% |  |
| 2020-04-01 | APO@2011-03-30 | APO | 0.35829 | -10.6% | -3.7862% | 20.4% |  |
| 2020-03-16 | C@2004-01-02 | C | 0.16427 | -19.3% | -3.1702% | 17.1% |  |
| 2017-05-09 | QPSA@2011-01-21 | MEET | -0.17683 | -17.9% | 3.1668% | -17.1% |  |
| 2017-11-17 | FL@2004-01-02 | FL | -0.10966 | 28.2% | -3.0885% | 16.6% |  |
| 2021-12-23 | QDEL@2004-01-02 | QDEL | 0.16278 | -17.4% | -2.8249% | 15.2% |  |
| 2021-04-26 | AMC@2013-12-18 | AMC | -0.21356 | 13.2% | -2.8166% | 15.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.03 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **13,960**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
