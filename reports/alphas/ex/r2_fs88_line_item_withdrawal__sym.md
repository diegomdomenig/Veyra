# r2_fs88_line_item_withdrawal__sym

Both legs: withdrawals negative (the main score) plus new lines positive.

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.34** |
| Sharpe, gross, unsmoothed | -0.50 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.29 / -0.51 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.43 / -0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 201% / 25% / 59% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.26 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -1.19% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.02% / 0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.34 | -0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.50 | -0.40 |
| residual Sharpe after momentum and reversal | -0.29 | -0.24 |
| Sharpe, gross, returns clipped at ±30% | -0.43 | -0.34 |
| rank IC x 100 | 0.18 | 0.05 |
| IC t-stat | 1.26 | 0.39 |
| P&L t-stat, gross, unsmoothed | -1.65 | -1.34 |
| Sharpe, gross, best-net half-life | -0.34 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 | -0.48 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.34 | **-0.29** | -0.01 | -0.03 | 0.00 |
| unsmoothed (h0) | -0.50 | -0.51 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | 0.03 | 0.01 | -0.04 | 0.04 | -0.03 | 0.08 | 0.01 | 0.03 | 0.02 | -0.02 | -0.06 | 0.01 | 0.06 | 0.02 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | -0.50 | -1.81% | 0.57% | 4.5% |
| 2 | -0.82 | -0.48 | -1.65% | 0.45% | 3.6% |
| 5 | -0.77 | -0.46 | -1.56% | 0.41% | 3.2% |
| 10 | -0.77 | -0.46 | -1.54% | 0.38% | 3.0% |
| 20 | -0.70 | -0.41 | -1.39% | 0.35% | 2.8% |
| 40 | -0.65 | -0.37 | -1.26% | 0.31% | 2.5% |
| 60 | -0.62 | -0.34 | -1.19% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.20 | 0.18 | 0.21 | 0.22 | 0.22 | 0.23 | 0.23 | 0.26 | 0.27 | 0.27 | 0.28 | 0.26 | 0.24 | 0.24 | 0.23 | 0.21 | 0.21 | 0.26 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.96 | 0.13 | -0.04 | -0.02 | -0.23 | 0.13 | -0.04 |
| 2013 | 0.15 | 1.02 | 0.83 | 0.67 | 0.36 | 1.02 | 0.83 |
| 2014 | 0.35 | -1.36 | -1.66 | -1.51 | -2.04 | -1.36 | -1.66 |
| 2015 | -0.23 | -1.29 | -1.63 | -1.32 | -1.79 | -1.29 | -1.63 |
| 2016 | -0.33 | -0.32 | -0.66 | 0.16 | -0.25 | -0.32 | -0.66 |
| 2017 | 0.35 | -0.72 | -1.04 | -0.71 | -1.15 | -0.72 | -1.04 |
| 2018 | 0.18 | -1.37 | -1.70 | -1.60 | -1.99 | -1.37 | -1.70 |
| 2019 | 0.77 | 0.95 | 0.65 | 1.05 | 0.60 | 0.95 | 0.65 |
| 2020 | 0.66 | -0.60 | -0.90 | -1.36 | -1.73 | -0.60 | -0.90 |
| 2021 | 0.21 | -0.73 | -1.01 | -0.23 | -0.66 | -0.73 | -1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.34

