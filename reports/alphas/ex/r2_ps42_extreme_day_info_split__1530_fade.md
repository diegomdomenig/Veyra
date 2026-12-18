# r2_ps42_extreme_day_info_split__1530_fade

__1530, low-info events only (info < 0.5: fade).

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.43** |
| Sharpe, gross, unsmoothed | -0.46 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.01 / -0.84 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.47 / -0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 21% / 34% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.03 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0033 / -1.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.31 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | 0.05% |
| daily turnover | 7.2% |
| cost-model cost a year | 2.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.66% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.40 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | -0.46 | -0.76 |
| residual Sharpe after momentum and reversal | 0.01 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.38 |
| rank IC x 100 | 0.00 | -0.00 |
| IC t-stat | 0.03 | -0.00 |
| P&L t-stat, gross, unsmoothed | -1.31 | -2.30 |
| Sharpe, gross, best-net half-life | 0.43 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.23 |
| best-net half-life | 20 | 60 |
| style R² | 0.38 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.43 | **0.01** | -0.02 | 0.41 | 0.30 |
| unsmoothed (h0) | -0.46 | -0.84 | 0.07 | 0.70 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.23 | 0.05 | -0.12 | 0.05 | 0.24 | -0.03 | -0.54 | 0.06 | -0.09 | 0.02 | 0.15 | 0.14 | 0.13 | 0.07 | 0.38 | -1.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.92 | -0.46 | -13.12% | 9.80% | 77.8% |
| 2 | -1.27 | -0.33 | -6.40% | 4.51% | 35.8% |
| 5 | -0.69 | 0.00 | -2.66% | 2.43% | 19.3% |
| 10 | -0.32 | 0.21 | -1.04% | 1.49% | 11.9% |
| 20 | 0.02 | 0.43 | 0.05% | 0.90% | 7.2% |
| 40 | -0.13 | 0.21 | -0.32% | 0.57% | 4.6% |
| 60 | -0.07 | 0.24 | -0.16% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.01 | 0.03 | -0.01 | 0.01 | 0.07 | -0.03 | 0.03 | 0.04 | -0.00 | 0.02 | 0.07 | 0.03 | 0.02 | 0.02 | -0.05 | 0.03 | 0.00 | 0.05 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | 0.10 | -0.64 | -0.55 | -2.41 | 0.10 | -0.64 |
| 2013 | 0.05 | -1.52 | -2.42 | -0.32 | -2.66 | -1.52 | -2.42 |
| 2014 | -0.03 | -1.35 | -1.89 | -0.60 | -2.37 | -1.35 | -1.89 |
| 2015 | 0.07 | 0.26 | -0.39 | -0.87 | -2.48 | 0.26 | -0.39 |
| 2016 | -0.16 | -0.17 | -0.70 | -0.52 | -1.78 | -0.17 | -0.70 |
| 2017 | -0.10 | -0.65 | -1.32 | -0.91 | -2.91 | -0.65 | -1.32 |
| 2018 | 0.22 | 0.20 | -0.65 | 1.18 | -0.60 | 0.20 | -0.65 |
| 2019 | -0.30 | 0.10 | -0.47 | -2.62 | -4.13 | 0.10 | -0.47 |
| 2020 | 0.28 | 1.98 | 1.77 | 0.51 | -0.20 | 1.98 | 1.77 |
| 2021 | 0.19 | 1.43 | 0.94 | -0.37 | -1.53 | 1.43 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.43

