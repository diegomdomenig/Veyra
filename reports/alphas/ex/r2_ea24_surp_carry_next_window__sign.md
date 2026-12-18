# r2_ea24_surp_carry_next_window__sign

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; the sign of the last surprise only (beat +1, miss -1, meet 0) in W(3).

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.37 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.39 / -0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -135% / 16% / -19% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.61 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | -0.0012 / -0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / -0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 59% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.20 | -0.06 |
| residual Sharpe after momentum and reversal | 0.37 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.29 |
| rank IC x 100 | 0.05 | 0.08 |
| IC t-stat | 0.61 | 0.92 |
| P&L t-stat, gross, unsmoothed | -0.74 | -0.19 |
| Sharpe, gross, best-net half-life | 0.41 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.37** | 0.16 | -0.05 | 0.21 |
| unsmoothed (h0) | -0.20 | -0.03 | 0.05 | -0.75 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.16 | -0.11 | 0.09 | -0.02 | -0.08 | 0.40 | 0.12 | 0.22 | 0.12 | -0.22 | -0.20 | -0.02 | -0.15 | 0.14 | 0.25 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | -0.20 | -8.35% | 5.70% | 45.2% |
| 2 | -0.81 | -0.41 | -6.07% | 2.84% | 22.5% |
| 5 | -0.77 | -0.21 | -2.54% | 1.66% | 13.1% |
| 10 | -0.55 | 0.08 | -1.05% | 0.99% | 7.9% |
| 20 | -0.14 | 0.35 | -0.22% | 0.61% | 4.8% |
| 40 | -0.01 | 0.39 | -0.02% | 0.46% | 3.7% |
| 60 | 0.04 | 0.41 | 0.06% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.04 | -0.05 | 0.04 | 0.03 | 0.05 | 0.02 | -0.03 | -0.00 | 0.06 | 0.11 | 0.15 | 0.20 | 0.17 | 0.17 | 0.16 | 0.16 | 0.11 | 0.16 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.32 | 0.15 | -0.24 | 0.58 | 0.25 | 0.15 | -0.24 |
| 2014 | 0.16 | 1.95 | 1.40 | -0.23 | -0.95 | 1.95 | 1.40 |
| 2015 | -0.03 | 0.98 | 0.56 | -1.58 | -2.20 | 0.98 | 0.56 |
| 2016 | -0.22 | -1.91 | -2.32 | -0.50 | -1.18 | -1.91 | -2.32 |
| 2017 | 0.29 | 0.88 | 0.49 | -1.42 | -2.05 | 0.88 | 0.49 |
| 2018 | -0.26 | 0.47 | 0.04 | 0.08 | -0.60 | 0.47 | 0.04 |
| 2019 | -0.02 | -1.07 | -1.56 | 0.91 | 0.43 | -1.07 | -1.56 |
| 2020 | 0.61 | 0.61 | 0.29 | -0.16 | -0.43 | 0.61 | 0.29 |
| 2021 | -0.21 | 1.59 | 1.26 | 0.38 | -0.31 | 1.59 | 1.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: -135% of the gross P&L (16% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.63% against 0.68%).
- Against the market: long side 0.80% a year (Sharpe 0.83), short side -0.13% (Sharpe -0.11; positive = its names lagged the market); long share 120%. Raw: long 6.61%, short -5.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | 0.63% | 0.65 | 0.28 |
| mid | 3% | 0.02% | 0.02 | 0.28 |
| high | 4% | 0.03% | 0.04 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.060% | -8.9% | 917 |
| ARWR@2004-09-03 | ARWR | -0.057% | -8.5% | 927 |
| NLNK@2011-11-11 | NLNK | -0.055% | -8.2% | 1049 |
| SCSS@2004-01-02 | SNBR | 0.047% | 7.0% | 2070 |
| XLRN@2013-09-19 |  | -0.047% | -6.9% | 1708 |
| LJPC@2004-01-02 | LJPC | 0.047% | 6.9% | 450 |
| STAA@2004-01-02 | STAA | 0.047% | 6.9% | 861 |
| IMMU@2004-01-02 |  | -0.046% | -6.9% | 885 |
| CELH@2017-05-24 | CELH | 0.044% | 6.6% | 293 |
| SCH@2004-01-02 | SCHW | -0.044% | -6.5% | 2071 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-09 | OSTK@2004-01-02 | OSTK | -0.01568 | 30.7% | -0.4810% | -7.1% |  |
| 2013-10-17 | SCSS@2004-01-02 | SCSS | -0.01835 | -21.5% | 0.3951% | 5.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00413 | 87.3% | 0.3601% | 5.3% |  |
| 2013-10-18 | ATHN@2007-09-20 | ATHN | -0.01452 | 24.1% | -0.3493% | -5.2% |  |
| 2015-11-04 | MXL@2010-03-24 | MXL | -0.01228 | 27.9% | -0.3423% | -5.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00283 | 108.0% | -0.3053% | -4.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00132 | 230.9% | 0.3042% | 4.5% |  |
| 2020-11-05 | ACTY@2004-02-05 | PEIX | 0.01112 | 26.4% | 0.2937% | 4.3% |  |
| 2021-03-04 | BNGO@2018-09-21 | BNGO | -0.01499 | -19.3% | 0.2893% | 4.3% |  |
| 2013-10-18 | ALGN@2004-01-02 | ALGN | 0.01092 | 26.2% | 0.2866% | 4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.20

