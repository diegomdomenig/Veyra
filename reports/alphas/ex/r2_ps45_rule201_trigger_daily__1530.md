# r2_ps45_rule201_trigger_daily__1530

15:30 (d = t): +1 if day t's 09:30-15:30 low (tick summary) is 10% or more below the close of t-1 (Rule 201 triggered before 15:30), -1 for near misses (7-10%), 0 for other names, held 1 session: the position earns the restricted day t+1. Catalogue main.

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.10 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.20 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 285% / 25% / 468% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.68 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0156 / -2.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -1.83 |
| annual return, net of 5 bps | -1.69% |
| daily turnover | 9.4% |
| cost-model cost a year | 7.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.38% / 0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | -0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.22 | -0.21 |
| residual Sharpe after momentum and reversal | -0.10 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.18 |
| rank IC x 100 | -0.15 | -0.24 |
| IC t-stat | -0.68 | -1.42 |
| P&L t-stat, gross, unsmoothed | -0.69 | -0.66 |
| Sharpe, gross, best-net half-life | -0.06 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.06 | **-0.10** | 0.01 | 0.06 | 0.00 |
| unsmoothed (h0) | -0.22 | -0.21 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.13 | -0.18 | -0.03 | 0.04 | -0.08 | -0.01 | -0.05 | -0.03 | 0.10 | 0.02 | -0.02 | 0.13 | 0.05 | -0.04 | 0.07 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.40 | -0.22 | -23.27% | 20.94% | 166.2% |
| 2 | -2.49 | -1.05 | -12.57% | 7.01% | 55.6% |
| 5 | -1.71 | -0.76 | -7.08% | 3.70% | 29.4% |
| 10 | -1.09 | -0.42 | -4.27% | 2.36% | 18.7% |
| 20 | -0.66 | -0.18 | -2.61% | 1.63% | 12.9% |
| 40 | -0.44 | -0.08 | -1.85% | 1.28% | 10.2% |
| 60 | -0.39 | -0.06 | -1.69% | 1.18% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | 0.16 | 0.12 | -0.15 | -0.05 | -0.42 | -0.41 | -0.48 | -0.25 | -0.19 | -0.16 | -0.49 | -0.17 | -0.32 | -0.23 | -0.58 | -0.26 | -0.54 | -0.02 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.56 | -1.02 | -1.16 | -0.34 | -2.71 | -1.02 | -1.16 |
| 2013 | 0.60 | -0.42 | -0.82 | -0.41 | -2.62 | -0.42 | -0.82 |
| 2014 | -1.92 | 0.02 | -0.36 | 0.73 | -1.34 | 0.02 | -0.36 |
| 2015 | -0.15 | -0.05 | -0.48 | 0.78 | -1.94 | -0.05 | -0.48 |
| 2016 | 1.41 | 1.27 | 0.79 | 0.20 | -1.32 | 1.27 | 0.79 |
| 2017 | 0.11 | -0.90 | -1.35 | 0.37 | -1.93 | -0.90 | -1.35 |
| 2018 | -0.34 | -0.31 | -0.78 | -0.90 | -3.40 | -0.31 | -0.78 |
| 2019 | 0.29 | 0.42 | -0.09 | -0.50 | -3.05 | 0.42 | -0.09 |
| 2020 | -0.12 | 0.49 | 0.02 | -2.23 | -4.58 | 0.49 | 0.02 |
| 2021 | 0.13 | 0.92 | 0.60 | -0.17 | -2.24 | 0.92 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.06

