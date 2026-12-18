# r2_ea2_surp_in_surprise__ez12_o63vs_win

EA2 __ez12_own63_vs inside the next release's window only: from 5 sessions before the expected next release until it comes (at most 63 sessions after the last one).

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.36** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.35 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.42 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 14% / 16% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 3.13 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 7% |
| event IC (scored names only), mean / t-stat | 0.0060 / 1.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.86 |
| Sharpe, net, traded one session later | 0.79 |
| Sharpe, net of the cost model ($100M) | 0.44 |
| annual return, net of 5 bps | 1.04% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / 0.58% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.55.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.36 | 0.51 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.40 | 0.02 |
| residual Sharpe after momentum and reversal | 1.35 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 1.42 | 0.55 |
| rank IC x 100 | 0.15 | 0.19 |
| IC t-stat | 3.13 | 3.69 |
| P&L t-stat, gross, unsmoothed | 1.31 | 0.06 |
| Sharpe, gross, best-net half-life | 1.36 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.86 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.36 | **1.35** | 0.07 | -0.02 | 0.08 |
| unsmoothed (h0) | 0.40 | 0.41 | 0.02 | -0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | -0.01 | 0.07 | -0.00 | -0.02 | 0.25 | 0.05 | 0.31 | 0.01 | -0.24 | -0.22 | -0.06 | -0.22 | 0.15 | 0.18 | 0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.40 | -2.87% | 5.47% | 43.4% |
| 2 | -0.63 | -0.04 | -3.55% | 3.11% | 24.7% |
| 5 | -0.31 | 0.38 | -0.80% | 1.58% | 12.5% |
| 10 | 0.05 | 0.81 | 0.08% | 0.96% | 7.6% |
| 20 | 0.44 | 1.08 | 0.58% | 0.65% | 5.1% |
| 40 | 0.74 | 1.29 | 0.91% | 0.47% | 3.7% |
| 60 | 0.86 | 1.36 | 1.04% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.12 | 0.06 | 0.05 | 0.03 | 0.01 | -0.00 | -0.05 | -0.05 | -0.02 | 0.12 | 0.03 | 0.03 | 0.03 | 0.01 | -0.00 | 0.08 | 0.07 | 0.07 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.23 | 1.69 | 1.38 | 1.49 | 0.79 | 1.69 | 1.38 |
| 2014 | 0.23 | 1.28 | 0.53 | 1.52 | 0.67 | 1.28 | 0.53 |
| 2015 | 0.22 | 3.49 | 2.91 | 0.26 | -0.72 | 3.49 | 2.91 |
| 2016 | 0.30 | -0.61 | -1.17 | -0.70 | -1.68 | -0.61 | -1.17 |
| 2017 | 0.26 | 1.99 | 1.38 | 0.65 | -0.25 | 1.99 | 1.38 |
| 2018 | 0.07 | 1.47 | 0.91 | -0.05 | -1.20 | 1.47 | 0.91 |
| 2019 | 0.03 | 1.18 | 0.59 | 0.61 | -0.23 | 1.18 | 0.59 |
| 2020 | -0.06 | 0.91 | 0.37 | -0.02 | -0.72 | 0.91 | 0.37 |
| 2021 | 0.10 | 1.81 | 1.29 | 0.72 | -0.19 | 1.81 | 1.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.36

