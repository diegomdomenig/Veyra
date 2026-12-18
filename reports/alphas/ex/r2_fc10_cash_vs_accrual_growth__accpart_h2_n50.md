# r2_fc10_cash_vs_accrual_growth__accpart_h2_n50

The accrual part -SUR((ni - cfo) / A1) alone, on the __h2_n50 book.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.33** |
| Sharpe, gross, unsmoothed | 1.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.36 / 1.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.38 / 1.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 13% / 15% |
| rank IC (1 session ahead), mean | 0.0171 |
| IC information ratio, annualised | 3.64 |
| IC t-stat (Newey-West, 10 lags) | 4.98 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0170 / 4.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.33 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.13 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.22% / 0.02% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.33 | 1.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.33 | 1.27 |
| residual Sharpe after momentum and reversal | 1.36 | 1.29 |
| Sharpe, gross, returns clipped at ±30% | 1.38 | 1.32 |
| rank IC x 100 | 1.71 | 1.69 |
| IC t-stat | 4.98 | 4.90 |
| P&L t-stat, gross, unsmoothed | 4.33 | 4.32 |
| Sharpe, gross, best-net half-life | 0.77 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.30 |
| best-net half-life | 40 | 40 |
| style R² | 0.07 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.33 | **1.36** | -0.02 | -0.00 | 0.00 |
| unsmoothed (h0) | 1.33 | 1.36 | -0.02 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.08 | -0.08 | 0.03 | -0.00 | -0.08 | -0.15 | 0.10 | -0.14 | -0.05 | 0.09 | 0.10 | 0.04 | 0.03 | -0.14 | 0.07 | 0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | 1.33 | -1.69% | 3.62% | 28.8% |
| 2 | -0.94 | 0.97 | -1.21% | 2.39% | 19.0% |
| 5 | -0.79 | 0.95 | -1.09% | 2.29% | 18.2% |
| 10 | -0.91 | 0.75 | -1.35% | 2.32% | 18.4% |
| 20 | -0.62 | 1.00 | -0.91% | 2.16% | 17.2% |
| 40 | 0.31 | 0.77 | 0.51% | 0.51% | 4.0% |
| 60 | 0.26 | 0.70 | 0.42% | 0.47% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.71 | 0.82 | 0.00 | -0.21 | 0.47 | -0.15 | -0.10 | -0.02 | 0.41 | 0.76 | 0.13 | -0.37 | -0.08 | 0.03 | 0.28 | 0.55 | -0.15 | 0.42 | -0.03 | 0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.05 | 0.27 | -2.63 | 0.27 | -2.63 | 0.53 | -0.01 |
| 2013 | 1.93 | 2.52 | -0.54 | 2.52 | -0.54 | 1.35 | 0.67 |
| 2014 | 0.62 | 1.04 | -2.03 | 1.04 | -2.03 | 0.63 | 0.05 |
| 2015 | 2.11 | 1.96 | -0.58 | 1.96 | -0.58 | 1.68 | 1.15 |
| 2016 | 2.04 | 1.27 | -0.70 | 1.27 | -0.70 | 2.00 | 1.51 |
| 2017 | 4.41 | 2.89 | 0.23 | 2.89 | 0.23 | 0.81 | 0.36 |
| 2018 | 2.61 | 2.00 | -0.64 | 2.00 | -0.64 | 1.14 | 0.62 |
| 2019 | 1.30 | 1.07 | -2.15 | 1.07 | -2.15 | 2.13 | 1.67 |
| 2020 | -0.39 | -0.12 | -1.75 | -0.12 | -1.75 | -1.93 | -2.26 |
| 2021 | 1.32 | 1.37 | -1.12 | 1.37 | -1.12 | 1.57 | 1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.33

- Top 1% of name-days: 5% of the gross P&L (13% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 1.38 (return a year 2.05% against 1.99%).
- Against the market: long side 1.49% a year (Sharpe 1.15), short side 0.50% (Sharpe 0.40; positive = its names lagged the market); long share 75%. Raw: long 2.02%, short -0.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 1.25% | 1.31 | 0.06 |
| mid | 22% | 0.44% | 0.47 | 0.07 |
| high | 15% | 0.30% | 0.31 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MXIM@2004-01-02 | MXIM | 0.097% | 4.9% | 29 |
| MGNX@2013-10-10 | MGNX | 0.072% | 3.6% | 50 |
| OLG@2004-01-02 | BRS | 0.069% | 3.5% | 26 |
| ENTA@2013-03-21 | ENTA | 0.062% | 3.1% | 38 |
| SM@2004-01-02 | SM | 0.060% | 3.0% | 69 |
| ACXM@2004-01-02 | RAMP | -0.060% | -3.0% | 55 |
| USTR@2004-01-02 | ESND | -0.058% | -2.9% | 35 |
| TCBI@2004-01-02 | TCBI | -0.058% | -2.9% | 24 |
| ONE@2010-06-17 | ONE | 0.055% | 2.8% | 6 |
| LRCX@2004-01-02 | LRCX | 0.054% | 2.7% | 35 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-28 | MXIM@2004-01-02 | MXIM | 0.08666 | 9.3% | 0.8023% | 4.0% |  |
| 2014-05-15 | ONE@2010-06-17 | ONE | -0.01952 | -24.9% | 0.4850% | 2.4% |  |
| 2020-04-30 | LRCX@2004-01-02 | LRCX | -0.05175 | -8.8% | 0.4567% | 2.3% |  |
| 2021-02-22 | SM@2004-01-02 | SM | 0.02453 | 18.4% | 0.4508% | 2.3% |  |
| 2016-02-22 | LPI@2011-12-15 | LPI | 0.03225 | 13.9% | 0.4484% | 2.3% |  |
| 2016-02-16 | VSAT@2004-01-02 | VSAT | -0.03477 | 11.8% | -0.4098% | -2.1% |  |
| 2020-10-29 | TWOU@2014-03-28 | TWOU | -0.05906 | 6.6% | -0.3902% | -2.0% |  |
| 2016-02-09 | RDEN@2004-01-02 | RDEN | -0.03803 | -9.9% | 0.3759% | 1.9% |  |
| 2019-02-08 | ERTS@2004-01-02 | EA | -0.02299 | 16.1% | -0.3691% | -1.9% |  |
| 2015-10-26 | ATHN@2007-09-20 | ATHN | -0.04120 | -8.3% | 0.3437% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 3.78 | 1.69 | 1.08 |

## Trials

Trials in this window, every evaluation counted: **50,668**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
