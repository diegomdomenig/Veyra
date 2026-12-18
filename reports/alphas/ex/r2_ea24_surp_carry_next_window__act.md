# r2_ea24_surp_carry_next_window__act

EA24 DIAGNOSTIC (reads the future, not tradable): EA1's SZ held in the 3 sessions before the ACTUAL next release (the window W(3) with the true date in place of X).

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.63** |
| Sharpe, gross, unsmoothed | -0.59 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.63 / -0.62 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.60 / -0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -39% / 15% / 3% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.21 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.35% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / -0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 46% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.44 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.59 | -0.33 |
| residual Sharpe after momentum and reversal | 0.63 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.47 |
| rank IC x 100 | -0.02 | 0.06 |
| IC t-stat | -0.21 | 0.69 |
| P&L t-stat, gross, unsmoothed | -1.86 | -1.04 |
| Sharpe, gross, best-net half-life | 0.63 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.63 | **0.63** | 0.13 | -0.05 | 0.16 |
| unsmoothed (h0) | -0.59 | -0.62 | 0.02 | 0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.17 | -0.11 | 0.08 | -0.03 | -0.05 | 0.33 | 0.12 | 0.13 | 0.11 | -0.19 | -0.19 | -0.01 | -0.13 | 0.12 | 0.19 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.27 | -0.59 | -11.73% | 6.17% | 49.0% |
| 2 | -0.68 | -0.15 | -3.68% | 2.71% | 21.5% |
| 5 | -1.18 | -0.43 | -3.05% | 1.79% | 14.2% |
| 10 | -0.97 | -0.25 | -2.06% | 1.35% | 10.7% |
| 20 | -0.00 | 0.53 | -0.00% | 0.58% | 4.6% |
| 40 | 0.17 | 0.61 | 0.26% | 0.44% | 3.5% |
| 60 | 0.23 | 0.63 | 0.35% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.00 | -0.23 | 0.04 | 0.10 | 0.07 | -0.04 | -0.01 | -0.03 | 0.08 | 0.13 | 0.08 | 0.13 | 0.16 | 0.09 | 0.20 | 0.10 | 0.14 | 0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.16 | -0.18 | -0.62 | -0.47 | -0.99 | -0.18 | -0.62 |
| 2014 | 0.17 | 1.89 | 1.31 | 0.08 | -0.68 | 1.89 | 1.31 |
| 2015 | 0.22 | 1.68 | 1.25 | -0.34 | -1.18 | 1.68 | 1.25 |
| 2016 | -0.31 | -1.18 | -1.61 | 0.37 | -0.50 | -1.18 | -1.61 |
| 2017 | 0.02 | 1.10 | 0.74 | -2.02 | -2.71 | 1.10 | 0.74 |
| 2018 | 0.03 | 1.82 | 1.38 | -0.58 | -1.35 | 1.82 | 1.38 |
| 2019 | -0.45 | -1.09 | -1.57 | -0.23 | -0.95 | -1.09 | -1.57 |
| 2020 | 0.08 | -0.17 | -0.56 | -1.56 | -2.19 | -0.17 | -0.56 |
| 2021 | 0.12 | 2.02 | 1.65 | -0.49 | -1.25 | 2.02 | 1.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.63

