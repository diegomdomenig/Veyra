# r2_ma26_aday_beta_spread__lvl_h2_ctrl

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: control (level): beta_A alone, shrunk with its own standard error, held over the A-day and the session after it.

Family MA, catalogue idea MA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.35 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.34 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -101% / 14% / -34% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 2.03 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 2.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.70 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.13 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / 0.25% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.36.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.35 |
| best-gross half-life | 2 | 10 |
| Sharpe, gross, unsmoothed | 0.20 | 0.34 |
| residual Sharpe after momentum and reversal | 0.35 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.33 |
| rank IC x 100 | 0.38 | 0.47 |
| IC t-stat | 2.03 | 0.80 |
| P&L t-stat, gross, unsmoothed | 0.70 | 1.03 |
| Sharpe, gross, best-net half-life | 0.24 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.26 |
| best-net half-life | 10 | 10 |
| style R² | 0.14 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.32 | **0.35** | -0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.20 | 0.21 | -0.02 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.12 | -0.20 | 0.03 | 0.02 | -0.18 | -0.02 | 0.01 | -0.03 | 0.08 | -0.03 | 0.14 | 0.13 | 0.10 | -0.08 | 0.14 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.50 | 0.20 | -2.65% | 2.79% | 22.2% |
| 2 | -1.13 | 0.32 | -1.78% | 2.12% | 16.8% |
| 5 | -0.30 | 0.28 | -0.55% | 0.83% | 6.6% |
| 10 | -0.06 | 0.24 | -0.10% | 0.29% | 2.3% |
| 20 | -0.11 | 0.19 | -0.19% | 0.27% | 2.2% |
| 40 | -0.12 | 0.18 | -0.21% | 0.27% | 2.1% |
| 60 | -0.13 | 0.18 | -0.21% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.17 | -0.03 | -0.20 | 0.13 | 0.06 | 0.20 | 0.47 | 0.17 | 0.02 | 0.12 | 0.63 | 0.58 | 0.13 | 0.05 | 0.04 | 0.18 | 0.08 | 0.21 | 0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 1.18 | -0.81 | 1.11 | -2.82 | 1.40 | 1.00 |
| 2013 | 1.35 | 0.82 | -1.34 | 0.66 | -2.67 | 0.25 | -0.19 |
| 2014 | -0.26 | -1.32 | -3.22 | -0.98 | -3.99 | -1.76 | -2.06 |
| 2015 | -0.16 | -0.25 | -3.07 | 0.33 | -4.43 | -1.30 | -1.68 |
| 2016 | 0.36 | -0.36 | -2.20 | -0.87 | -3.31 | -0.52 | -0.86 |
| 2017 | 1.25 | 1.16 | -0.79 | 1.70 | -2.45 | 0.47 | 0.12 |
| 2018 | -0.05 | -0.66 | -2.30 | 0.23 | -3.98 | -0.34 | -0.72 |
| 2019 | -0.16 | -0.85 | -1.98 | -1.18 | -3.83 | 0.37 | 0.10 |
| 2020 | 0.85 | 2.09 | 1.11 | 1.12 | -0.86 | 1.80 | 1.52 |
| 2021 | 0.20 | 0.56 | -0.11 | 0.36 | -1.37 | 0.83 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.32

- Top 1% of name-days: -101% of the gross P&L (14% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.52% against 0.49%).
- Against the market: long side 0.10% a year (Sharpe 0.12), short side 0.40% (Sharpe 0.41; positive = its names lagged the market); long share 21%. Raw: long 3.67%, short -3.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.34% | 0.44 | 0.21 |
| mid | 63% | 0.31% | 0.38 | 0.21 |
| high | -31% | -0.15% | -0.21 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 | STRP | -0.052% | -10.6% | 354 |
| NVAX@2004-01-02 | NVAX | -0.045% | -9.1% | 627 |
| TSLA@2010-06-29 | TSLA | -0.039% | -7.8% | 1501 |
| SEDG@2015-03-26 | SEDG | 0.032% | 6.5% | 721 |
| ENOC@2007-05-18 | ENOC | -0.030% | -6.1% | 635 |
| PENN@2004-01-02 | PENN | -0.029% | -5.8% | 1562 |
| EXAS@2004-01-02 | EXAS | -0.028% | -5.8% | 1562 |
| PCRX@2011-02-03 | PCRX | -0.028% | -5.6% | 1408 |
| DXCM@2005-04-14 | DXCM | 0.027% | 5.5% | 1562 |
| AMHC@2004-01-02 | TVTY | 0.025% | 5.2% | 1562 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00231 | 70.5% | -0.1630% | -3.3% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00190 | -85.4% | 0.1624% | 3.3% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00141 | 114.4% | -0.1618% | -3.3% |  |
| 2021-08-12 | XONE@2013-02-07 | XONE | -0.00344 | 45.1% | -0.1551% | -3.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00102 | 151.2% | -0.1544% | -3.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00138 | 87.3% | -0.1206% | -2.5% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00166 | -72.3% | 0.1202% | 2.4% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00140 | 77.5% | 0.1088% | 2.2% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | -0.00202 | 53.6% | -0.1085% | -2.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00081 | 130.0% | 0.1053% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: -180% of the gross P&L (14% of the absolute contributions); top 10 names: -97%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.24% against 0.21%).
- Against the market: long side 0.09% a year (Sharpe 0.17), short side 0.11% (Sharpe 0.18; positive = its names lagged the market); long share 45%. Raw: long 1.78%, short -1.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 115% | 0.24% | 0.47 | 0.08 |
| mid | 10% | 0.02% | 0.04 | 0.08 |
| high | -25% | -0.05% | -0.11 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 | STRP | -0.037% | -18.0% | 133 |
| NVAX@2004-01-02 | NVAX | -0.027% | -13.1% | 236 |
| GME@2004-01-02 | GME | -0.020% | -9.9% | 555 |
| NAV@2004-01-02 |  | -0.019% | -9.2% | 581 |
| MYOK@2015-10-29 | MYOK | -0.016% | -8.0% | 188 |
| MFRM@2011-11-18 |  | -0.016% | -8.0% | 175 |
| SKYW@2004-01-02 | SKYW | -0.016% | -8.0% | 607 |
| TLRY@2018-07-19 | TLRY | -0.016% | -7.8% | 89 |
| EXAS@2004-01-02 | EXAS | -0.016% | -7.7% | 607 |
| TRGP@2010-12-07 | TRGP | -0.016% | -7.6% | 556 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00141 | 114.4% | -0.1617% | -7.8% |  |
| 2021-08-12 | XONE@2013-02-07 | XONE | -0.00344 | 45.1% | -0.1555% | -7.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00103 | 151.2% | -0.1554% | -7.5% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | 0.00173 | 54.5% | 0.0944% | 4.6% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00150 | -62.9% | -0.0941% | -4.6% |  |
| 2019-04-08 | NBEV@2017-02-14 | NBEV | -0.00243 | 38.6% | -0.0939% | -4.6% |  |
| 2019-08-14 | MYGN@2004-01-02 | MYGN | 0.00218 | -42.8% | -0.0933% | -4.5% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | -0.00153 | 50.9% | -0.0778% | -3.8% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.00154 | -49.7% | 0.0766% | 3.7% |  |
| 2020-10-05 | MYOK@2015-10-29 | MYOK | -0.00130 | 57.8% | -0.0750% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.39 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **64,836**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
