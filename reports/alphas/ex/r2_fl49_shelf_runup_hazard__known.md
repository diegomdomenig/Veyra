# r2_fl49_shelf_runup_hazard__known

FL49 shelf run-up hazard: minus Open x max(U, 0); Open = the firm's latest non-automatic shelf (S-3, F-3, known by 15:30) known in the last 252 sessions with no offering prospectus (424B2/4/5, no note programmes) known since; U = z over the universe of the industry-adjusted log return over the 63 sessions to t-1; others 0, sessions with no live name NaN; x 1.5 for a known issuer (an offering in the last 756 sessions).

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.51 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.54 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -141% / 45% / -107% |
| rank IC (1 session ahead), mean | -0.0075 |
| IC information ratio, annualised | -0.98 |
| IC t-stat (Newey-West, 10 lags) | -3.16 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0165 / -3.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.34 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | 1.08% |
| daily turnover | 5.7% |
| cost-model cost a year | 3.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / 2.02% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.52 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.44 | 0.51 |
| residual Sharpe after momentum and reversal | 0.51 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.66 |
| rank IC x 100 | -0.75 | -0.15 |
| IC t-stat | -3.16 | -0.95 |
| P&L t-stat, gross, unsmoothed | 1.34 | 1.50 |
| Sharpe, gross, best-net half-life | 0.46 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.33 |
| best-net half-life | 5 | 5 |
| style R² | 0.11 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.46 | **0.51** | -0.26 | 0.11 | 0.08 |
| unsmoothed (h0) | 0.44 | 0.44 | -0.25 | 0.18 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.05 | -0.12 | 0.03 | -0.00 | 0.00 | -0.26 | -0.08 | -0.07 | -0.08 | 0.09 | 0.13 | 0.20 | 0.13 | -0.08 | 0.11 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.44 | -0.32% | 2.22% | 17.6% |
| 2 | 0.18 | 0.45 | 0.81% | 1.02% | 8.1% |
| 5 | 0.24 | 0.46 | 1.08% | 0.72% | 5.7% |
| 10 | 0.19 | 0.38 | 0.81% | 0.58% | 4.6% |
| 20 | 0.06 | 0.24 | 0.26% | 0.48% | 3.8% |
| 40 | -0.08 | 0.10 | -0.30% | 0.42% | 3.4% |
| 60 | -0.16 | 0.03 | -0.55% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.75 | -0.74 | -0.68 | -0.67 | -0.69 | -0.65 | -0.68 | -0.66 | -0.68 | -0.64 | -0.70 | -0.66 | -0.68 | -0.63 | -0.58 | -0.61 | -0.59 | -0.71 | -0.71 | -0.68 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.91 | -1.24 | -1.54 | -0.91 | -1.62 | -1.24 | -1.54 |
| 2013 | -0.50 | -0.85 | -1.17 | -0.58 | -1.32 | -0.85 | -1.17 |
| 2014 | -1.23 | 0.80 | 0.53 | 0.80 | 0.15 | 0.80 | 0.53 |
| 2015 | -1.02 | 1.03 | 0.80 | 0.78 | 0.20 | 1.03 | 0.80 |
| 2016 | -0.24 | 0.98 | 0.73 | 0.36 | -0.19 | 0.98 | 0.73 |
| 2017 | -0.29 | 1.53 | 1.27 | 0.49 | -0.17 | 1.53 | 1.27 |
| 2018 | -1.00 | -0.95 | -1.17 | -0.74 | -1.29 | -0.95 | -1.17 |
| 2019 | -0.47 | 0.06 | -0.09 | -0.37 | -0.69 | 0.06 | -0.09 |
| 2020 | 0.09 | 1.38 | 1.18 | 2.19 | 1.76 | 1.38 | 1.18 |
| 2021 | -1.94 | 1.03 | 0.83 | 1.33 | 0.84 | 1.03 | 0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.46

