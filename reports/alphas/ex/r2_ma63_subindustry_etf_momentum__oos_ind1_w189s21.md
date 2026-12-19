# r2_ma63_subindustry_etf_momentum__oos_ind1_w189s21

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: as __oos_ind1, spread sums over rows t-189 .. t-22 (9-1).

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.28** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.20 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.32 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -28% / 12% / 28% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.49 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / -0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 81% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.14 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.12 | -0.02 |
| residual Sharpe after momentum and reversal | 0.20 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.18 |
| rank IC x 100 | 0.04 | 0.15 |
| IC t-stat | 0.49 | 1.18 |
| P&L t-stat, gross, unsmoothed | -0.37 | -0.06 |
| Sharpe, gross, best-net half-life | 0.28 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.28 | **0.20** | 0.14 | -0.04 | 0.21 |
| unsmoothed (h0) | -0.12 | -0.28 | 0.13 | -0.01 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.10 | 0.01 | -0.01 | 0.03 | -0.05 | 0.41 | 0.11 | 0.10 | 0.06 | -0.18 | -0.21 | -0.14 | -0.14 | 0.10 | 0.21 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.44 | -0.12 | -2.08% | 1.66% | 13.2% |
| 2 | -0.73 | -0.02 | -1.05% | 0.77% | 6.1% |
| 5 | -0.54 | 0.01 | -0.78% | 0.55% | 4.3% |
| 10 | -0.42 | 0.05 | -0.61% | 0.43% | 3.4% |
| 20 | -0.30 | 0.12 | -0.43% | 0.35% | 2.8% |
| 40 | -0.17 | 0.22 | -0.24% | 0.30% | 2.4% |
| 60 | -0.09 | 0.28 | -0.13% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.05 | 0.06 | 0.09 | 0.10 | 0.08 | 0.10 | 0.12 | 0.10 | 0.08 | 0.07 | 0.07 | 0.05 | 0.05 | 0.06 | 0.07 | 0.05 | 0.04 | 0.06 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | -0.04 | -0.47 | -0.90 | -2.57 | -0.04 | -0.47 |
| 2013 | -0.37 | -0.06 | -0.58 | -1.05 | -2.58 | -0.06 | -0.58 |
| 2014 | -0.08 | 0.54 | 0.07 | -0.97 | -3.05 | 0.54 | 0.07 |
| 2015 | 0.65 | 1.39 | 1.12 | 1.76 | 0.71 | 1.39 | 1.12 |
| 2016 | -0.26 | -0.87 | -1.21 | -2.35 | -3.82 | -0.87 | -1.21 |
| 2017 | 0.29 | 1.14 | 0.64 | 1.22 | -0.58 | 1.14 | 0.64 |
| 2018 | -0.02 | 0.07 | -0.33 | -0.23 | -1.61 | 0.07 | -0.33 |
| 2019 | 0.17 | 0.12 | -0.30 | 0.31 | -1.15 | 0.12 | -0.30 |
| 2020 | 0.26 | 0.45 | 0.10 | 0.16 | -0.75 | 0.45 | 0.10 |
| 2021 | -0.01 | 0.03 | -0.28 | 0.12 | -0.97 | 0.03 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.28

- Top 1% of name-days: -28% of the gross P&L (12% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.46% against 0.40%).
- Against the market: long side 0.57% a year (Sharpe 0.43), short side -0.17% (Sharpe -0.13; positive = its names lagged the market); long share 144%. Raw: long 8.44%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 110% | 0.44% | 0.50 | 0.28 |
| mid | 0% | 0.00% | 0.00 | 0.32 |
| high | -11% | -0.04% | -0.05 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MSTR@2004-01-02 | MSTR | 0.035% | 8.6% | 2517 |
| MANH@2004-01-02 | MANH | -0.030% | -7.4% | 2517 |
| WDC@2004-01-02 | WDC | 0.029% | 7.2% | 2517 |
| RUSHA@2004-01-02 | RUSHA | 0.028% | 7.0% | 2517 |
| FITB@2004-01-02 | FITB | 0.028% | 6.9% | 2517 |
| BANF@2004-01-05 | BANF | -0.027% | -6.7% | 442 |
| OTEX@2004-01-02 | OTEX | -0.027% | -6.7% | 2517 |
| OZRK@2004-01-02 | OZK | 0.026% | 6.6% | 2517 |
| HBAN@2004-01-02 | HBAN | 0.026% | 6.4% | 2517 |
| RCII@2004-01-02 | RCII | 0.025% | 6.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00159 | 87.7% | -0.1396% | -3.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00114 | 121.7% | 0.1393% | 3.5% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00138 | 80.4% | -0.1109% | -2.8% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00122 | 78.7% | -0.0962% | -2.4% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | -0.00151 | 62.4% | -0.0943% | -2.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00054 | 170.8% | -0.0927% | -2.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00074 | 124.5% | 0.0916% | 2.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00098 | 92.6% | -0.0910% | -2.3% |  |
| 2020-03-19 | PRFT@2004-01-02 | PRFT | -0.00234 | 37.9% | -0.0886% | -2.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00112 | 76.3% | 0.0852% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: 183% of the gross P&L (12% of the absolute contributions); top 10 names: 131%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.14% against -0.17%).
- Against the market: long side 0.34% a year (Sharpe 0.26), short side -0.53% (Sharpe -0.38; positive = its names lagged the market); long share -180%. Raw: long 8.21%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -32% | 0.05% | 0.06 | 0.29 |
| mid | 48% | -0.08% | -0.11 | 0.32 |
| high | 84% | -0.14% | -0.16 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HP@2004-01-02 | HP | -0.037% | 21.4% | 2517 |
| JAZZ@2007-06-01 | JAZZ | -0.033% | 19.3% | 2349 |
| PENN@2004-01-02 | PENN | 0.031% | -18.0% | 2517 |
| HAL@2004-01-02 | HAL | -0.029% | 17.2% | 2517 |
| OTEX@2004-01-02 | OTEX | -0.027% | 16.0% | 2517 |
| HBHC@2004-01-02 | HWC | -0.026% | 15.4% | 2517 |
| XHR@2015-02-04 | XHR | -0.026% | 15.3% | 984 |
| HXL@2004-01-02 | HXL | -0.026% | 15.2% | 2517 |
| NUAN@2004-01-02 | NUAN | -0.025% | 14.9% | 2517 |
| WGOV@2004-01-02 | WWD | -0.025% | 14.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00116 | 124.5% | 0.1443% | -8.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00073 | 170.8% | -0.1239% | 7.2% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.00251 | 47.9% | 0.1204% | -7.0% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00146 | 72.9% | 0.1063% | -6.2% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00111 | 92.6% | -0.1027% | 6.0% |  |
| 2021-06-21 | RAVN@2004-01-02 | RAVN | 0.00204 | 49.3% | 0.1004% | -5.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00078 | 121.7% | 0.0945% | -5.5% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00101 | 92.8% | -0.0932% | 5.5% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | 0.00156 | 58.6% | 0.0915% | -5.3% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | -0.00186 | -45.8% | 0.0855% | -5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.06 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **86,249**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
