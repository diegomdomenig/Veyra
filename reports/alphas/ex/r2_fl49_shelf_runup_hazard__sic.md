# r2_fl49_shelf_runup_hazard__sic

FL49 shelf run-up hazard: minus Open x max(U, 0); Open = the firm's latest non-automatic shelf (S-3, F-3, known by 15:30) known in the last 252 sessions with no offering prospectus (424B2/4/5, no note programmes) known since; U = z over the universe of the industry-adjusted log return over the 63 sessions to t-1; others 0, sessions with no live name NaN; SIC 28, 36, 38 and 73 only (others neutral).

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.12** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.15 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.18 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -534% / 43% / -522% |
| rank IC (1 session ahead), mean | -0.0035 |
| IC information ratio, annualised | -0.54 |
| IC t-stat (Newey-West, 10 lags) | -1.80 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0480 / -4.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.07 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.00 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 5.8% |
| cost-model cost a year | 5.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.25% / -0.26% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.18 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.02 | 0.08 |
| residual Sharpe after momentum and reversal | 0.15 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.28 |
| rank IC x 100 | -0.35 | 0.20 |
| IC t-stat | -1.80 | 0.94 |
| P&L t-stat, gross, unsmoothed | -0.07 | 0.24 |
| Sharpe, gross, best-net half-life | 0.12 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | 0.08 |
| best-net half-life | 5 | 5 |
| style R² | 0.05 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.12 | **0.15** | -0.28 | 0.10 | 0.03 |
| unsmoothed (h0) | -0.02 | -0.02 | -0.30 | 0.15 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | -0.08 | 0.01 | 0.01 | -0.02 | -0.16 | -0.05 | -0.05 | -0.07 | 0.02 | 0.07 | 0.11 | 0.10 | -0.05 | 0.05 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | -0.02 | -2.66% | 2.23% | 17.7% |
| 2 | -0.08 | 0.08 | -0.61% | 1.03% | 8.2% |
| 5 | -0.00 | 0.12 | -0.02% | 0.73% | 5.8% |
| 10 | -0.02 | 0.10 | -0.15% | 0.60% | 4.7% |
| 20 | -0.06 | 0.05 | -0.39% | 0.51% | 4.1% |
| 40 | -0.11 | 0.00 | -0.69% | 0.46% | 3.6% |
| 60 | -0.08 | 0.03 | -0.50% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.35 | -0.31 | -0.32 | -0.32 | -0.32 | -0.24 | -0.29 | -0.30 | -0.31 | -0.29 | -0.33 | -0.27 | -0.28 | -0.25 | -0.25 | -0.28 | -0.31 | -0.36 | -0.32 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | -1.11 | -1.27 | -0.78 | -1.16 | -1.11 | -1.27 |
| 2013 | -0.21 | 0.09 | -0.05 | -0.17 | -0.47 | 0.09 | -0.05 |
| 2014 | -0.16 | -0.19 | -0.35 | 0.08 | -0.28 | -0.19 | -0.35 |
| 2015 | -0.63 | 0.44 | 0.32 | -0.06 | -0.32 | 0.44 | 0.32 |
| 2016 | -0.52 | 0.00 | -0.13 | -0.88 | -1.20 | 0.00 | -0.13 |
| 2017 | 0.23 | 0.57 | 0.41 | 0.08 | -0.31 | 0.57 | 0.41 |
| 2018 | -0.18 | -0.74 | -0.89 | -0.95 | -1.26 | -0.74 | -0.89 |
| 2019 | -0.25 | 0.07 | -0.01 | -0.37 | -0.54 | 0.07 | -0.01 |
| 2020 | 0.33 | 0.99 | 0.86 | 1.84 | 1.55 | 0.99 | 0.86 |
| 2021 | -1.83 | 0.55 | 0.42 | 0.42 | 0.11 | 0.55 | 0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.12