- Top 1% of name-days: -141% of the gross P&L (45% of the absolute contributions); top 10 names: -107%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 2.22% against 2.05%).
- Against the market: long side 0.03% a year (Sharpe 0.01), short side 2.02% (Sharpe 0.41; positive = its names lagged the market); long share 2%. Raw: long 7.89%, short -5.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 1.87% | 0.49 | 0.49 |
| mid | -4% | -0.09% | -0.03 | 0.29 |
| high | 13% | 0.27% | 0.16 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRVL@2004-01-02 | MRVL | -0.286% | -14.0% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.249% | -12.2% | 1553 |
| REGI@2012-01-19 | REGI | -0.231% | -11.3% | 2056 |
| ENPH@2012-03-30 | ENPH | -0.223% | -10.9% | 947 |
| CUBI@2013-05-16 | CUBI | -0.218% | -10.7% | 1429 |
| CLVS@2011-11-16 | CLVS | -0.213% | -10.4% | 1871 |
| STRP@2013-08-01 |  | -0.199% | -9.7% | 523 |
| IMMU@2004-01-02 |  | -0.197% | -9.6% | 884 |
| AFFY@2006-12-15 | AFFY | -0.185% | -9.0% | 290 |
| STAA@2004-01-02 | STAA | -0.185% | -9.0% | 819 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.01446 | 193.5% | -2.7988% | -13.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.02031 | 92.5% | -1.8782% | -9.2% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | -0.02352 | 67.1% | -1.5783% | -7.7% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.01834 | -74.4% | 1.3638% | 6.7% |  |
| 2021-12-21 | CTMX@2015-10-08 | CTMX | -0.03344 | -40.0% | 1.3374% | 6.5% |  |
| 2021-11-04 | NPTN@2011-02-02 | NPTN | -0.03284 | 38.8% | -1.2743% | -6.2% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.01518 | 79.9% | -1.2132% | -5.9% |  |
| 2018-11-06 | ASTM@2004-01-02 | VCEL | -0.02712 | 44.3% | -1.2009% | -5.9% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | -0.02454 | 42.4% | -1.0416% | -5.1% |  |
| 2019-03-01 | NTNX@2016-09-30 | NTNX | -0.02827 | -32.7% | 0.9249% | 4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: -129% of the gross P&L (47% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 2.55% against 2.15%).
- Against the market: long side 0.12% a year (Sharpe 0.05), short side 2.02% (Sharpe 0.39; positive = its names lagged the market); long share 6%. Raw: long 7.99%, short -5.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 1.86% | 0.45 | 0.49 |
| mid | 1% | 0.02% | 0.01 | 0.28 |
| high | 12% | 0.26% | 0.15 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.451% | -21.0% | 1553 |
| MRVL@2004-01-02 | MRVL | -0.290% | -13.5% | 2517 |
| BXC@2004-12-14 | BXC | 0.267% | 12.4% | 272 |
| SRNE@2013-10-25 | SRNE | 0.216% | 10.1% | 843 |
| CUBI@2013-05-16 | CUBI | -0.212% | -9.9% | 1429 |
| STAA@2004-01-02 | STAA | -0.211% | -9.8% | 819 |
| CLVS@2011-11-16 | CLVS | -0.205% | -9.6% | 1871 |
| LJPC@2004-01-02 | LJPC | 0.202% | 9.4% | 610 |
| ENPH@2012-03-30 | ENPH | -0.195% | -9.1% | 947 |
| CODX@2017-07-12 | CODX | 0.194% | 9.0% | 400 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.01969 | 193.5% | -3.8089% | -17.8% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.02154 | 79.9% | -1.7222% | -8.0% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | -0.02480 | 67.1% | -1.6644% | -7.8% |  |
| 2021-12-21 | CTMX@2015-10-08 | CTMX | -0.03477 | -40.0% | 1.3907% | 6.5% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.01719 | -74.4% | 1.2783% | 6.0% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.02165 | 59.0% | -1.2764% | -6.0% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.02722 | 46.8% | -1.2749% | -5.9% |  |
| 2021-11-04 | NPTN@2011-02-02 | NPTN | -0.03215 | 38.8% | -1.2473% | -5.8% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | -0.02902 | 42.4% | -1.2317% | -5.7% |  |
| 2018-11-06 | ASTM@2004-01-02 | VCEL | -0.02667 | 44.3% | -1.1808% | -5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.51 | -0.66 | -0.80 |

## Trials

Trials in this window, every evaluation counted: **49,338**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
