# r2_ps45_rule201_trigger_daily__1530_mb

__1530 with the minute bars' 15:30 snapshot low instead of the tick summary's (source check).

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.23 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.11 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.19 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 260% / 25% / 430% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.75 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0156 / -2.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -1.84 |
| annual return, net of 5 bps | -1.71% |
| daily turnover | 9.4% |
| cost-model cost a year | 7.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.40% / 0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | -0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.23 | -0.22 |
| residual Sharpe after momentum and reversal | -0.11 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.18 |
| rank IC x 100 | -0.16 | -0.24 |
| IC t-stat | -0.75 | -1.43 |
| P&L t-stat, gross, unsmoothed | -0.73 | -0.69 |
| Sharpe, gross, best-net half-life | -0.06 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.06 | **-0.11** | 0.01 | 0.06 | 0.00 |
| unsmoothed (h0) | -0.23 | -0.22 | -0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.13 | -0.18 | -0.03 | 0.04 | -0.08 | -0.01 | -0.05 | -0.04 | 0.10 | 0.02 | -0.01 | 0.13 | 0.05 | -0.04 | 0.07 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.42 | -0.23 | -23.39% | 20.94% | 166.2% |
| 2 | -2.50 | -1.06 | -12.62% | 7.01% | 55.6% |
| 5 | -1.73 | -0.77 | -7.13% | 3.70% | 29.4% |
| 10 | -1.10 | -0.43 | -4.31% | 2.36% | 18.7% |
| 20 | -0.67 | -0.19 | -2.64% | 1.63% | 12.9% |
| 40 | -0.45 | -0.08 | -1.87% | 1.28% | 10.2% |
| 60 | -0.39 | -0.06 | -1.71% | 1.18% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | 0.16 | 0.11 | -0.15 | -0.05 | -0.43 | -0.39 | -0.49 | -0.23 | -0.19 | -0.16 | -0.48 | -0.16 | -0.32 | -0.24 | -0.57 | -0.25 | -0.53 | -0.00 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.68 | -1.02 | -1.16 | -0.41 | -2.81 | -1.02 | -1.16 |
| 2013 | 0.60 | -0.42 | -0.82 | -0.42 | -2.64 | -0.42 | -0.82 |
| 2014 | -1.92 | 0.01 | -0.37 | 0.73 | -1.34 | 0.01 | -0.37 |
| 2015 | -0.16 | -0.08 | -0.50 | 0.77 | -1.96 | -0.08 | -0.50 |
| 2016 | 1.42 | 1.24 | 0.76 | 0.17 | -1.35 | 1.24 | 0.76 |
| 2017 | 0.09 | -0.89 | -1.35 | 0.34 | -1.96 | -0.89 | -1.35 |
| 2018 | -0.35 | -0.32 | -0.78 | -0.91 | -3.42 | -0.32 | -0.78 |
| 2019 | 0.29 | 0.42 | -0.09 | -0.50 | -3.05 | 0.42 | -0.09 |
| 2020 | -0.10 | 0.49 | 0.02 | -2.24 | -4.58 | 0.49 | 0.02 |
| 2021 | 0.13 | 0.91 | 0.59 | -0.11 | -2.24 | 0.91 | 0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.06

- Top 1% of name-days: 260% of the gross P&L (25% of the absolute contributions); top 10 names: 430%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.63% against -0.28%).
- Against the market: long side -0.40% a year (Sharpe -0.12), short side 0.13% (Sharpe 0.03; positive = its names lagged the market); long share 149%. Raw: long 7.47%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | -0.02% | -0.01 | 0.36 |
| mid | 144% | -0.40% | -0.12 | 0.36 |
| high | -53% | 0.15% | 0.08 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.731% | 263.9% | 2328 |
| PBYI@2012-10-19 | PBYI | -0.166% | 60.0% | 1951 |
| RIMM@2004-01-02 | BB | 0.159% | -57.3% | 2307 |
| NLNK@2011-11-11 | NLNK | -0.158% | 57.1% | 1049 |
| BVSN@2004-01-02 | BVSN | -0.155% | 55.9% | 231 |
| SPWRA@2008-09-30 | SPWR | -0.147% | 53.2% | 2331 |
| UNXLD@2010-12-10 | UNXL | 0.146% | -52.7% | 423 |
| MARA@2014-07-28 | MARA | 0.145% | -52.4% | 251 |
| NTLA@2016-05-06 | NTLA | -0.144% | 51.9% | 1048 |
| CLN@2004-01-02 | CLSN | -0.140% | 50.5% | 21 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.04044 | 199.7% | -8.0775% | 292.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00559 | 295.4% | -1.6512% | 59.7% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.03848 | 41.2% | -1.5846% | 57.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.01626 | -81.2% | -1.3197% | 47.7% | yes |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.05423 | -21.1% | 1.1416% | -41.3% |  |
| 2012-08-02 | ROSG@2007-02-27 | ROSG | -0.05838 | -19.0% | 1.1084% | -40.1% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.02351 | 47.2% | 1.1084% | -40.1% |  |
| 2021-09-07 | XSPL@2018-05-03 | BBIG | 0.04944 | 21.1% | 1.0408% | -37.6% |  |
| 2018-01-03 | APPY@2007-08-28 | RIOT | -0.08018 | -12.7% | 1.0174% | -36.8% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | 0.02767 | -35.6% | -0.9861% | 35.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.23

- Top 1% of name-days: 143% of the gross P&L (63% of the absolute contributions); top 10 names: 84%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.78% against -2.20%).
- Against the market: long side -8.01% a year (Sharpe -1.03), short side 5.82% (Sharpe 0.61; positive = its names lagged the market); long share 365%. Raw: long 0.03%, short -2.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 126% | -2.77% | -0.47 | 0.34 |
| mid | 28% | -0.62% | -0.09 | 0.35 |
| high | -54% | 1.19% | 0.27 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSRO@2012-06-28 |  | -1.229% | 55.9% | 1366 |
| WATT@2014-03-28 | WATT | -0.440% | 20.0% | 663 |
| I@2013-04-18 | I | -0.422% | 19.2% | 416 |
| ITEK@2015-02-18 | RCKT | -0.377% | 17.1% | 466 |
| DPII@2004-01-02 | INFI | 0.335% | -15.2% | 928 |
| MDXG@2013-04-25 | MDXG | -0.332% | 15.1% | 939 |
| UNXLD@2010-12-10 | UNXL | 0.314% | -14.3% | 380 |
| DVAX@2004-02-19 | DVAX | 0.313% | -14.2% | 1020 |
| CCXI@2012-02-08 | CCXI | -0.308% | 14.0% | 478 |
| ARIA@2004-01-02 |  | 0.295% | -13.4% | 1213 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.11684 | 108.0% | -12.6197% | 57.5% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | -0.09966 | 53.7% | -5.3528% | 24.4% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.04743 | 83.4% | -3.9554% | 18.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01969 | 199.7% | -3.9327% | 17.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.03430 | 96.0% | -3.2921% | 15.0% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.04135 | 74.1% | 3.0658% | -14.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.02521 | 109.7% | -2.7650% | 12.6% |  |
| 2016-09-06 | DVAX@2004-02-19 | DVAX | 0.08413 | 28.3% | 2.3829% | -10.9% |  |
| 2018-05-17 | BOLD@2016-07-20 | BOLD | 0.10448 | 21.9% | 2.2895% | -10.4% |  |
| 2013-07-09 | XXIA@2004-01-02 | XXIA | 0.10787 | -19.4% | -2.0917% | 9.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.39 | -0.11 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **46,398**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
