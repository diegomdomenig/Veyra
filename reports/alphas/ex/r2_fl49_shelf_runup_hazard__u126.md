# r2_fl49_shelf_runup_hazard__u126

FL49 shelf run-up hazard: minus Open x max(U, 0); Open = the firm's latest non-automatic shelf (S-3, F-3, known by 15:30) known in the last 252 sessions with no offering prospectus (424B2/4/5, no note programmes) known since; U = z over the universe of the industry-adjusted log return over the 126 sessions to t-1; others 0, sessions with no live name NaN.

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.39 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.26 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -265% / 45% / -206% |
| rank IC (1 session ahead), mean | -0.0082 |
| IC information ratio, annualised | -1.08 |
| IC t-stat (Newey-West, 10 lags) | -3.54 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0131 / -2.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.82 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 4.3% |
| cost-model cost a year | 2.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.13% / 1.39% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.32 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.27 | 0.28 |
| residual Sharpe after momentum and reversal | 0.39 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.35 |
| rank IC x 100 | -0.82 | -0.21 |
| IC t-stat | -3.54 | -1.39 |
| P&L t-stat, gross, unsmoothed | 0.82 | 0.87 |
| Sharpe, gross, best-net half-life | 0.29 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.17 |
| best-net half-life | 10 | 10 |
| style R² | 0.14 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.29 | **0.39** | -0.31 | 0.06 | 0.10 |
| unsmoothed (h0) | 0.27 | 0.29 | -0.29 | 0.15 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.08 | -0.14 | 0.06 | -0.01 | -0.04 | -0.30 | -0.05 | -0.03 | -0.09 | 0.13 | 0.15 | 0.18 | 0.12 | -0.10 | 0.14 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.27 | -0.83% | 1.85% | 14.7% |
| 2 | -0.00 | 0.25 | -0.00% | 0.90% | 7.2% |
| 5 | 0.09 | 0.29 | 0.39% | 0.66% | 5.2% |
| 10 | 0.11 | 0.29 | 0.48% | 0.54% | 4.3% |
| 20 | 0.08 | 0.25 | 0.32% | 0.46% | 3.7% |
| 40 | 0.04 | 0.21 | 0.16% | 0.42% | 3.3% |
| 60 | 0.02 | 0.19 | 0.06% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.82 | -0.79 | -0.77 | -0.77 | -0.84 | -0.78 | -0.77 | -0.81 | -0.73 | -0.75 | -0.70 | -0.70 | -0.72 | -0.67 | -0.65 | -0.70 | -0.72 | -0.78 | -0.76 | -0.70 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.29 | -1.00 | -1.25 | -0.66 | -1.25 | -1.00 | -1.25 |
| 2013 | -0.67 | -0.82 | -1.06 | -1.13 | -1.67 | -0.82 | -1.06 |
| 2014 | -1.17 | -0.13 | -0.34 | 0.30 | -0.21 | -0.13 | -0.34 |
| 2015 | -0.71 | 0.94 | 0.74 | 1.46 | 0.93 | 0.94 | 0.74 |
| 2016 | -0.10 | 2.99 | 2.77 | 1.66 | 1.17 | 2.99 | 2.77 |
| 2017 | -0.81 | -0.38 | -0.53 | -0.87 | -1.27 | -0.38 | -0.53 |
| 2018 | -0.74 | 0.05 | -0.13 | -0.20 | -0.60 | 0.05 | -0.13 |
| 2019 | -0.92 | 0.71 | 0.56 | -0.32 | -0.72 | 0.71 | 0.56 |
| 2020 | -0.43 | 0.05 | -0.11 | 0.92 | 0.54 | 0.05 | -0.11 |
| 2021 | -1.35 | 0.21 | 0.05 | 0.74 | 0.31 | 0.21 | 0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.29

