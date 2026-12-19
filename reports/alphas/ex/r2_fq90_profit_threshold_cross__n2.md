# r2_fq90_profit_threshold_cross__n2

As the catalogue form, previous streak of 2 quarters (both observed).

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.08 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.14 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -337% / 31% / 93% |
| rank IC (1 session ahead), mean | -0.0041 |
| IC information ratio, annualised | -0.79 |
| IC t-stat (Newey-West, 10 lags) | -2.51 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0066 / 3.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.41 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / 0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.09 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.13 | 0.09 |
| residual Sharpe after momentum and reversal | -0.08 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.10 |
| rank IC x 100 | -0.41 | -0.15 |
| IC t-stat | -2.51 | -1.28 |
| P&L t-stat, gross, unsmoothed | 0.41 | 0.27 |
| Sharpe, gross, best-net half-life | 0.13 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.14 |
| best-net half-life | 2 | 2 |
| style R² | 0.27 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.13 | **-0.08** | 0.31 | 0.01 | 0.27 |
| unsmoothed (h0) | 0.13 | -0.08 | 0.30 | 0.01 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.02 | -0.01 | -0.01 | 0.03 | 0.46 | -0.02 | 0.10 | 0.12 | -0.18 | -0.22 | -0.03 | -0.09 | 0.21 | 0.27 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.13 | -0.52% | 0.63% | 5.0% |
| 2 | -0.14 | 0.13 | -0.39% | 0.50% | 4.0% |
| 5 | -0.15 | 0.11 | -0.40% | 0.46% | 3.6% |
| 10 | -0.16 | 0.09 | -0.44% | 0.43% | 3.4% |
| 20 | -0.19 | 0.06 | -0.49% | 0.40% | 3.2% |
| 40 | -0.19 | 0.05 | -0.48% | 0.37% | 2.9% |
| 60 | -0.19 | 0.06 | -0.46% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.41 | -0.39 | -0.39 | -0.36 | -0.35 | -0.34 | -0.34 | -0.35 | -0.35 | -0.35 | -0.34 | -0.33 | -0.33 | -0.35 | -0.35 | -0.34 | -0.36 | -0.35 | -0.35 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.76 | 1.47 | 1.16 | 1.31 | 0.96 | 1.47 | 1.16 |
| 2013 | -0.13 | -1.52 | -1.91 | -1.35 | -1.81 | -1.52 | -1.91 |
| 2014 | -1.22 | -0.06 | -0.40 | -0.10 | -0.51 | -0.06 | -0.40 |
| 2015 | -1.02 | 0.79 | 0.54 | 0.94 | 0.64 | 0.79 | 0.54 |
| 2016 | -0.21 | -1.35 | -1.61 | -1.26 | -1.55 | -1.35 | -1.61 |
| 2017 | -0.43 | 0.69 | 0.37 | 0.70 | 0.32 | 0.69 | 0.37 |
| 2018 | -0.09 | 0.25 | -0.07 | 0.41 | 0.02 | 0.25 | -0.07 |
| 2019 | -0.55 | -0.63 | -0.91 | -0.76 | -1.08 | -0.63 | -0.91 |
| 2020 | -0.72 | -0.11 | -0.31 | -0.30 | -0.53 | -0.11 | -0.31 |
| 2021 | 1.04 | 2.17 | 1.81 | 2.23 | 1.82 | 2.17 | 1.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.13

- Top 1% of name-days: -337% of the gross P&L (31% of the absolute contributions); top 10 names: 93%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.38% against 0.36%).
- Against the market: long side 0.35% a year (Sharpe 0.15), short side 0.01% (Sharpe 0.00; positive = its names lagged the market); long share 97%. Raw: long 8.22%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | -0.09% | -0.05 | 0.36 |
| mid | 103% | 0.38% | 0.24 | 0.33 |
| high | 21% | 0.08% | 0.06 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.103% | 28.5% | 1929 |
| AMD@2004-01-02 | AMD | 0.085% | 23.4% | 1532 |
| X@2004-01-02 | X | 0.075% | 20.8% | 2517 |
| CRK@2004-01-02 | CRK | 0.074% | 20.5% | 839 |
| KNDI@2008-03-18 | KNDI | -0.074% | -20.4% | 1007 |
| ANR@2005-02-15 | ANR | 0.074% | 20.3% | 564 |
| DVN@2004-01-02 | DVN | 0.073% | 20.2% | 2517 |
| WPXw@2011-12-12 |  | -0.073% | -20.0% | 1969 |
| SIG@2004-11-16 | SIG | 0.071% | 19.6% | 2517 |
| GHL@2004-05-06 | GHL | -0.070% | -19.4% | 2244 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00427 | 114.4% | -0.4887% | -13.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00522 | -87.3% | 0.4555% | 12.6% | yes |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00728 | 55.4% | 0.4028% | 11.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00475 | 83.0% | -0.3937% | -10.9% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.00821 | -44.4% | 0.3644% | 10.1% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00410 | 84.2% | -0.3456% | -9.5% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | -0.00522 | 62.4% | -0.3255% | -9.0% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.00734 | 43.1% | 0.3163% | 8.7% |  |
| 2013-07-01 | ONXX@2004-01-02 | ONXX | -0.00610 | 51.3% | -0.3129% | -8.6% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00557 | 55.9% | -0.3116% | -8.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: -353% of the gross P&L (31% of the absolute contributions); top 10 names: 93%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.37% against 0.36%).
- Against the market: long side 0.31% a year (Sharpe 0.13), short side 0.04% (Sharpe 0.01; positive = its names lagged the market); long share 89%. Raw: long 8.19%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.02% | 0.01 | 0.36 |
| mid | 93% | 0.33% | 0.21 | 0.33 |
| high | 1% | 0.00% | 0.00 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.100% | 28.0% | 1929 |
| SSP@2004-01-02 | SSP | 0.085% | 24.0% | 2055 |
| AMD@2004-01-02 | AMD | 0.084% | 23.6% | 1532 |
| WPXw@2011-12-12 |  | -0.083% | -23.2% | 1969 |
| MTW@2004-01-02 | MTW | -0.080% | -22.4% | 2412 |
| ANR@2005-02-15 | ANR | 0.076% | 21.4% | 564 |
| DO@2004-01-02 | DO | 0.075% | 21.0% | 2034 |
| X@2004-01-02 | X | 0.073% | 20.6% | 2517 |
| KNDI@2008-03-18 | KNDI | -0.073% | -20.5% | 1007 |
| CRK@2004-01-02 | CRK | 0.072% | 20.3% | 839 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00404 | 114.4% | -0.4622% | -13.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00514 | -87.3% | 0.4489% | 12.6% | yes |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00471 | 83.0% | -0.3910% | -11.0% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00694 | 55.4% | 0.3841% | 10.8% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.00826 | -44.4% | 0.3663% | 10.3% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00410 | 84.2% | -0.3451% | -9.7% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | -0.00520 | 62.4% | -0.3242% | -9.1% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.00734 | 43.1% | 0.3159% | 8.9% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00557 | 55.9% | -0.3114% | -8.8% |  |
| 2013-07-01 | ONXX@2004-01-02 | ONXX | -0.00607 | 51.3% | -0.3111% | -8.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.42 | -0.33 |

## Trials

Trials in this window, every evaluation counted: **90,890**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
