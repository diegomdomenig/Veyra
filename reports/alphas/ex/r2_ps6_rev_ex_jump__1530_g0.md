# r2_ps6_rev_ex_jump__1530_g0

__1530 with gamma = 0: jump days dropped, not followed.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.00 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 12% / -4% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 1.99 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 1.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.55 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.17 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 18.0% |
| cost-model cost a year | 5.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.65% / 1.33% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.96 | 0.68 |
| residual Sharpe after momentum and reversal | 0.54 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.72 |
| rank IC x 100 | 0.32 | 0.44 |
| IC t-stat | 1.99 | 2.18 |
| P&L t-stat, gross, unsmoothed | 2.55 | 2.04 |
| Sharpe, gross, best-net half-life | 0.77 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.62 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.96 | **0.54** | 0.01 | 0.86 | 0.77 |
| unsmoothed (h0) | 0.96 | 0.54 | 0.01 | 0.86 | 0.77 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.36 | 0.05 | -0.11 | 0.07 | 0.25 | -0.22 | -0.69 | -0.03 | -0.28 | 0.12 | 0.25 | 0.15 | 0.17 | -0.00 | 0.62 | -1.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.17 | 0.96 | -4.30% | 7.57% | 60.1% |
| 2 | -0.28 | 0.90 | -1.06% | 4.20% | 33.4% |
| 5 | -0.02 | 0.83 | -0.08% | 3.01% | 23.9% |
| 10 | 0.12 | 0.77 | 0.45% | 2.27% | 18.0% |
| 20 | 0.09 | 0.57 | 0.34% | 1.69% | 13.4% |
| 40 | -0.05 | 0.31 | -0.21% | 1.27% | 10.1% |
| 60 | -0.14 | 0.17 | -0.61% | 1.09% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | -0.02 | 0.00 | -0.04 | -0.07 | -0.12 | -0.13 | -0.08 | -0.04 | 0.05 | 0.10 | 0.08 | 0.06 | -0.01 | -0.06 | -0.03 | 0.01 | -0.09 | -0.13 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 2.16 | -2.68 | 2.16 | -2.68 | 1.86 | 0.69 |
| 2013 | 0.54 | 2.71 | -2.87 | 2.71 | -2.87 | 0.98 | -0.46 |
| 2014 | 0.19 | 0.17 | -3.25 | 0.17 | -3.25 | -0.55 | -1.39 |
| 2015 | 0.57 | 1.30 | -1.74 | 1.30 | -1.74 | -0.45 | -1.22 |
| 2016 | 0.01 | 0.66 | -2.30 | 0.66 | -2.30 | 1.14 | 0.21 |
| 2017 | 0.66 | 1.22 | -2.77 | 1.22 | -2.77 | 1.58 | 0.44 |
| 2018 | 0.36 | 1.26 | -2.58 | 1.26 | -2.58 | 0.37 | -0.69 |
| 2019 | -0.48 | -0.77 | -4.02 | -0.77 | -4.02 | 1.79 | 0.78 |
| 2020 | 1.18 | 2.13 | 1.21 | 2.13 | 1.21 | 1.22 | 0.93 |
| 2021 | 0.03 | 0.16 | -1.49 | 0.16 | -1.49 | 0.97 | 0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.96

- Top 1% of name-days: 45% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 3.54% against 3.52%).
- Against the market: long side 1.77% a year (Sharpe 0.89), short side 1.75% (Sharpe 0.98; positive = its names lagged the market); long share 50%. Raw: long 9.66%, short -6.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.65% | 1.24 | 0.33 |
| mid | 31% | 1.11% | 0.73 | 0.34 |
| high | 22% | 0.76% | 0.51 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.055% | -1.6% | 2285 |
| GCO@2004-01-02 | GCO | 0.037% | 1.1% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.032% | -0.9% | 545 |
| STRP@2013-08-01 |  | -0.029% | -0.8% | 564 |
| CWEI@2004-01-02 |  | -0.029% | -0.8% | 1336 |
| HOLI@2008-08-01 | HOLI | 0.027% | 0.8% | 2390 |
| X@2004-01-02 | X | -0.026% | -0.7% | 2517 |
| KOP@2006-02-01 | KOP | 0.026% | 0.7% | 2501 |
| ICPT@2012-10-11 | ICPT | -0.025% | -0.7% | 2013 |
| AMC@2013-12-18 | AMC | -0.025% | -0.7% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00081 | 281.1% | -0.2272% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00066 | 295.4% | 0.1953% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00179 | 95.2% | -0.1708% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00111 | 134.8% | -0.1499% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00098 | 145.0% | 0.1419% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00068 | 193.5% | 0.1308% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00057 | 230.9% | -0.1306% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00097 | 130.4% | 0.1267% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00105 | 119.6% | 0.1251% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00094 | 124.5% | 0.1165% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.21 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **8,276**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