- Top 1% of name-days: 29% of the gross P&L (14% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 1.42 (return a year 1.70% against 1.65%).
- Against the market: long side 1.08% a year (Sharpe 0.69), short side 0.58% (Sharpe 0.41; positive = its names lagged the market); long share 65%. Raw: long 6.88%, short -5.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.54% | 0.79 | 0.24 |
| mid | 37% | 0.61% | 0.84 | 0.27 |
| high | 31% | 0.51% | 0.69 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RHAT@2004-01-02 |  | 0.126% | 7.6% | 1477 |
| TIBX@2004-01-02 |  | 0.100% | 6.1% | 326 |
| ALGN@2004-01-02 | ALGN | 0.065% | 3.9% | 2070 |
| STMP@2004-01-02 |  | 0.055% | 3.4% | 2022 |
| IHS@2005-11-11 | INFO | 0.048% | 2.9% | 2088 |
| CAG@2004-01-02 | CAG | -0.046% | -2.8% | 2088 |
| SYK@2004-01-02 | SYK | -0.042% | -2.5% | 2070 |
| ROL@2004-01-02 | ROL | -0.041% | -2.5% | 2007 |
| ADBE@2004-01-02 | ADBE | 0.039% | 2.3% | 2088 |
| GPN@2004-01-02 | GPN | -0.038% | -2.3% | 2084 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-09-18 | KBH@2004-01-02 | KBH | -0.10177 | 8.2% | -0.8368% | -5.1% |  |
| 2013-10-01 | TIBX@2004-01-02 | TIBX | 0.19518 | 3.8% | 0.7398% | 4.5% |  |
| 2013-09-24 | RHAT@2004-01-02 | RHT | -0.06210 | -11.7% | 0.7274% | 4.4% |  |
| 2013-09-18 | LEN@2004-01-02 | LEN | 0.10177 | 6.5% | 0.6651% | 4.0% |  |
| 2013-09-26 | TIBX@2004-01-02 | TIBX | 0.20913 | 2.6% | 0.5379% | 3.3% |  |
| 2013-09-20 | TIBX@2004-01-02 | TIBX | 0.20345 | 2.6% | 0.5358% | 3.2% |  |
| 2013-09-19 | CAG@2004-01-02 | CAG | 0.13370 | -4.0% | -0.5295% | -3.2% |  |
| 2013-09-19 | TIBX@2004-01-02 | TIBX | 0.19901 | 2.6% | 0.5258% | 3.2% |  |
| 2013-10-04 | KBH@2004-01-02 | KBH | -0.08883 | -5.8% | 0.5191% | 3.1% |  |
| 2013-09-24 | KBH@2004-01-02 | KBH | -0.11535 | 4.3% | -0.4945% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: 27% of the gross P&L (32% of the absolute contributions); top 10 names: 79%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 2.53% against 2.76%).
- Against the market: long side 0.67% a year (Sharpe 0.12), short side 2.08% (Sharpe 0.38; positive = its names lagged the market); long share 24%. Raw: long 6.11%, short -3.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 107% | 2.94% | 0.65 | 0.16 |
| mid | -11% | -0.30% | -0.07 | 0.19 |
| high | 4% | 0.11% | 0.03 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FDS@2004-01-02 | FDS | 0.656% | 23.8% | 59 |
| ZQK@2004-01-02 | ZQK | 0.604% | 21.9% | 3 |
| HOME@2016-08-04 | HOME | 0.490% | 17.8% | 37 |
| AMBA@2012-10-10 | AMBA | 0.473% | 17.1% | 191 |
| FRAN@2011-07-22 | FRAN | -0.420% | -15.2% | 62 |
| BURL@2013-10-02 | BURL | 0.400% | 14.5% | 117 |
| BLOX@2012-04-20 |  | -0.351% | -12.7% | 75 |
| KFY@2004-01-02 | KFY | 0.326% | 11.8% | 132 |
| METH@2004-01-09 | MEI | 0.314% | 11.4% | 130 |
| FIVE@2012-07-19 | FIVE | -0.311% | -11.3% | 107 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-03 | ZQK@2004-01-02 | ZQK | -0.13222 | -41.1% | 5.4351% | 19.7% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.06723 | -57.2% | 3.8435% | 14.0% |  |
| 2020-03-18 | AIR@2004-01-02 | AIR | 0.10234 | -33.8% | -3.4546% | -12.5% |  |
| 2020-03-18 | SCS@2004-01-02 | SCS | -0.14540 | -23.2% | 3.3682% | 12.2% |  |
| 2019-09-05 | REVG@2017-01-27 | REVG | -0.12050 | -24.3% | 2.9306% | 10.6% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | 0.07278 | 39.2% | 2.8558% | 10.4% |  |
| 2020-03-18 | WGO@2004-01-02 | WGO | -0.10234 | -27.6% | 2.8243% | 10.3% |  |
| 2016-06-08 | PAY@2005-04-29 | PAY | 0.11332 | -24.7% | -2.7939% | -10.1% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | 0.05201 | -50.7% | -2.6373% | -9.6% |  |
| 2019-08-30 | AMBA@2012-10-10 | AMBA | 0.14557 | 17.9% | 2.6121% | 9.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.21 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **23,130**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