- Top 1% of name-days: 73% of the gross P&L (21% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.27% against 1.20%).
- Against the market: long side 0.54% a year (Sharpe 0.27), short side 0.66% (Sharpe 0.41; positive = its names lagged the market); long share 45%. Raw: long 8.09%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.36% | 0.26 | 0.35 |
| mid | 35% | 0.42% | 0.30 | 0.33 |
| high | 35% | 0.42% | 0.37 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FTCH@2018-09-21 | FTCH | 0.136% | 11.4% | 370 |
| SWAV@2019-03-07 | SWAV | 0.119% | 10.0% | 370 |
| KLIC@2004-01-02 | KLIC | 0.090% | 7.5% | 2495 |
| INTU@2004-01-02 | INTU | 0.083% | 6.9% | 2495 |
| UNT@2004-01-02 | UNT | -0.080% | -6.7% | 1929 |
| STCK@2013-08-09 |  | -0.060% | -5.0% | 845 |
| TGI@2004-01-02 | TGI | 0.058% | 4.8% | 2453 |
| RCL@2004-01-02 | RCL | 0.057% | 4.8% | 1973 |
| BNFT@2013-09-18 | BNFT | 0.056% | 4.7% | 1095 |
| CYTK@2004-04-29 | CYTK | -0.055% | -4.6% | 1089 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00926 | -75.9% | -0.7030% | -5.9% |  |
| 2020-07-27 | KLIC@2004-01-02 | KLIC | 0.05839 | 8.5% | 0.4934% | 4.1% |  |
| 2020-07-20 | INTU@2004-01-02 | INTU | 0.13508 | 3.3% | 0.4413% | 3.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00622 | 69.2% | 0.4300% | 3.6% |  |
| 2020-07-23 | ALGN@2004-01-02 | ALGN | -0.07081 | -6.0% | 0.4213% | 3.5% |  |
| 2020-07-28 | FTCH@2018-09-21 | FTCH | 0.07312 | 4.8% | 0.3524% | 2.9% |  |
| 2020-07-27 | FTCH@2018-09-21 | FTCH | 0.07150 | 4.9% | 0.3479% | 2.9% |  |
| 2020-07-27 | INTU@2004-01-02 | INTU | 0.13290 | 2.6% | 0.3437% | 2.9% |  |
| 2020-07-17 | FTCH@2018-09-21 | FTCH | 0.07176 | 4.6% | 0.3317% | 2.8% |  |
| 2020-07-16 | RCL@2004-01-02 | RCL | -0.04367 | -7.6% | 0.3307% | 2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.46

- Top 1% of name-days: 98% of the gross P&L (16% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe -0.46 (return a year -3.03% against -3.11%).
- Against the market: long side -4.73% a year (Sharpe -0.93), short side 1.61% (Sharpe 0.33; positive = its names lagged the market); long share 151%. Raw: long 0.76%, short -3.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | -1.35% | -0.33 | 0.32 |
| mid | 11% | -0.35% | -0.09 | 0.29 |
| high | 45% | -1.41% | -0.45 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.306% | -9.9% | 6 |
| LGND@2004-01-02 | LGND | -0.261% | 8.4% | 126 |
| SAGE@2014-07-18 | SAGE | -0.251% | 8.1% | 66 |
| ACHN@2006-10-26 | ACHN | 0.238% | -7.7% | 41 |
| CCJ@2004-01-02 | CCJ | -0.235% | 7.6% | 142 |
| CCXI@2012-02-08 | CCXI | 0.232% | -7.5% | 15 |
| PBYI@2012-10-19 | PBYI | -0.229% | 7.4% | 73 |
| RETA@2016-05-26 | RETA | -0.228% | 7.3% | 17 |
| I@2013-04-18 | I | -0.223% | 7.2% | 13 |
| TPTX@2019-04-17 | TPTX | -0.223% | 7.2% | 19 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.04193 | 57.0% | -2.3897% | 7.7% |  |
| 2021-06-15 | SAGE@2014-07-18 | SAGE | 0.11211 | -19.3% | -2.1634% | 7.0% |  |
| 2017-03-20 | OMER@2009-10-08 | OMER | 0.14543 | 11.5% | 1.6695% | -5.4% |  |
| 2021-01-27 | FIZ@2004-01-02 | FIZZ | -0.04145 | 40.2% | -1.6653% | 5.4% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.02351 | -61.9% | 1.4567% | -4.7% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | 0.02872 | 50.6% | 1.4523% | -4.7% |  |
| 2019-11-27 | GTT@2013-06-17 | GTT | -0.05499 | 25.7% | -1.4111% | 4.5% |  |
| 2015-05-20 | ACHN@2006-10-26 | ACHN | -0.08743 | -15.3% | 1.3344% | -4.3% |  |
| 2020-11-19 | BLNK@2018-02-14 | BLNK | 0.05324 | 24.1% | 1.2824% | -4.1% |  |
| 2019-03-11 | MJES@2005-01-26 | PTE | -0.05395 | 22.2% | -1.2002% | 3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.01 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **37,270**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
