# r2_ow80_activist_sub5__a1_small_hold5

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; A1, less liquid half, first 5 sessions.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.38 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.38 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 451% / 32% / 80% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.28 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0093 / -0.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.55 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -1.30 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 5.7% |
| cost-model cost a year | 5.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.29% / -0.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 30% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.38 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.19 | 0.11 |
| residual Sharpe after momentum and reversal | 0.38 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.37 |
| rank IC x 100 | -0.10 | -0.57 |
| IC t-stat | -0.28 | -1.78 |
| P&L t-stat, gross, unsmoothed | 0.55 | 0.32 |
| Sharpe, gross, best-net half-life | 0.37 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.16 |
| best-net half-life | 20 | 20 |
| style R² | 0.02 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.37 | **0.38** | 0.02 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.19 | 0.17 | 0.03 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | 0.02 | -0.05 | 0.05 | -0.03 | 0.02 | 0.03 | 0.00 | 0.01 | -0.03 | -0.01 | -0.07 | 0.03 | 0.01 | 0.02 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.19 | -1.24% | 2.13% | 16.9% |
| 2 | -0.13 | 0.18 | -0.65% | 1.45% | 11.5% |
| 5 | 0.05 | 0.32 | 0.28% | 1.26% | 10.0% |
| 10 | -0.15 | 0.13 | -0.69% | 1.12% | 8.9% |
| 20 | 0.07 | 0.37 | 0.21% | 0.71% | 5.7% |
| 40 | -0.08 | 0.20 | -0.17% | 0.34% | 2.7% |
| 60 | -0.10 | 0.16 | -0.23% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.15 | -0.28 | -0.51 | -0.37 | -0.23 | 0.06 | 0.34 | 0.16 | 0.05 | 0.08 | 0.16 | 0.01 | -0.13 | 0.23 | 0.40 | 0.33 | 0.37 | 0.33 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | 1.56 | 1.29 | 1.91 | 1.24 | 1.56 | 1.29 |
| 2013 | -0.96 | 1.69 | 1.31 | 1.17 | 0.79 | 1.69 | 1.31 |
| 2014 | 0.26 | 0.21 | -0.13 | -2.07 | -2.35 | 0.21 | -0.13 |
| 2015 | -1.38 | -1.13 | -1.48 | -0.44 | -0.92 | -1.13 | -1.48 |
| 2016 | 0.23 | 0.05 | -0.18 | -0.30 | -0.87 | 0.05 | -0.18 |
| 2017 | 1.35 | 0.98 | 0.68 | 0.94 | 0.60 | 0.98 | 0.68 |
| 2018 | -2.12 | -0.60 | -0.97 | 0.20 | -0.27 | -0.60 | -0.97 |
| 2019 | 0.72 | 1.92 | 1.70 | 1.74 | 1.40 | 1.92 | 1.70 |
| 2020 | 1.14 | -1.60 | -1.94 | -1.25 | -1.78 | -1.60 | -1.94 |
| 2021 | 2.46 | -0.42 | -0.96 | 0.83 | 0.16 | -0.42 | -0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.37