- Top 1% of name-days: 285% of the gross P&L (25% of the absolute contributions); top 10 names: 468%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.65% against -0.26%).
- Against the market: long side -0.38% a year (Sharpe -0.11), short side 0.14% (Sharpe 0.03; positive = its names lagged the market); long share 156%. Raw: long 7.48%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | 0.00% | 0.00 | 0.36 |
| mid | 160% | -0.41% | -0.12 | 0.36 |
| high | -60% | 0.15% | 0.08 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.734% | 287.4% | 2328 |
| PBYI@2012-10-19 | PBYI | -0.166% | 65.1% | 1951 |
| RIMM@2004-01-02 | BB | 0.159% | -62.2% | 2307 |
| NLNK@2011-11-11 | NLNK | -0.158% | 61.9% | 1049 |
| BVSN@2004-01-02 | BVSN | -0.155% | 60.6% | 231 |
| SPWRA@2008-09-30 | SPWR | -0.148% | 57.9% | 2331 |
| UNXLD@2010-12-10 | UNXL | 0.146% | -57.2% | 423 |
| MARA@2014-07-28 | MARA | 0.145% | -56.9% | 251 |
| NTLA@2016-05-06 | NTLA | -0.144% | 56.3% | 1048 |
| CLN@2004-01-02 | CLSN | -0.140% | 54.9% | 21 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.04061 | 199.7% | -8.1111% | 317.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00559 | 295.4% | -1.6508% | 64.7% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.03858 | 41.2% | -1.5885% | 62.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.01631 | -81.2% | -1.3243% | 51.9% | yes |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.05426 | -21.1% | 1.1424% | -44.8% |  |
| 2012-08-02 | ROSG@2007-02-27 | ROSG | -0.05839 | -19.0% | 1.1088% | -43.5% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.02350 | 47.2% | 1.1080% | -43.4% |  |
| 2021-09-07 | XSPL@2018-05-03 | BBIG | 0.04944 | 21.1% | 1.0408% | -40.8% |  |
| 2018-01-03 | APPY@2007-08-28 | RIOT | -0.08018 | -12.7% | 1.0173% | -39.9% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | 0.02767 | -35.6% | -0.9861% | 38.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: 148% of the gross P&L (63% of the absolute contributions); top 10 names: 91%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.63% against -2.09%).
- Against the market: long side -7.94% a year (Sharpe -1.02), short side 5.87% (Sharpe 0.62; positive = its names lagged the market); long share 382%. Raw: long 0.09%, short -2.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 128% | -2.67% | -0.45 | 0.34 |
| mid | 31% | -0.64% | -0.09 | 0.35 |
| high | -59% | 1.22% | 0.27 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSRO@2012-06-28 |  | -1.229% | 58.9% | 1366 |
| WATT@2014-03-28 | WATT | -0.440% | 21.1% | 663 |
| I@2013-04-18 | I | -0.422% | 20.3% | 416 |
| ITEK@2015-02-18 | RCKT | -0.377% | 18.1% | 466 |
| CCXI@2012-02-08 | CCXI | -0.362% | 17.4% | 478 |
| DPII@2004-01-02 | INFI | 0.335% | -16.1% | 928 |
| MDXG@2013-04-25 | MDXG | -0.332% | 15.9% | 939 |
| DVAX@2004-02-19 | DVAX | 0.317% | -15.2% | 1020 |
| UNXLD@2010-12-10 | UNXL | 0.314% | -15.0% | 380 |
| ARIA@2004-01-02 |  | 0.295% | -14.2% | 1213 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.11684 | 108.0% | -12.6197% | 60.6% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | -0.09966 | 53.7% | -5.3528% | 25.7% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.04743 | 83.4% | -3.9554% | 19.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01969 | 199.7% | -3.9327% | 18.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.03990 | 96.0% | -3.8293% | 18.4% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.04135 | 74.1% | 3.0658% | -14.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.02521 | 109.7% | -2.7650% | 13.3% |  |
| 2016-09-06 | DVAX@2004-02-19 | DVAX | 0.08413 | 28.3% | 2.3829% | -11.4% |  |
| 2018-05-17 | BOLD@2016-07-20 | BOLD | 0.10448 | 21.9% | 2.2895% | -11.0% |  |
| 2013-07-09 | XXIA@2004-01-02 | XXIA | 0.10787 | -19.4% | -2.0917% | 10.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.37 | -0.10 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **45,852**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
