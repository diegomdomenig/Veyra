# r2_xs11_unfiled_news_move__allmoves_filed

Control: every non-earnings |z[k]| >= 1.5 move with an 8-K from k-2 through k+4, article or not; -z[k] held 10 from k+5.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.46 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.75 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 22% / 22% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.30 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -1.56 |
| annual return, net of 5 bps | -0.70% |
| daily turnover | 11.2% |
| cost-model cost a year | 3.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / 0.75% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.47 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.42 | 0.35 |
| residual Sharpe after momentum and reversal | 0.46 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.55 |
| rank IC x 100 | 0.08 | 0.10 |
| IC t-stat | 1.30 | 1.57 |
| P&L t-stat, gross, unsmoothed | 1.33 | 1.07 |
| Sharpe, gross, best-net half-life | 0.52 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.33 |
| best-net half-life | 10 | 10 |
| style R² | 0.20 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.63 | **0.46** | -0.05 | 0.16 | 0.10 |
| unsmoothed (h0) | 0.42 | 0.20 | 0.01 | 0.20 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.30 | 0.06 | -0.08 | 0.02 | 0.24 | -0.16 | -0.23 | -0.00 | -0.22 | 0.07 | 0.15 | 0.07 | 0.11 | 0.03 | 0.20 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.44 | 0.42 | -3.97% | 4.87% | 38.6% |
| 2 | -0.75 | 0.56 | -1.85% | 2.97% | 23.6% |
| 5 | -0.48 | 0.63 | -1.00% | 2.06% | 16.3% |
| 10 | -0.38 | 0.52 | -0.70% | 1.42% | 11.2% |
| 20 | -0.39 | 0.31 | -0.67% | 0.96% | 7.6% |
| 40 | -0.53 | 0.02 | -0.91% | 0.69% | 5.5% |
| 60 | -0.61 | -0.12 | -1.06% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.10 | 0.08 | 0.09 | 0.06 | 0.12 | 0.09 | 0.05 | 0.00 | 0.02 | 0.08 | 0.13 | 0.13 | 0.11 | 0.07 | 0.08 | 0.03 | 0.07 | 0.05 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.33 | -0.60 | -1.95 | -0.91 | -3.20 | -0.45 | -1.53 |
| 2013 | 0.12 | -0.78 | -2.46 | -1.63 | -4.34 | -0.60 | -2.00 |
| 2014 | 0.33 | 1.61 | 0.35 | 1.28 | -0.75 | 0.90 | -0.03 |
| 2015 | -0.17 | -0.17 | -1.33 | 0.34 | -1.74 | -0.58 | -1.50 |
| 2016 | 0.28 | 0.07 | -1.04 | -1.07 | -3.04 | 0.72 | -0.19 |
| 2017 | 0.34 | 0.47 | -0.78 | 1.59 | -0.59 | 0.47 | -0.50 |
| 2018 | -0.06 | -0.13 | -1.55 | 0.72 | -1.65 | -0.38 | -1.50 |
| 2019 | -0.13 | 0.39 | -0.68 | -0.86 | -2.64 | 0.26 | -0.64 |
| 2020 | -0.02 | 1.87 | 1.16 | 1.79 | 0.56 | 1.56 | 0.96 |
| 2021 | 0.40 | 2.03 | 1.00 | 1.38 | -0.17 | 2.04 | 1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.63

- Top 1% of name-days: 79% of the gross P&L (22% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.49% against 1.31%).
- Against the market: long side 0.23% a year (Sharpe 0.14), short side 1.09% (Sharpe 0.77; positive = its names lagged the market); long share 17%. Raw: long 8.07%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.07% | 0.06 | 0.31 |
| mid | 44% | 0.57% | 0.47 | 0.33 |
| high | 51% | 0.67% | 0.58 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZONA@2004-01-02 | RPRX | 0.096% | 7.4% | 674 |
| PCG@2004-01-02 | PCG | 0.085% | 6.5% | 2517 |
| MARA@2014-07-28 | MARA | 0.074% | 5.6% | 251 |
| ICPT@2012-10-11 | ICPT | -0.071% | -5.4% | 2014 |
| TGTX@2013-05-30 | TGTX | -0.064% | -4.9% | 1434 |
| CZR@2012-02-08 |  | 0.060% | 4.6% | 1827 |
| WFR@2004-01-02 | SUNE | -0.059% | -4.5% | 658 |
| ZGNX@2010-11-23 | ZGNX | 0.057% | 4.4% | 1573 |
| SPWRA@2008-09-30 | SPWR | 0.056% | 4.3% | 2268 |
| INSM@2004-01-02 | INSM | 0.051% | 3.9% | 2055 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00270 | 281.1% | -0.7580% | -5.8% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00492 | 84.4% | -0.4147% | -3.2% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00555 | 67.6% | -0.3751% | -2.9% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | 0.01171 | 31.8% | 0.3727% | 2.9% |  |
| 2016-01-07 | WFR@2004-01-02 | SUNE | 0.00913 | -39.4% | -0.3597% | -2.8% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | -0.00971 | 36.0% | -0.3498% | -2.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00386 | -89.9% | -0.3466% | -2.7% | yes |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00458 | 75.0% | -0.3432% | -2.6% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.00708 | -44.4% | -0.3146% | -2.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00312 | 92.6% | -0.2889% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: 65% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.42% against 1.15%).
- Against the market: long side 0.20% a year (Sharpe 0.09), short side 0.96% (Sharpe 0.48; positive = its names lagged the market); long share 17%. Raw: long 8.04%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | -0.23% | -0.14 | 0.31 |
| mid | 75% | 0.87% | 0.50 | 0.33 |
| high | 45% | 0.52% | 0.34 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZONA@2004-01-02 | RPRX | 0.122% | 10.6% | 189 |
| MARA@2014-07-28 | MARA | 0.093% | 8.1% | 94 |
| ZGNX@2010-11-23 | ZGNX | 0.092% | 8.0% | 477 |
| GME@2004-01-02 | GME | -0.088% | -7.6% | 311 |
| RLYP@2013-11-15 | RLYP | -0.088% | -7.6% | 88 |
| AXSM@2015-11-19 | AXSM | -0.086% | -7.5% | 246 |
| TERP@2014-07-18 |  | -0.082% | -7.2% | 389 |
| ESPR@2013-06-26 | ESPR | 0.077% | 6.7% | 443 |
| MNTA@2004-06-22 | MNTA | 0.073% | 6.4% | 450 |
| AERI@2013-10-25 | AERI | 0.072% | 6.2% | 626 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00429 | 281.1% | -1.2051% | -10.5% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00984 | 67.6% | -0.6654% | -5.8% |  |
| 2019-10-25 | PCG@2004-01-02 | PCG | 0.01688 | -30.6% | -0.5159% | -4.5% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | -0.00788 | -63.6% | 0.5016% | 4.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00285 | 172.2% | 0.4914% | 4.3% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00581 | 84.4% | -0.4899% | -4.3% |  |
| 2016-01-07 | WFR@2004-01-02 | SUNE | 0.01238 | -39.4% | -0.4874% | -4.2% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | 0.01316 | 35.7% | 0.4701% | 4.1% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.00949 | -49.5% | -0.4692% | -4.1% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | 0.01457 | 31.8% | 0.4639% | 4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.08 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **18,510**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