- Top 1% of name-days: 451% of the gross P&L (32% of the absolute contributions); top 10 names: 80%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.16% against 1.16%).
- Against the market: long side 1.29% a year (Sharpe 0.38), short side -0.12% (Sharpe -0.08; positive = its names lagged the market); long share 111%. Raw: long 7.19%, short -6.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | -0.26% | -0.10 | 0.46 |
| mid | 214% | 2.48% | 1.08 | 0.35 |
| high | -91% | -1.05% | -1.01 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APPN@2017-05-25 | APPN | 0.660% | 57.0% | 762 |
| FRME@2004-01-02 | FRME | -0.573% | -49.4% | 1106 |
| EFSC@2005-02-08 | EFSC | -0.439% | -37.9% | 354 |
| ITMN@2004-01-02 |  | 0.232% | 20.0% | 668 |
| UNT@2004-01-02 | UNT | 0.219% | 18.9% | 1874 |
| GNCMA@2004-01-02 |  | 0.191% | 16.4% | 1185 |
| THRX@2004-10-05 | INVA | 0.178% | 15.4% | 2374 |
| MAKO@2008-02-14 |  | 0.162% | 14.0% | 486 |
| HIIQ@2013-02-08 |  | 0.154% | 13.3% | 691 |
| DTLK@2004-01-02 | DTLK | 0.147% | 12.6% | 368 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-08 | APPN@2017-05-25 | APPN | 0.37994 | 7.6% | 2.8782% | 24.9% |  |
| 2019-02-07 | APPN@2017-05-25 | APPN | 0.38195 | 6.7% | 2.5503% | 22.0% |  |
| 2016-05-06 | UNT@2004-01-02 | UNT | 0.10107 | 20.6% | 2.0792% | 18.0% |  |
| 2019-02-12 | APPN@2017-05-25 | APPN | 0.37222 | 4.5% | 1.6754% | 14.5% |  |
| 2019-11-12 | GNCMA@2004-01-02 | GLIBA | 0.31774 | 5.2% | 1.6438% | 14.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00935 | 170.8% | 1.5965% | 13.8% |  |
| 2016-05-10 | UNT@2004-01-02 | UNT | 0.11908 | 12.6% | 1.4947% | 12.9% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.01619 | 82.2% | 1.3304% | 11.5% |  |
| 2020-05-12 | FRME@2004-01-02 | FRME | 0.18886 | -6.4% | -1.2019% | -10.4% |  |
| 2019-08-02 | FRME@2004-01-02 | FRME | 0.40990 | -2.9% | -1.1769% | -10.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: 254% of the gross P&L (49% of the absolute contributions); top 10 names: 77%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.90% against 0.97%).
- Against the market: long side 1.31% a year (Sharpe 0.24), short side -0.32% (Sharpe -0.19; positive = its names lagged the market); long share 133%. Raw: long 3.51%, short -2.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -140% | -1.37% | -0.32 | 0.14 |
| mid | 285% | 2.77% | 0.77 | 0.10 |
| high | -45% | -0.43% | -0.54 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IPI@2008-04-22 | IPI | -0.806% | -82.7% | 318 |
| THRX@2004-10-05 | INVA | 0.784% | 80.4% | 759 |
| APPN@2017-05-25 | APPN | 0.593% | 60.9% | 197 |
| ACIA@2016-05-13 |  | 0.593% | 60.8% | 275 |
| FRME@2004-01-02 | FRME | -0.584% | -59.9% | 312 |
| SREV@2011-03-25 | SREV | -0.552% | -56.7% | 196 |
| NKTR@2004-01-02 | NKTR | 0.499% | 51.2% | 759 |
| EZPW@2004-01-02 | EZPW | -0.392% | -40.2% | 337 |
| CALL@2010-07-19 | CALL | 0.310% | 31.8% | 335 |
| DTLK@2004-01-02 | DTLK | 0.306% | 31.4% | 135 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-03-04 | THRX@2004-10-05 | THRX | 0.34246 | 16.1% | 5.5167% | 56.7% |  |
| 2014-05-02 | SREV@2011-03-25 | SREV | 0.16807 | -32.8% | -5.5126% | -56.6% |  |
| 2017-03-20 | NKTR@2004-01-02 | NKTR | 0.11213 | 42.6% | 4.7819% | 49.1% |  |
| 2018-11-02 | ACIA@2016-05-13 | ACIA | 0.15544 | 22.7% | 3.5238% | 36.2% |  |
| 2014-07-21 | EZPW@2004-01-02 | EZPW | 0.27733 | -12.2% | -3.3917% | -34.8% |  |
| 2017-11-03 | FNGN@2010-03-16 | FNGN | 0.13895 | -24.1% | -3.3498% | -34.4% |  |
| 2019-02-08 | APPN@2017-05-25 | APPN | 0.38015 | 7.6% | 2.8798% | 29.6% |  |
| 2015-05-12 | CALL@2010-07-19 | CALL | 0.26192 | 10.2% | 2.6825% | 27.6% |  |
| 2015-09-23 | IPI@2008-04-22 | IPI | 0.28795 | -9.3% | -2.6775% | -27.5% |  |
| 2019-02-07 | APPN@2017-05-25 | APPN | 0.38195 | 6.7% | 2.5503% | 26.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.03 | -0.46 |

## Trials

Trials in this window, every evaluation counted: **72,382**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
