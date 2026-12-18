# r2_ea2_surp_in_surprise__habit

EA2 main score on releases by firms whose usual surprise is large (own history of at least 4, |median / std| > 1): where the correction matters.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.07 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.01 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 505% / 15% / 500% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.45 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 1.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.17 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.77 |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | -1.24% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / -1.18% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | -0.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.05 | -0.07 |
| residual Sharpe after momentum and reversal | -0.07 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | -0.03 |
| rank IC x 100 | 0.07 | 0.07 |
| IC t-stat | 1.45 | 1.47 |
| P&L t-stat, gross, unsmoothed | -0.17 | -0.24 |
| Sharpe, gross, best-net half-life | -0.32 | -0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 | -0.59 |
| best-net half-life | 40 | 20 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.05 | **-0.07** | -0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | -0.05 | -0.07 | -0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | 0.03 | -0.04 | 0.01 | 0.03 | 0.01 | 0.04 | -0.11 | -0.02 | 0.02 | -0.02 | -0.00 | 0.03 | -0.02 | 0.02 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | -0.05 | -2.30% | 1.93% | 15.3% |
| 2 | -0.67 | -0.12 | -1.71% | 1.18% | 9.4% |
| 5 | -0.67 | -0.22 | -1.50% | 0.80% | 6.4% |
| 10 | -0.66 | -0.28 | -1.37% | 0.59% | 4.6% |
| 20 | -0.64 | -0.30 | -1.29% | 0.46% | 3.7% |
| 40 | -0.62 | -0.32 | -1.24% | 0.38% | 3.0% |
| 60 | -0.63 | -0.34 | -1.23% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.06 | 0.05 | 0.04 | 0.02 | -0.00 | 0.00 | 0.00 | 0.02 | 0.03 | 0.01 | -0.01 | -0.03 | -0.03 | -0.02 | -0.02 | -0.02 | -0.02 | -0.01 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.09 | 1.10 | 0.38 | 1.10 | 0.38 | 1.59 | 1.33 |
| 2014 | -0.10 | 0.44 | -0.39 | 0.44 | -0.39 | -1.14 | -1.50 |
| 2015 | 0.09 | 0.36 | -0.37 | 0.36 | -0.37 | 0.03 | -0.27 |
| 2016 | 0.22 | -1.64 | -2.29 | -1.64 | -2.29 | -1.09 | -1.40 |
| 2017 | 0.33 | 1.84 | 0.89 | 1.84 | 0.89 | 0.84 | 0.49 |
| 2018 | -0.05 | -0.21 | -1.14 | -0.21 | -1.14 | -1.19 | -1.53 |
| 2019 | -0.09 | -0.54 | -1.39 | -0.54 | -1.39 | -0.63 | -0.98 |
| 2020 | 0.15 | -0.07 | -0.69 | -0.07 | -0.69 | -0.02 | -0.32 |
| 2021 | 0.06 | -0.92 | -1.67 | -0.92 | -1.67 | -1.00 | -1.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.05

- Top 1% of name-days: 505% of the gross P&L (15% of the absolute contributions); top 10 names: 500%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.03% against -0.16%).
- Against the market: long side 0.75% a year (Sharpe 0.27), short side -0.93% (Sharpe -0.31; positive = its names lagged the market); long share -407%. Raw: long 6.73%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -441% | 0.70% | 0.36 | 0.22 |
| mid | 623% | -0.99% | -0.46 | 0.29 |
| high | -81% | 0.13% | 0.08 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMBA@2012-10-10 | AMBA | -0.357% | 223.6% | 1239 |
| IGTE@2004-01-02 | IGTE | 0.320% | -200.3% | 251 |
| PTCT@2013-06-20 | PTCT | -0.232% | 145.1% | 378 |
| CVT@2013-08-09 |  | -0.226% | 141.8% | 187 |
| LULU@2007-07-30 | LULU | -0.170% | 106.8% | 587 |
| WDAY@2012-10-12 | WDAY | 0.149% | -93.5% | 952 |
| AMKR@2004-01-02 | AMKR | -0.143% | 89.8% | 336 |
| ZFGN@2014-06-19 | ZFGN | -0.138% | 86.5% | 126 |
| MCFT@2015-07-17 | MCFT | -0.126% | 78.7% | 369 |
| MMYT@2010-08-12 | MMYT | 0.125% | -78.1% | 252 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.02978 | 65.4% | -1.9475% | 122.2% |  |
| 2015-10-12 | ZFGN@2014-06-19 | ZFGN | 0.03670 | -35.6% | -1.3068% | 82.0% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | -0.02976 | 43.2% | -1.2850% | 80.6% |  |
| 2014-07-17 | IGTE@2004-01-02 | IGTE | -0.21578 | -5.8% | 1.2409% | -77.8% |  |
| 2014-10-10 | AMBA@2012-10-10 | AMBA | -0.07292 | -13.0% | 0.9507% | -59.6% |  |
| 2014-01-10 | BV@2012-02-24 | BV | -0.06206 | -14.7% | 0.9103% | -57.1% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.01273 | -69.6% | 0.8856% | -55.5% |  |
| 2014-10-15 | AMBA@2012-10-10 | AMBA | -0.09786 | 8.2% | -0.8068% | 50.6% |  |
| 2016-01-12 | APOL@2004-01-02 | APOL | -0.04560 | 15.8% | -0.7219% | 45.3% |  |
| 2014-10-16 | OVTI@2004-01-02 | OVTI | 0.07782 | 7.9% | 0.6129% | -38.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.06 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **21,576**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