- Top 1% of name-days: -265% of the gross P&L (45% of the absolute contributions); top 10 names: -206%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 1.08% against 1.28%).
- Against the market: long side -0.13% a year (Sharpe -0.07), short side 1.39% (Sharpe 0.29; positive = its names lagged the market); long share -11%. Raw: long 7.73%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 164% | 2.09% | 0.57 | 0.47 |
| mid | -50% | -0.64% | -0.22 | 0.30 |
| high | -13% | -0.17% | -0.10 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.528% | -41.4% | 481 |
| ENPH@2012-03-30 | ENPH | -0.442% | -34.6% | 905 |
| OMI@2004-01-02 | OMI | -0.322% | -25.3% | 2367 |
| MRVL@2004-01-02 | MRVL | -0.320% | -25.1% | 2517 |
| REGI@2012-01-19 | REGI | -0.290% | -22.7% | 2014 |
| IMMU@2004-01-02 |  | -0.264% | -20.7% | 842 |
| STAA@2004-01-02 | STAA | -0.253% | -19.8% | 777 |
| AFFY@2006-12-15 | AFFY | -0.208% | -16.3% | 290 |
| FOLD@2007-05-31 | FOLD | -0.208% | -16.3% | 1699 |
| TALO@2018-05-10 | TALO | 0.207% | 16.2% | 504 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.02170 | 151.2% | -3.2813% | -25.7% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.02439 | -74.4% | 1.8134% | 14.2% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.02097 | 81.4% | -1.7061% | -13.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.01292 | 95.9% | -1.2394% | -9.7% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.02125 | -54.0% | 1.1474% | 9.0% |  |
| 2015-03-19 | FOLD@2007-05-31 | FOLD | -0.03415 | 33.3% | -1.1359% | -8.9% |  |
| 2019-05-01 | ENPH@2012-03-30 | ENPH | -0.03684 | 29.3% | -1.0788% | -8.5% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.01388 | -73.9% | 1.0259% | 8.0% |  |
| 2019-12-16 | WVE@2015-11-11 | WVE | -0.01807 | -55.3% | 1.0001% | 7.8% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | -0.01377 | -69.3% | 0.9545% | 7.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: -265% of the gross P&L (48% of the absolute contributions); top 10 names: -178%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 1.32% against 1.27%).
- Against the market: long side -0.20% a year (Sharpe -0.10), short side 1.45% (Sharpe 0.28; positive = its names lagged the market); long share -16%. Raw: long 7.66%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 223% | 2.83% | 0.73 | 0.47 |
| mid | -111% | -1.41% | -0.46 | 0.29 |
| high | -12% | -0.15% | -0.08 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.495% | -39.0% | 481 |
| KNDI@2008-03-18 | KNDI | -0.379% | -29.8% | 966 |
| MRVL@2004-01-02 | MRVL | -0.370% | -29.1% | 2517 |
| OMI@2004-01-02 | OMI | -0.346% | -27.3% | 2367 |
| IMMU@2004-01-02 |  | -0.314% | -24.7% | 842 |
| ENPH@2012-03-30 | ENPH | -0.303% | -23.8% | 905 |
| STAA@2004-01-02 | STAA | -0.272% | -21.4% | 777 |
| FOLD@2007-05-31 | FOLD | -0.252% | -19.8% | 1699 |
| YELL@2004-01-02 | YRCW | 0.248% | 19.5% | 1386 |
| GTES@2018-01-25 | GTES | 0.222% | 17.5% | 504 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.01950 | 151.2% | -2.9481% | -23.2% |  |
| 2021-12-21 | CTMX@2015-10-08 | CTMX | -0.04697 | -40.0% | 1.8789% | 14.8% |  |
| 2021-11-04 | NPTN@2011-02-02 | NPTN | -0.04529 | 38.8% | -1.7572% | -13.8% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.02102 | 81.4% | -1.7098% | -13.5% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.02041 | -74.4% | 1.5178% | 12.0% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | -0.02341 | 57.2% | -1.3390% | -10.6% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | -0.02056 | -63.6% | 1.3073% | 10.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.01345 | 95.9% | -1.2901% | -10.2% |  |
| 2019-05-01 | ENPH@2012-03-30 | ENPH | -0.04084 | 29.3% | -1.1958% | -9.4% |  |
| 2015-03-19 | FOLD@2007-05-31 | FOLD | -0.03412 | 33.3% | -1.1348% | -8.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.58 | -0.68 | -0.81 |

## Trials

Trials in this window, every evaluation counted: **49,212**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
