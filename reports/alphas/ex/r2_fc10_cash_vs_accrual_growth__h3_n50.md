# r2_fc10_cash_vs_accrual_growth__h3_n50

The main score held 3 sessions from the 10-Q, on sessions with at least 50 live names.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.75** |
| Sharpe, gross, unsmoothed | 1.75 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.76 / 1.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.78 / 1.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 17% / -1% |
| rank IC (1 session ahead), mean | 0.0200 |
| IC information ratio, annualised | 4.24 |
| IC t-stat (Newey-West, 10 lags) | 6.15 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0200 / 6.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.96 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 0.12% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 3% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.75 | 1.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.75 | 1.62 |
| residual Sharpe after momentum and reversal | 1.76 | 1.63 |
| Sharpe, gross, returns clipped at ±30% | 1.78 | 1.63 |
| rank IC x 100 | 2.00 | 1.97 |
| IC t-stat | 6.15 | 5.91 |
| P&L t-stat, gross, unsmoothed | 4.96 | 4.67 |
| Sharpe, gross, best-net half-life | 0.69 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.12 |
| best-net half-life | 40 | 40 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.75 | **1.76** | 0.02 | -0.02 | 0.01 |
| unsmoothed (h0) | 1.75 | 1.76 | 0.02 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | 0.02 | -0.01 | -0.03 | -0.05 | 0.15 | 0.03 | 0.04 | -0.00 | -0.04 | -0.05 | -0.02 | -0.05 | 0.10 | 0.04 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 1.75 | -0.76% | 3.62% | 28.7% |
| 2 | -0.54 | 0.70 | -1.22% | 2.72% | 21.6% |
| 5 | -0.62 | 0.52 | -1.48% | 2.61% | 20.7% |
| 10 | -0.61 | 0.63 | -1.37% | 2.60% | 20.6% |
| 20 | -0.53 | 0.86 | -0.92% | 2.17% | 17.3% |
| 40 | 0.24 | 0.69 | 0.39% | 0.50% | 3.9% |
| 60 | 0.21 | 0.65 | 0.33% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 2.00 | 0.51 | 0.74 | 0.37 | 0.43 | -0.16 | -0.21 | 0.36 | 0.82 | 0.62 | 0.31 | 0.06 | -0.18 | -0.06 | 0.31 | 0.35 | 0.22 | -0.14 | 0.03 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.27 | 1.19 | -1.64 | 1.19 | -1.64 | 1.64 | 1.10 |
| 2013 | 1.47 | 1.54 | -1.49 | 1.54 | -1.49 | 1.05 | 0.44 |
| 2014 | 0.69 | 1.57 | -1.29 | 1.57 | -1.29 | 0.34 | -0.21 |
| 2015 | 3.29 | 3.01 | 0.88 | 3.01 | 0.88 | 2.02 | 1.45 |
| 2016 | 2.65 | 2.47 | 0.87 | 2.47 | 0.87 | 0.42 | -0.09 |
| 2017 | 4.94 | 4.10 | 1.55 | 4.10 | 1.55 | 1.42 | 0.96 |
| 2018 | 3.30 | 2.21 | 0.34 | 2.21 | 0.34 | 1.36 | 0.87 |
| 2019 | 0.04 | 0.37 | -2.56 | 0.37 | -2.56 | 1.25 | 0.83 |
| 2020 | -0.46 | -0.16 | -1.81 | -0.16 | -1.81 | -2.13 | -2.49 |
| 2021 | 2.03 | 1.66 | -1.05 | 1.66 | -1.05 | 1.26 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.75

- Top 1% of name-days: 32% of the gross P&L (17% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.78 (return a year 2.95% against 2.93%).
- Against the market: long side 1.88% a year (Sharpe 1.20), short side 1.05% (Sharpe 0.65; positive = its names lagged the market); long share 64%. Raw: long 2.70%, short 0.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 2.15% | 1.69 | 0.08 |
| mid | 10% | 0.30% | 0.26 | 0.09 |
| high | 16% | 0.48% | 0.47 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMTX@2014-06-06 | AMTX | -0.136% | -4.7% | 6 |
| SCMP@2007-08-02 | SCMP | 0.116% | 4.0% | 25 |
| HRIw@2016-06-20 | HRI | -0.099% | -3.4% | 50 |
| ENTA@2013-03-21 | ENTA | 0.092% | 3.1% | 61 |
| ALLE@2013-12-02 | ALLE | 0.077% | 2.6% | 65 |
| CREE@2004-01-02 | WOLF | -0.076% | -2.6% | 50 |
| SLAB@2004-01-02 | SLAB | 0.071% | 2.4% | 105 |
| CROX@2006-02-08 | CROX | 0.069% | 2.3% | 87 |
| ACXM@2004-01-02 | RAMP | -0.068% | -2.3% | 87 |
| URGN@2017-05-04 | URGN | -0.067% | -2.3% | 2 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-18 | AMTX@2014-06-06 | AMTX | -0.06032 | 20.9% | -1.2633% | -4.3% |  |
| 2016-03-15 | SCMP@2007-08-02 | SCMP | -0.10695 | -9.2% | 0.9818% | 3.4% |  |
| 2020-04-29 | HRIw@2016-06-20 | HRI | -0.03818 | 18.9% | -0.7200% | -2.5% |  |
| 2020-04-29 | TCBI@2004-01-02 | TCBI | 0.05166 | 11.0% | 0.5659% | 1.9% |  |
| 2021-05-18 | PLUG@2004-01-02 | PLUG | 0.06251 | 8.3% | 0.5213% | 1.8% |  |
| 2021-05-18 | URGN@2017-05-04 | URGN | -0.04887 | 10.5% | -0.5144% | -1.8% |  |
| 2020-04-27 | CROX@2006-02-08 | CROX | 0.05557 | 9.3% | 0.5141% | 1.8% |  |
| 2017-03-13 | ATRA@2014-10-16 | ATRA | -0.05988 | 8.1% | -0.4848% | -1.7% |  |
| 2018-02-16 | VRNS@2014-02-28 | VRNS | 0.05700 | 8.4% | 0.4773% | 1.6% |  |
| 2015-10-28 | CAB@2004-06-25 | CAB | 0.02694 | 17.5% | 0.4708% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 3.48 | 1.49 | 1.72 |

## Trials

Trials in this window, every evaluation counted: **50,122**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
