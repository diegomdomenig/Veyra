# r2_pa37_small_vs_large_twin__n3

PA37 with the residual summed over 3 sessions.

Family PX-A, catalogue idea PA37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.02** |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.06 / 1.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 12% / -7% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.70 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.64 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.62 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -2.49 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 17.7% |
| cost-model cost a year | 9.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.51% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 48% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.97 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.02 | 0.97 |
| residual Sharpe after momentum and reversal | 0.65 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 1.00 |
| rank IC x 100 | 0.09 | 0.06 |
| IC t-stat | 0.70 | 0.39 |
| P&L t-stat, gross, unsmoothed | 2.64 | 2.59 |
| Sharpe, gross, best-net half-life | 0.51 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.21 |
| best-net half-life | 20 | 20 |
| style R² | 0.48 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.02 | **0.65** | 0.01 | 0.60 | 0.64 |
| unsmoothed (h0) | 1.02 | 0.65 | 0.01 | 0.60 | 0.64 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.31 | 0.00 | -0.10 | 0.07 | 0.18 | -0.39 | -0.47 | -0.11 | -0.31 | 0.19 | 0.26 | 0.15 | 0.19 | -0.06 | 0.48 | -1.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.62 | 1.02 | -7.30% | 9.92% | 78.7% |
| 2 | -1.14 | 0.84 | -3.45% | 5.76% | 45.7% |
| 5 | -0.73 | 0.70 | -2.18% | 4.04% | 32.0% |
| 10 | -0.38 | 0.70 | -1.13% | 2.97% | 23.5% |
| 20 | -0.29 | 0.51 | -0.91% | 2.23% | 17.7% |
| 40 | -0.30 | 0.29 | -1.00% | 1.70% | 13.5% |
| 60 | -0.34 | 0.16 | -1.16% | 1.47% | 11.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | -0.07 | -0.23 | -0.31 | -0.25 | -0.05 | -0.23 | -0.20 | -0.13 | 0.06 | 0.30 | 0.18 | 0.04 | 0.01 | -0.04 | -0.01 | -0.01 | -0.01 | -0.15 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.00 | 4.60 | -1.52 | 4.60 | -1.52 | 1.71 | 0.60 |
| 2013 | -0.02 | 1.42 | -5.41 | 1.42 | -5.41 | -0.21 | -1.60 |
| 2014 | 0.04 | 0.39 | -4.61 | 0.39 | -4.61 | -0.26 | -1.15 |
| 2015 | 0.28 | 1.17 | -3.82 | 1.17 | -3.82 | -0.49 | -1.35 |
| 2016 | -0.37 | 0.07 | -5.28 | 0.07 | -5.28 | 0.92 | -0.08 |
| 2017 | 0.24 | 0.49 | -5.03 | 0.49 | -5.03 | 1.19 | 0.03 |
| 2018 | 0.38 | 2.23 | -3.21 | 2.23 | -3.21 | -0.01 | -1.04 |
| 2019 | -0.87 | -1.66 | -6.99 | -1.66 | -6.99 | 1.08 | 0.05 |
| 2020 | 0.58 | 1.85 | 0.21 | 1.85 | 0.21 | 0.31 | -0.09 |
| 2021 | -0.33 | 0.63 | -2.64 | 0.63 | -2.64 | 1.48 | 0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.02

- Top 1% of name-days: 60% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 2.88% against 2.86%).
- Against the market: long side 1.50% a year (Sharpe 0.72), short side 1.36% (Sharpe 0.60; positive = its names lagged the market); long share 52%. Raw: long 9.38%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 1.68% | 0.84 | 0.67 |
| mid | 41% | 1.18% | 0.86 | 0.33 |
| high | -0% | -0.00% | -0.04 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.064% | -2.3% | 280 |
| SSRI@2004-01-02 | SSRM | -0.052% | -1.8% | 2038 |
| HOLI@2008-08-01 | HOLI | 0.052% | 1.8% | 2360 |
| AMBC@2013-05-01 | AMBC | -0.051% | -1.8% | 1865 |
| BZH@2004-01-02 | BZH | 0.050% | 1.7% | 2054 |
| CTRN@2005-05-18 | CTRN | -0.046% | -1.6% | 2426 |
| INSP@2004-01-02 | BCOR | -0.045% | -1.6% | 2374 |
| RGNX@2015-09-17 | RGNX | 0.045% | 1.6% | 910 |
| SGMS@2004-01-02 | SGMS | -0.043% | -1.5% | 1684 |
| MXWL@2004-01-02 | MXWL | -0.042% | -1.5% | 835 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00151 | 281.1% | -0.4234% | -1.5% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | 0.00538 | 57.4% | 0.3088% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00145 | 193.5% | 0.2804% | 1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00220 | 121.7% | 0.2674% | 0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00173 | 145.0% | 0.2513% | 0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00137 | 171.6% | 0.2352% | 0.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00229 | 95.1% | -0.2179% | -0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00143 | 151.2% | 0.2157% | 0.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00189 | 109.7% | 0.2075% | 0.7% |  |
| 2020-03-30 | KRA@2009-12-17 | KRA | -0.00684 | 29.9% | -0.2043% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.15 | nan |

## Trials

Trials in this window, every evaluation counted: **80,250**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