- Top 1% of name-days: -39% of the gross P&L (15% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 0.88% against 0.95%).
- Against the market: long side 1.23% a year (Sharpe 1.22), short side -0.28% (Sharpe -0.29; positive = its names lagged the market); long share 129%. Raw: long 7.00%, short -6.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.56% | 0.61 | 0.27 |
| mid | 36% | 0.34% | 0.36 | 0.28 |
| high | 5% | 0.05% | 0.07 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ATHN@2007-09-20 |  | -0.088% | -9.2% | 1352 |
| ALGN@2004-01-02 | ALGN | 0.073% | 7.6% | 2068 |
| STMP@2004-01-02 |  | 0.072% | 7.6% | 2021 |
| OSUR@2004-01-02 | OSUR | 0.066% | 6.9% | 1177 |
| OSTK@2004-01-02 | OSTK | -0.053% | -5.6% | 1276 |
| LPSN@2004-01-02 | LPSN | -0.046% | -4.8% | 2054 |
| BLK@2004-01-02 | BLK | 0.046% | 4.8% | 2070 |
| TZOO@2004-01-02 | TZOO | -0.045% | -4.7% | 221 |
| TSLA@2010-06-29 | TSLA | -0.045% | -4.7% | 2055 |
| WAL@2005-06-30 | WAL | 0.044% | 4.7% | 2068 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-18 | ATHN@2007-09-20 | ATHN | -0.03112 | 24.1% | -0.7486% | -7.9% |  |
| 2013-10-18 | ALGN@2004-01-02 | ALGN | 0.02358 | 26.2% | 0.6186% | 6.5% |  |
| 2017-05-04 | OSUR@2004-01-02 | OSUR | 0.02711 | 18.4% | 0.4987% | 5.2% |  |
| 2015-11-04 | MXL@2010-03-24 | MXL | -0.01531 | 27.9% | -0.4268% | -4.5% |  |
| 2013-10-17 | SCSS@2004-01-02 | SCSS | -0.01756 | -21.5% | 0.3781% | 4.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00185 | 193.5% | 0.3584% | 3.8% |  |
| 2018-11-06 | MBUU@2014-01-31 | MBUU | 0.02103 | 16.5% | 0.3470% | 3.6% |  |
| 2017-11-09 | OSTK@2004-01-02 | OSTK | -0.01098 | 30.7% | -0.3368% | -3.5% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00384 | 87.3% | 0.3349% | 3.5% |  |
| 2013-10-17 | TZOO@2004-01-02 | TZOO | 0.02337 | -12.5% | -0.2924% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.59

- Top 1% of name-days: 97% of the gross P&L (28% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe -0.60 (return a year -5.30% against -5.44%).
- Against the market: long side -3.06% a year (Sharpe -0.41), short side -2.37% (Sharpe -0.33; positive = its names lagged the market); long share 56%. Raw: long 0.50%, short -5.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | -0.91% | -0.13 | 0.14 |
| mid | -20% | 1.10% | 0.19 | 0.14 |
| high | 103% | -5.63% | -1.16 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SFIX@2017-11-17 | SFIX | -0.789% | 14.5% | 10 |
| EXPR@2010-05-13 | EXPR | 0.550% | -10.1% | 46 |
| CIEN@2004-01-02 | CIEN | -0.428% | 7.9% | 69 |
| ZAGG@2009-11-10 | ZAGG | -0.419% | 7.7% | 30 |
| HOME@2016-08-04 | HOME | 0.419% | -7.7% | 10 |
| OSTK@2004-01-02 | OSTK | 0.412% | -7.6% | 50 |
| FL@2004-01-02 | FL | -0.396% | 7.3% | 78 |
| FRAN@2011-07-22 | FRAN | 0.388% | -7.1% | 18 |
| DKS@2004-01-02 | DKS | -0.378% | 6.9% | 55 |
| DXPE@2004-01-02 | DXPE | -0.370% | 6.8% | 57 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-12-09 | CONN@2004-01-02 | CONN | -0.12206 | -40.6% | 4.9604% | -9.1% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | -0.09827 | 39.2% | -3.8564% | 7.1% |  |
| 2019-03-27 | HOME@2016-08-04 | HOME | -0.18591 | -20.4% | 3.7833% | -7.0% |  |
| 2019-12-10 | CONN@2004-01-02 | CONN | 0.11208 | -33.4% | -3.7451% | 6.9% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.06209 | 60.2% | -3.7390% | 6.9% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | 0.06375 | -54.4% | -3.4688% | 6.4% |  |
| 2017-03-15 | NPTN@2011-02-02 | NPTN | -0.18878 | 18.2% | -3.4346% | 6.3% |  |
| 2020-03-17 | MDB@2017-10-19 | MDB | -0.20275 | 15.7% | -3.1855% | 5.9% |  |
| 2019-11-14 | IGT@2004-01-02 | IGT | 0.12939 | 23.5% | 3.0391% | -5.6% |  |
| 2020-03-12 | OSTK@2004-01-02 | OSTK | -0.11544 | -24.9% | 2.8733% | -5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.28 | -0.23 |

## Trials

Trials in this window, every evaluation counted: **62,078**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