- Top 1% of name-days: 201% of the gross P&L (25% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe -0.43 (return a year -0.79% against -0.65%).
- Against the market: long side -1.02% a year (Sharpe -0.67), short side 0.38% (Sharpe 0.24; positive = its names lagged the market); long share 159%. Raw: long 6.63%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 116% | -0.76% | -0.64 | 0.27 |
| mid | -57% | 0.37% | 0.26 | 0.31 |
| high | 41% | -0.26% | -0.25 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNXLD@2010-12-10 | UNXL | 0.256% | -39.4% | 381 |
| YHOO@2004-01-02 | AABA | -0.176% | 27.1% | 1285 |
| GOOG@2004-08-19 | GOOG | -0.170% | 26.2% | 841 |
| ITT@2004-01-02 | ITT | -0.133% | 20.4% | 2375 |
| TSRO@2012-06-28 |  | 0.106% | -16.3% | 1407 |
| PTCT@2013-06-20 | PTCT | 0.103% | -15.8% | 1826 |
| SKS@2004-01-02 |  | -0.098% | 15.1% | 340 |
| SGMS@2004-01-02 | SGMS | -0.091% | 14.0% | 2375 |
| MRO@2004-01-02 | MRO | -0.090% | 13.9% | 2312 |
| ICUI@2004-01-02 | ICUI | -0.089% | 13.6% | 2375 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-05-17 | UNXLD@2010-12-10 | UNXL | -0.03303 | -26.0% | 0.8585% | -13.2% |  |
| 2013-05-31 | UNXLD@2010-12-10 | UNXL | -0.03134 | -23.1% | 0.7241% | -11.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00491 | 120.1% | 0.5899% | -9.1% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00581 | 84.4% | 0.4905% | -7.6% |  |
| 2013-07-08 | UNXLD@2010-12-10 | UNXL | -0.02975 | 16.1% | -0.4790% | 7.4% |  |
| 2012-08-03 | ITT@2004-01-02 | ITT | -0.04098 | 11.5% | -0.4711% | 7.3% |  |
| 2013-10-31 | CRR@2004-01-02 | CRR | -0.01645 | 28.3% | -0.4659% | 7.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00428 | 108.0% | 0.4624% | -7.1% |  |
| 2013-01-31 | CBT@2004-01-02 | CBT | -0.03555 | -12.9% | 0.4576% | -7.0% |  |
| 2012-11-13 | AKS@2004-01-02 | AKS | -0.02449 | -17.6% | 0.4306% | -6.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.50

- Top 1% of name-days: 64% of the gross P&L (30% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe -0.61 (return a year -1.16% against -1.01%).
- Against the market: long side -0.78% a year (Sharpe -0.44), short side -0.22% (Sharpe -0.14; positive = its names lagged the market); long share 78%. Raw: long 6.70%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 120% | -1.22% | -0.97 | 0.27 |
| mid | -45% | 0.45% | 0.31 | 0.31 |
| high | 25% | -0.25% | -0.22 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | 0.138% | -13.7% | 1826 |
| TSRO@2012-06-28 |  | 0.132% | -13.1% | 1407 |
| MRO@2004-01-02 | MRO | -0.132% | 13.0% | 2245 |
| UNXLD@2010-12-10 | UNXL | 0.122% | -12.1% | 381 |
| GOOG@2004-08-19 | GOOG | -0.120% | 11.8% | 774 |
| MLHR@2004-01-02 | MLKN | -0.101% | 10.0% | 2308 |
| CBT@2004-01-02 | CBT | -0.093% | 9.2% | 2308 |
| PBYI@2012-10-19 | PBYI | -0.085% | 8.4% | 1951 |
| PXD@2004-01-02 | PXD | -0.084% | 8.3% | 2308 |
| XEC@2004-01-02 |  | -0.078% | 7.7% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00372 | 171.6% | 0.6387% | -6.3% |  |
| 2013-05-17 | UNXLD@2010-12-10 | UNXL | -0.02364 | -26.0% | 0.6146% | -6.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00621 | 88.3% | 0.5486% | -5.4% |  |
| 2013-05-31 | UNXLD@2010-12-10 | UNXL | -0.02370 | -23.1% | 0.5475% | -5.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00611 | 83.0% | 0.5073% | -5.0% |  |
| 2014-02-18 | FRX@2004-01-02 | FRX | 0.01747 | 27.5% | 0.4808% | -4.8% |  |
| 2012-08-03 | ITT@2004-01-02 | ITT | -0.04108 | 11.5% | -0.4722% | 4.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00523 | -87.3% | 0.4568% | -4.5% | yes |
| 2013-09-05 | KDN@2004-01-02 | KDN | -0.01979 | 22.9% | -0.4522% | 4.5% |  |
| 2014-02-06 | AKAM@2004-01-02 | AKAM | -0.02154 | 20.6% | -0.4434% | 4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.16 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **49,632**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
