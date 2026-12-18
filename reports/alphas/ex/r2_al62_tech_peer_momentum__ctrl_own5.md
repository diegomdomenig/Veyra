# r2_al62_tech_peer_momentum__ctrl_own5

AL62 control: the company's own industry-adjusted return summed over rows t-5 .. t-1 (negative = 1-week reversal), on AL62's E.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.02** |
| Sharpe, gross, unsmoothed | -0.82 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.08 / -0.26 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.12 / -0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2852% / 17% / -1284% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.43 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -1.52% |
| daily turnover | 9.4% |
| cost-model cost a year | 4.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.77% / -2.86% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.02 | -0.10 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.82 | -0.62 |
| residual Sharpe after momentum and reversal | -0.08 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | -0.12 | -0.18 |
| rank IC x 100 | -0.07 | -0.14 |
| IC t-stat | -0.43 | -0.65 |
| P&L t-stat, gross, unsmoothed | -2.12 | -1.72 |
| Sharpe, gross, best-net half-life | -0.02 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.48 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.02 | **-0.08** | 0.81 | -0.40 | 0.49 |
| unsmoothed (h0) | -0.82 | -0.26 | -0.01 | -0.95 | 0.78 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.21 | 0.06 | 0.08 | -0.06 | -0.14 | 0.59 | 0.19 | 0.22 | 0.29 | -0.24 | -0.28 | -0.22 | -0.20 | 0.17 | 0.48 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.74 | -0.82 | -10.94% | 7.41% | 58.8% |
| 2 | -1.95 | -0.86 | -7.99% | 4.20% | 33.3% |
| 5 | -1.60 | -0.82 | -6.72% | 3.04% | 24.1% |
| 10 | -1.31 | -0.73 | -5.78% | 2.31% | 18.3% |
| 20 | -0.86 | -0.44 | -4.11% | 1.74% | 13.8% |
| 40 | -0.46 | -0.16 | -2.43% | 1.34% | 10.7% |
| 60 | -0.27 | -0.02 | -1.52% | 1.18% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.14 | -0.10 | -0.10 | -0.01 | 0.01 | -0.08 | -0.07 | -0.13 | -0.12 | -0.10 | 0.00 | 0.08 | 0.09 | 0.01 | -0.10 | -0.03 | -0.02 | -0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | -0.81 | -1.01 | -1.64 | -4.53 | -0.81 | -1.01 |
| 2013 | -0.49 | 0.87 | 0.42 | -0.93 | -4.72 | 0.87 | 0.42 |
| 2014 | 0.31 | 0.81 | 0.58 | 0.08 | -2.57 | 0.81 | 0.58 |
| 2015 | 0.42 | 0.87 | 0.60 | -0.24 | -2.67 | 0.87 | 0.60 |
| 2016 | 0.48 | -1.36 | -1.74 | 0.30 | -2.25 | -1.36 | -1.74 |
| 2017 | -0.43 | 0.27 | -0.06 | -0.97 | -3.81 | 0.27 | -0.06 |
| 2018 | -0.16 | 1.04 | 0.74 | -1.37 | -4.07 | 1.04 | 0.74 |
| 2019 | 0.62 | -1.12 | -1.44 | 0.53 | -1.92 | -1.12 | -1.44 |
| 2020 | -0.90 | -0.21 | -0.37 | -2.11 | -3.06 | -0.21 | -0.37 |
| 2021 | -0.32 | -0.06 | -0.30 | -0.87 | -2.39 | -0.06 | -0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.02

- Top 1% of name-days: 2852% of the gross P&L (17% of the absolute contributions); top 10 names: -1284%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.62% against -0.09%).
- Against the market: long side 2.77% a year (Sharpe 0.55), short side -2.86% (Sharpe -0.84; positive = its names lagged the market); long share -3081%. Raw: long 10.62%, short -10.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1208% | -1.11% | -0.60 | 0.27 |
| mid | -1090% | 1.01% | 0.30 | 0.32 |
| high | -18% | 0.02% | 0.01 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.563% | -610.1% | 2014 |
| AVII@2004-01-02 | SRPT | 0.433% | -468.7% | 2328 |
| INHX@2004-06-04 |  | -0.282% | 305.4% | 40 |
| ENPH@2012-03-30 | ENPH | 0.151% | -163.7% | 989 |
| TNDM@2013-11-14 | TNDM | 0.150% | -162.6% | 903 |
| AXSM@2015-11-19 | AXSM | 0.145% | -157.0% | 695 |
| TSLA@2010-06-29 | TSLA | 0.130% | -141.1% | 2517 |
| TDSC@2004-01-02 | DDD | 0.119% | -129.0% | 2434 |
| MGNX@2013-10-10 | MGNX | -0.115% | 124.1% | 1742 |
| IDIX@2004-07-22 |  | -0.110% | 119.0% | 229 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.01764 | 281.1% | 4.9576% | -537.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.02453 | 199.7% | 4.8993% | -531.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.01892 | 140.1% | -2.6506% | 287.4% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.01749 | 61.6% | 1.0774% | -116.8% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.01247 | 76.3% | -0.9520% | 103.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00434 | 171.6% | -0.7446% | 80.7% |  |
| 2012-01-09 | IDIX@2004-07-22 | IDIX | -0.01891 | 37.0% | -0.7002% | 75.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00535 | 130.0% | -0.6961% | 75.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00320 | 193.5% | 0.6191% | -67.1% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | 0.00965 | -63.6% | -0.6140% | 66.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.82

- Top 1% of name-days: 70% of the gross P&L (13% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe -0.84 (return a year -3.25% against -3.27%).
- Against the market: long side 0.28% a year (Sharpe 0.08), short side -3.56% (Sharpe -1.06; positive = its names lagged the market); long share -9%. Raw: long 8.16%, short -11.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | -0.81% | -0.50 | 0.27 |
| mid | 33% | -1.09% | -0.59 | 0.31 |
| high | 42% | -1.37% | -0.67 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.155% | -4.7% | 2328 |
| ICPT@2012-10-11 | ICPT | 0.121% | -3.7% | 2014 |
| MXWL@2004-01-02 | MXWL | 0.118% | -3.6% | 901 |
| CHRS@2014-11-06 | CHRS | -0.095% | 2.9% | 1365 |
| INHX@2004-06-04 |  | -0.088% | 2.7% | 33 |
| ITMN@2004-01-02 |  | -0.088% | 2.7% | 691 |
| VECO@2004-01-02 | VECO | -0.086% | 2.6% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.082% | -2.5% | 2517 |
| GTHX@2017-05-17 | GTHX | 0.079% | -2.4% | 861 |
| SPPI@2004-01-02 | SPPI | -0.074% | 2.3% | 1592 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00307 | 281.1% | 0.8617% | -2.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00612 | 140.1% | -0.8574% | 2.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00406 | 199.7% | 0.8119% | -2.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00370 | 170.8% | -0.6315% | 1.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00165 | 295.4% | -0.4886% | 1.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00543 | 88.3% | -0.4793% | 1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00320 | 145.0% | -0.4633% | 1.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00376 | 119.6% | -0.4492% | 1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00242 | 171.6% | -0.4159% | 1.3% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00515 | 78.6% | 0.4051% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.06 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **54,224**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
