# r2_fq86_fscore__cont_xcfo

__cont at equal (CFO + R&D) / A_lag (FQ2's main quantity).

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.62** |
| Sharpe, gross, unsmoothed | -0.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.78 / -0.78 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.55 / -0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 134% / 12% / -5% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.15 |
| IC t-stat (Newey-West, 10 lags) | 3.38 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 3.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.92 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.07 |
| Sharpe, net, traded one session later | -1.09 |
| Sharpe, net of the cost model ($100M) | -1.48 |
| annual return, net of 5 bps | -1.64% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.31% / -0.72% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.62 | -0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.62 | -0.61 |
| residual Sharpe after momentum and reversal | -0.78 | -0.61 |
| Sharpe, gross, returns clipped at ±30% | -0.55 | -0.50 |
| rank IC x 100 | 0.27 | 0.37 |
| IC t-stat | 3.38 | 3.84 |
| P&L t-stat, gross, unsmoothed | -1.92 | -1.80 |
| Sharpe, gross, best-net half-life | -0.66 | -0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.07 | -0.97 |
| best-net half-life | 2 | 0 |
| style R² | 0.27 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.62 | **-0.78** | 0.09 | 0.02 | 0.07 |
| unsmoothed (h0) | -0.62 | -0.78 | 0.09 | 0.02 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.10 | -0.18 | -0.01 | 0.01 | -0.11 | 0.22 | -0.05 | -0.06 | 0.17 | 0.09 | 0.07 | 0.33 | 0.14 | 0.04 | 0.27 | -1.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.07 | -0.62 | -1.66% | 0.45% | 3.6% |
| 2 | -1.07 | -0.66 | -1.64% | 0.37% | 2.9% |
| 5 | -1.10 | -0.71 | -1.67% | 0.34% | 2.7% |
| 10 | -1.14 | -0.76 | -1.73% | 0.33% | 2.6% |
| 20 | -1.17 | -0.80 | -1.76% | 0.31% | 2.4% |
| 40 | -1.13 | -0.78 | -1.71% | 0.29% | 2.3% |
| 60 | -1.12 | -0.77 | -1.70% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.25 | 0.23 | 0.23 | 0.23 | 0.22 | 0.21 | 0.20 | 0.19 | 0.17 | 0.17 | 0.17 | 0.16 | 0.15 | 0.15 | 0.14 | 0.14 | 0.14 | 0.13 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 0.01 | -0.61 | 0.01 | -0.61 | 0.12 | -0.42 |
| 2013 | 0.47 | -0.19 | -0.79 | -0.19 | -0.79 | -0.37 | -0.90 |
| 2014 | 0.67 | 0.90 | 0.34 | 0.90 | 0.34 | 0.88 | 0.39 |
| 2015 | 0.59 | -0.01 | -0.48 | -0.01 | -0.48 | -0.15 | -0.58 |
| 2016 | 0.21 | -1.05 | -1.52 | -1.05 | -1.52 | -1.15 | -1.56 |
| 2017 | 0.62 | 0.28 | -0.18 | 0.28 | -0.18 | 0.09 | -0.31 |
| 2018 | -0.21 | -2.16 | -2.62 | -2.16 | -2.62 | -2.26 | -2.67 |
| 2019 | -0.27 | -1.77 | -2.32 | -1.77 | -2.32 | -1.70 | -2.19 |
| 2020 | -0.43 | -2.36 | -2.71 | -2.36 | -2.71 | -2.37 | -2.69 |
| 2021 | 0.46 | 0.81 | 0.45 | 0.81 | 0.45 | 0.85 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.62

- Top 1% of name-days: 134% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe -0.55 (return a year -0.82% against -0.96%).
- Against the market: long side -0.27% a year (Sharpe -0.21), short side -0.70% (Sharpe -0.50; positive = its names lagged the market); long share 28%. Raw: long 7.61%, short -8.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | -0.49% | -0.57 | 0.32 |
| mid | -5% | 0.05% | 0.06 | 0.33 |
| high | 54% | -0.52% | -0.68 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXAS@2004-01-02 | EXAS | 0.072% | -7.5% | 2412 |
| SPWRA@2008-09-30 | SPWR | 0.058% | -6.0% | 2331 |
| REGN@2004-01-02 | REGN | -0.040% | 4.2% | 2517 |
| PI@2016-07-21 | PI | -0.040% | 4.1% | 1103 |
| NFLX@2004-01-02 | NFLX | -0.036% | 3.7% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.035% | -3.6% | 989 |
| X@2004-01-02 | X | -0.034% | 3.6% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.034% | -3.5% | 2420 |
| GME@2004-01-02 | GME | 0.034% | -3.5% | 2285 |
| ROKU@2017-09-28 | ROKU | -0.033% | 3.5% | 789 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00179 | 168.1% | 0.3002% | -3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00094 | 230.9% | -0.2182% | 2.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00099 | 199.7% | -0.1987% | 2.1% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.00300 | -48.6% | -0.1456% | 1.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00106 | 130.4% | -0.1381% | 1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00076 | 171.6% | -0.1300% | 1.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00113 | 114.4% | -0.1295% | 1.4% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00194 | 66.2% | 0.1283% | -1.3% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00132 | 88.3% | 0.1167% | -1.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00107 | 103.9% | 0.1112% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.49 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **83,897**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
