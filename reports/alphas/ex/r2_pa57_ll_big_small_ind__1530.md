# r2_pa57_ll_big_small_ind__1530

PA57 with the leaders' residual from the close of t-1 to 15:30 of t in place of the overnight one.

Family PX-A, catalogue idea PA57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.10 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.30 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -22% / 17% / -37% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.40 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.86 |
| Sharpe, net, traded one session later | -0.97 |
| Sharpe, net of the cost model ($100M) | -3.23 |
| annual return, net of 5 bps | -1.57% |
| daily turnover | 12.6% |
| cost-model cost a year | 5.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / -0.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.13 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.15 | 0.01 |
| residual Sharpe after momentum and reversal | 0.10 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.27 |
| rank IC x 100 | -0.03 | -0.01 |
| IC t-stat | -0.40 | -0.13 |
| P&L t-stat, gross, unsmoothed | -0.47 | 0.04 |
| Sharpe, gross, best-net half-life | 0.15 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 | -0.82 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.15 | **0.10** | 0.06 | -0.01 | 0.02 |
| unsmoothed (h0) | -0.15 | -0.12 | -0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | 0.05 | -0.02 | 0.00 | -0.06 | 0.14 | 0.02 | 0.10 | -0.00 | -0.08 | -0.06 | -0.06 | -0.05 | 0.07 | 0.03 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.58 | -0.15 | -11.50% | 11.03% | 87.5% |
| 2 | -5.01 | -0.22 | -8.06% | 7.46% | 59.2% |
| 5 | -3.44 | -0.11 | -5.58% | 5.14% | 40.8% |
| 10 | -2.48 | -0.07 | -4.08% | 3.72% | 29.5% |
| 20 | -1.73 | -0.01 | -2.93% | 2.65% | 21.1% |
| 40 | -1.08 | 0.14 | -1.90% | 1.90% | 15.1% |
| 60 | -0.86 | 0.15 | -1.57% | 1.59% | 12.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.07 | 0.01 | 0.08 | -0.04 | -0.11 | -0.05 | -0.05 | 0.01 | 0.07 | 0.15 | -0.00 | -0.12 | -0.04 | 0.06 | 0.11 | 0.01 | -0.07 | -0.06 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | 1.03 | -0.08 | -2.00 | -10.84 | 1.03 | -0.08 |
| 2013 | 0.08 | 0.54 | -0.72 | 0.54 | -9.51 | 0.54 | -0.72 |
| 2014 | 0.00 | -0.54 | -1.29 | 0.15 | -8.69 | -0.54 | -1.29 |
| 2015 | -0.03 | -1.48 | -2.67 | 0.30 | -7.77 | -1.48 | -2.67 |
| 2016 | 0.01 | 0.98 | -0.28 | -0.96 | -8.38 | 0.98 | -0.28 |
| 2017 | -0.06 | -0.44 | -1.51 | -1.69 | -9.77 | -0.44 | -1.51 |
| 2018 | -0.13 | -0.22 | -1.18 | -1.08 | -8.59 | -0.22 | -1.18 |
| 2019 | -0.17 | 0.56 | -0.35 | 0.51 | -6.38 | 0.56 | -0.35 |
| 2020 | 0.35 | 1.63 | 0.82 | 0.81 | -4.20 | 1.63 | 0.82 |
| 2021 | -0.05 | -0.79 | -1.89 | 1.16 | -6.32 | -0.79 | -1.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.15

- Top 1% of name-days: -22% of the gross P&L (17% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.49% against 0.27%).
- Against the market: long side 0.60% a year (Sharpe 0.40), short side -0.34% (Sharpe -0.22; positive = its names lagged the market); long share 231%. Raw: long 8.47%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 291% | 0.78% | 0.66 | 0.41 |
| mid | -211% | -0.57% | -0.43 | 0.42 |
| high | 20% | 0.05% | 0.07 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.163% | -60.5% | 1714 |
| ACM@2007-05-10 | ACM | 0.089% | 33.0% | 2027 |
| TLRY@2018-07-19 | TLRY | -0.075% | -27.8% | 139 |
| RRC@2004-01-02 | RRC | -0.071% | -26.5% | 944 |
| IT@2004-01-02 | IT | -0.067% | -25.0% | 1156 |
| AAOI@2013-09-26 | AAOI | 0.066% | 24.5% | 1351 |
| AAVL@2014-07-31 | ADVM | 0.064% | 23.8% | 396 |
| SSTI@2017-06-07 | SSTI | 0.059% | 22.0% | 418 |
| CCw@2015-06-19 | CC | -0.058% | -21.4% | 665 |
| QURE@2014-02-05 | QURE | 0.056% | 20.8% | 734 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00630 | 295.4% | -1.8612% | -69.1% |  |
| 2016-07-08 | JUNO@2014-12-19 | JUNO | -0.01434 | -31.9% | 0.4570% | 17.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00402 | 101.1% | -0.4062% | -15.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00193 | 193.5% | 0.3733% | 13.9% |  |
| 2018-07-17 | APPY@2007-08-28 | RIOT | -0.00979 | 37.6% | -0.3685% | -13.7% |  |
| 2021-01-06 | CHNG@2019-06-27 | CHNG | 0.01181 | 30.0% | 0.3548% | 13.2% |  |
| 2019-02-25 | QURE@2014-02-05 | QURE | 0.01001 | 34.3% | 0.3432% | 12.8% |  |
| 2019-05-10 | SSTI@2017-06-07 | SSTI | -0.01829 | -18.8% | 0.3431% | 12.7% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00491 | 65.4% | -0.3209% | -11.9% |  |
| 2016-04-19 | AAOI@2013-09-26 | AAOI | -0.01177 | -27.3% | 0.3209% | 11.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.15

- Top 1% of name-days: -135% of the gross P&L (13% of the absolute contributions); top 10 names: -151%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.35% against -0.22%).
- Against the market: long side -0.35% a year (Sharpe -0.24), short side 0.13% (Sharpe 0.08; positive = its names lagged the market); long share 156%. Raw: long 7.53%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 159% | -0.35% | -0.32 | 0.48 |
| mid | -74% | 0.16% | 0.15 | 0.44 |
| high | 15% | -0.03% | -0.07 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 | AIMT | 0.083% | -37.1% | 772 |
| ITCI@2014-01-31 | ITCI | 0.071% | -31.7% | 1347 |
| NTGR@2004-01-02 | NTGR | 0.053% | -23.9% | 2517 |
| INGN@2014-02-14 | INGN | 0.051% | -22.7% | 1459 |
| HRTX@2014-01-23 | HRTX | -0.047% | 21.1% | 1489 |
| ACLS@2004-01-02 | ACLS | 0.046% | -20.6% | 986 |
| SPPI@2004-01-02 | SPPI | -0.045% | 20.3% | 1465 |
| STRP@2013-08-01 |  | 0.043% | -19.2% | 438 |
| LTHM@2018-10-11 | LTHM | 0.042% | -19.0% | 317 |
| FOLD@2007-05-31 | FOLD | 0.041% | -18.5% | 1652 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00272 | 171.6% | 0.4673% | -21.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00299 | 151.2% | 0.4523% | -20.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00187 | 193.5% | 0.3618% | -16.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00227 | 130.4% | -0.2963% | 13.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00134 | 170.8% | -0.2283% | 10.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00229 | 96.0% | -0.2196% | 9.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00143 | 146.0% | 0.2084% | -9.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00174 | 114.4% | 0.1992% | -9.0% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | -0.00319 | -62.3% | 0.1986% | -8.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00189 | 91.1% | 0.1726% | -7.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.02 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **85,633**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
