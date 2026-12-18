# r2_sh3_svr_band_decomposition__slow_lvl

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; blend: the slow band plus the low-pass level E10 ⟂ K (SH1's level on this kernel), each in units of its cross-sectional standard deviation.

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.92 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.23 / 1.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 11% / -1% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.84 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.31 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.66 |
| Sharpe, net of the cost model ($100M) | 0.35 |
| annual return, net of 5 bps | 1.03% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.81% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 1.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.11 | 1.03 |
| residual Sharpe after momentum and reversal | 0.92 | 0.92 |
| Sharpe, gross, returns clipped at ±30% | 1.23 | 1.14 |
| rank IC x 100 | 0.06 | 0.12 |
| IC t-stat | 0.84 | 1.42 |
| P&L t-stat, gross, unsmoothed | 3.31 | 3.14 |
| Sharpe, gross, best-net half-life | 1.07 | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.69 | 0.63 |
| best-net half-life | 40 | 20 |
| style R² | 0.18 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.11 | **0.92** | 0.06 | 0.08 | 0.07 |
| unsmoothed (h0) | 1.11 | 0.92 | 0.06 | 0.08 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | -0.03 | -0.01 | 0.06 | -0.01 | 0.17 | -0.32 | 0.06 | 0.10 | -0.13 | 0.02 | 0.01 | 0.03 | 0.09 | 0.18 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 1.11 | 0.22% | 1.17% | 9.2% |
| 2 | 0.43 | 1.07 | 0.63% | 0.69% | 5.5% |
| 5 | 0.53 | 1.07 | 0.79% | 0.53% | 4.2% |
| 10 | 0.61 | 1.08 | 0.89% | 0.44% | 3.5% |
| 20 | 0.68 | 1.09 | 1.00% | 0.37% | 2.9% |
| 40 | 0.69 | 1.07 | 1.03% | 0.32% | 2.5% |
| 60 | 0.67 | 1.04 | 1.02% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.06 | 0.04 | 0.05 | 0.06 | 0.07 | 0.07 | 0.07 | 0.08 | 0.08 | 0.08 | 0.07 | 0.07 | 0.08 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 2.53 | 0.97 | 2.53 | 0.97 | 2.64 | 2.10 |
| 2013 | 0.11 | 0.76 | -0.95 | 0.76 | -0.95 | -0.08 | -0.68 |
| 2014 | 0.63 | 3.44 | 2.09 | 3.44 | 2.09 | 2.16 | 1.67 |
| 2015 | -0.10 | 0.39 | -0.92 | 0.39 | -0.92 | 0.30 | -0.24 |
| 2016 | 0.20 | 1.99 | 0.90 | 1.99 | 0.90 | 2.01 | 1.58 |
| 2017 | 0.10 | 2.69 | 1.51 | 2.69 | 1.51 | 2.58 | 2.14 |
| 2018 | -0.36 | 0.27 | -0.76 | 0.27 | -0.76 | 0.22 | -0.21 |
| 2019 | -0.04 | 1.02 | -0.08 | 1.02 | -0.08 | 1.82 | 1.34 |
| 2020 | -0.11 | -0.36 | -0.84 | -0.36 | -0.84 | -0.43 | -0.66 |
| 2021 | 0.07 | 1.79 | 0.92 | 1.79 | 0.92 | 2.24 | 1.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.11

- Top 1% of name-days: 11% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.23 (return a year 1.78% against 1.64%).
- Against the market: long side 0.97% a year (Sharpe 1.26), short side 0.66% (Sharpe 0.82; positive = its names lagged the market); long share 60%. Raw: long 8.86%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.41% | 0.44 | 0.34 |
| mid | 31% | 0.51% | 0.53 | 0.34 |
| high | 44% | 0.72% | 1.08 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.043% | -2.6% | 2517 |
| CLR@2007-05-15 | CLR | -0.036% | -2.2% | 2517 |
| HEES@2006-01-31 | HEES | 0.030% | 1.8% | 2411 |
| GME@2004-01-02 | GME | 0.027% | 1.6% | 2283 |
| IMMU@2004-01-02 |  | 0.026% | 1.6% | 920 |
| ZGNX@2010-11-23 | ZGNX | -0.025% | -1.5% | 1573 |
| SGMS@2004-01-02 | SGMS | -0.024% | -1.5% | 2517 |
| PAMT@2012-03-22 | HEAR | 0.024% | 1.5% | 881 |
| W@2014-10-02 | W | -0.023% | -1.4% | 1573 |
| IRTC@2016-10-20 | IRTC | 0.023% | 1.4% | 1047 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00103 | 193.5% | -0.1986% | -1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00064 | 281.1% | -0.1786% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00077 | 230.9% | 0.1775% | 1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00089 | 171.6% | -0.1519% | -0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00112 | 121.7% | -0.1360% | -0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00089 | 145.0% | -0.1289% | -0.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00107 | 110.5% | -0.1182% | -0.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00097 | 114.4% | 0.1113% | 0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00098 | 112.2% | -0.1098% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00036 | 295.4% | -0.1073% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.09 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **25,734**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