- Top 1% of name-days: 104% of the gross P&L (33% of the absolute contributions); top 10 names: -70%.
- Returns clipped at ±30%: gross Sharpe -0.23 (return a year -2.47% against -2.52%).
- Against the market: long side -1.97% a year (Sharpe -0.27), short side -0.62% (Sharpe -0.06; positive = its names lagged the market); long share 76%. Raw: long 3.96%, short -6.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | -0.32% | -0.04 | 0.19 |
| mid | -43% | 1.09% | 0.15 | 0.18 |
| high | 130% | -3.28% | -0.64 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LE@2014-04-07 | LE | 1.703% | -67.7% | 71 |
| VNCE@2013-11-22 | VNCE | -0.852% | 33.9% | 8 |
| SFIX@2017-11-17 | SFIX | -0.695% | 27.6% | 29 |
| DSW@2005-06-29 | DBI | 0.622% | -24.7% | 95 |
| SAIC@2013-09-30 | SAIC | -0.603% | 24.0% | 72 |
| EXPR@2010-05-13 | EXPR | 0.569% | -22.6% | 77 |
| BGG@2004-01-02 | BGG | 0.528% | -21.0% | 115 |
| CLDR@2017-04-28 | CLDR | 0.510% | -20.3% | 39 |
| PLCE@2004-01-02 | PLCE | -0.505% | 20.1% | 147 |
| HOME@2016-08-04 | HOME | 0.482% | -19.2% | 37 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-17 | DSW@2005-06-29 | DBI | -0.34603 | -31.4% | 10.8751% | -43.3% |  |
| 2020-03-17 | LE@2014-04-07 | LE | 0.16253 | 60.2% | 9.7875% | -38.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.06557 | 124.5% | -8.1630% | 32.5% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | -0.17325 | 39.2% | -6.7984% | 27.1% |  |
| 2015-09-04 | VNCE@2013-11-22 | VNCE | 0.13670 | -43.5% | -5.9428% | 23.6% |  |
| 2020-03-17 | PLCE@2004-01-02 | PLCE | 0.18350 | -29.1% | -5.3434% | 21.3% |  |
| 2020-03-18 | GES@2004-01-02 | GES | -0.13765 | -38.1% | 5.2408% | -20.9% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.08984 | -57.2% | 5.1357% | -20.4% |  |
| 2016-09-01 | GCO@2004-01-02 | GCO | 0.15149 | -32.8% | -4.9740% | 19.8% |  |
| 2020-03-24 | SAIC@2013-09-30 | SAIC | -0.22188 | 18.7% | -4.1582% | 16.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.12 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **61,686**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