- Top 1% of name-days: -534% of the gross P&L (43% of the absolute contributions); top 10 names: -522%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 1.29% against 0.96%).
- Against the market: long side 1.25% a year (Sharpe 0.24), short side -0.26% (Sharpe -0.03; positive = its names lagged the market); long share 127%. Raw: long 9.11%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 232% | 2.23% | 0.35 | 0.52 |
| mid | -105% | -1.01% | -0.23 | 0.30 |
| high | -27% | -0.26% | -0.10 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AFFY@2006-12-15 | AFFY | -0.589% | -61.2% | 290 |
| MRVL@2004-01-02 | MRVL | -0.586% | -60.9% | 2517 |
| REGI@2012-01-19 | REGI | -0.585% | -60.7% | 2056 |
| GPRE@2006-03-15 | GPRE | -0.568% | -59.0% | 1827 |
| CLVS@2011-11-16 | CLVS | -0.532% | -55.3% | 1871 |
| IMMU@2004-01-02 |  | -0.463% | -48.1% | 884 |
| SNTS@2004-04-01 |  | -0.432% | -44.8% | 335 |
| ENPH@2012-03-30 | ENPH | -0.429% | -44.5% | 947 |
| SPB@2010-03-18 | SPB | -0.425% | -44.2% | 2517 |
| AERI@2013-10-25 | AERI | -0.422% | -43.8% | 1681 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.02522 | 193.5% | -4.8797% | -50.7% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | -0.05892 | 67.1% | -3.9542% | -41.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.03840 | 92.5% | -3.5516% | -36.9% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.03548 | -74.4% | 2.6384% | 27.4% |  |
| 2021-11-04 | NPTN@2011-02-02 | NPTN | -0.06756 | 38.8% | -2.6215% | -27.3% |  |
| 2021-12-21 | CTMX@2015-10-08 | CTMX | -0.06298 | -40.0% | 2.5191% | 26.2% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.03142 | 79.9% | -2.5123% | -26.1% |  |
| 2018-11-06 | ASTM@2004-01-02 | VCEL | -0.05593 | 44.3% | -2.4768% | -25.8% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | -0.05717 | 42.4% | -2.4265% | -25.2% |  |
| 2019-05-01 | ENPH@2012-03-30 | ENPH | -0.07969 | 29.3% | -2.3335% | -24.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: 3196% of the gross P&L (46% of the absolute contributions); top 10 names: 2431%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.83% against -0.18%).
- Against the market: long side 0.90% a year (Sharpe 0.17), short side -1.08% (Sharpe -0.11; positive = its names lagged the market); long share -496%. Raw: long 8.76%, short -8.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -777% | 1.44% | 0.20 | 0.53 |
| mid | 654% | -1.21% | -0.24 | 0.29 |
| high | 223% | -0.41% | -0.15 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.844% | 456.8% | 1553 |
| GPRE@2006-03-15 | GPRE | -0.638% | 345.4% | 1827 |
| VNDA@2006-04-12 | VNDA | 0.608% | -329.4% | 2098 |
| AFFY@2006-12-15 | AFFY | -0.602% | 325.8% | 290 |
| MRVL@2004-01-02 | MRVL | -0.594% | 321.5% | 2517 |
| CLVS@2011-11-16 | CLVS | -0.540% | 292.3% | 1871 |
| SPB@2010-03-18 | SPB | -0.493% | 266.9% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.478% | 258.9% | 947 |
| SCOR@2007-06-27 | SCOR | -0.458% | 248.2% | 1298 |
| STAA@2004-01-02 | STAA | -0.451% | 244.4% | 819 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.03667 | 193.5% | -7.0943% | 384.5% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.05089 | 79.9% | -4.0683% | 220.5% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | -0.05746 | 67.1% | -3.8560% | 209.0% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | -0.08441 | 42.4% | -3.5828% | 194.2% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.06752 | 46.8% | -3.1620% | 171.4% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.04824 | 64.4% | -3.1051% | 168.3% |  |
| 2018-11-06 | ASTM@2004-01-02 | VCEL | -0.06917 | 44.3% | -3.0629% | 166.0% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.05091 | 59.0% | -3.0012% | 162.7% |  |
| 2021-11-04 | NPTN@2011-02-02 | NPTN | -0.07258 | 38.8% | -2.8162% | 152.6% |  |
| 2015-03-19 | FOLD@2007-05-31 | FOLD | -0.08414 | 33.3% | -2.7985% | 151.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | 0.01 | -0.69 |

## Trials

Trials in this window, every evaluation counted: **50,346**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
