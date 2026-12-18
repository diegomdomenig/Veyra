# r2_fc10_cash_vs_accrual_growth__ctrl_acc_h2_n50

Control on the __h2_n50 book: the accrual level (__ctrl_acc).

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 15% / 15% |
| rank IC (1 session ahead), mean | 0.0065 |
| IC information ratio, annualised | 1.22 |
| IC t-stat (Newey-West, 10 lags) | 1.65 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0069 / 1.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.16 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.30 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / -0.41% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.68 |
| residual Sharpe after momentum and reversal | 0.71 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.70 |
| rank IC x 100 | 0.65 | 0.36 |
| IC t-stat | 1.65 | 0.88 |
| P&L t-stat, gross, unsmoothed | 2.16 | 2.00 |
| Sharpe, gross, best-net half-life | 0.19 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.07 |
| best-net half-life | 40 | 40 |
| style R² | 0.18 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.74 | **0.71** | 0.06 | -0.01 | 0.02 |
| unsmoothed (h0) | 0.74 | 0.71 | 0.06 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.04 | 0.21 | 0.02 | -0.05 | 0.13 | 0.19 | -0.02 | 0.08 | -0.00 | -0.24 | -0.23 | -0.29 | -0.20 | 0.22 | 0.18 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.30 | 0.74 | -2.36% | 3.64% | 28.9% |
| 2 | -1.01 | 0.58 | -1.56% | 2.39% | 18.9% |
| 5 | -1.19 | 0.28 | -1.93% | 2.29% | 18.2% |
| 10 | -1.20 | 0.21 | -2.10% | 2.32% | 18.4% |
| 20 | -0.71 | 0.57 | -1.33% | 2.16% | 17.1% |
| 40 | -0.17 | 0.19 | -0.31% | 0.40% | 3.1% |
| 60 | -0.18 | 0.17 | -0.32% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.65 | 0.76 | -0.27 | -0.05 | 0.13 | -0.16 | -0.54 | 0.05 | 0.23 | 0.37 | 0.69 | 0.10 | 0.44 | 0.11 | 0.29 | 0.20 | -0.17 | 0.32 | 0.09 | 0.73 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 0.40 | -1.91 | 0.40 | -1.91 | -1.33 | -1.75 |
| 2013 | -0.01 | 1.19 | -1.31 | 1.19 | -1.31 | -1.08 | -1.55 |
| 2014 | 2.41 | 2.28 | -0.12 | 2.28 | -0.12 | 0.08 | -0.31 |
| 2015 | 0.69 | 0.28 | -2.56 | 0.28 | -2.56 | 0.17 | -0.26 |
| 2016 | 2.20 | 2.49 | 0.77 | 2.49 | 0.77 | 0.15 | -0.21 |
| 2017 | 1.94 | 0.99 | -1.48 | 0.99 | -1.48 | 1.27 | 0.89 |
| 2018 | 0.49 | 0.66 | -1.37 | 0.66 | -1.37 | 1.72 | 1.39 |
| 2019 | 0.10 | 0.50 | -1.41 | 0.50 | -1.41 | -0.20 | -0.54 |
| 2020 | -1.21 | -0.84 | -2.15 | -0.84 | -2.15 | 0.51 | 0.23 |
| 2021 | -0.55 | 0.09 | -2.05 | 0.09 | -2.05 | 0.23 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.74

- Top 1% of name-days: 12% of the gross P&L (15% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.37% against 1.33%).
- Against the market: long side 1.20% a year (Sharpe 0.81), short side 0.14% (Sharpe 0.10; positive = its names lagged the market); long share 89%. Raw: long 1.73%, short -0.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.68% | 0.59 | 0.06 |
| mid | 40% | 0.54% | 0.48 | 0.07 |
| high | 8% | 0.11% | 0.10 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRAY@2004-01-02 | CRAY | 0.116% | 8.7% | 47 |
| VNDA@2006-04-12 | VNDA | -0.101% | -7.6% | 65 |
| CRBP@2015-04-16 | CRBP | 0.099% | 7.4% | 21 |
| CSRA@2015-11-30 | CSRA | -0.088% | -6.6% | 6 |
| KNDI@2008-03-18 | KNDI | 0.086% | 6.4% | 22 |
| MXIM@2004-01-02 | MXIM | 0.085% | 6.4% | 29 |
| REGN@2004-01-02 | REGN | 0.076% | 5.7% | 74 |
| LRW@2004-01-02 | TBI | -0.073% | -5.4% | 67 |
| TRIP@2011-12-21 | TRIP | -0.068% | -5.1% | 63 |
| DBD@2004-01-02 | DBD | 0.068% | 5.1% | 54 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-12 | CSRA@2015-11-30 | CSRA | -0.02877 | 31.1% | -0.8935% | -6.7% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.01617 | 51.3% | 0.8291% | 6.2% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00839 | 95.9% | -0.8045% | -6.0% |  |
| 2015-10-28 | MXIM@2004-01-02 | MXIM | 0.07037 | 9.3% | 0.6515% | 4.9% |  |
| 2012-10-31 | RVBD@2006-09-21 | RVBD | 0.03241 | -18.3% | -0.5947% | -4.5% |  |
| 2014-02-18 | CRAY@2004-01-02 | CRAY | -0.04333 | -13.6% | 0.5897% | 4.4% |  |
| 2021-02-12 | COHR@2004-01-02 | COHR | 0.04226 | 13.8% | 0.5811% | 4.4% |  |
| 2019-02-08 | ERTS@2004-01-02 | EA | -0.03469 | 16.1% | -0.5568% | -4.2% |  |
| 2012-03-05 | ANR@2005-02-15 | ANR | 0.08027 | -6.0% | -0.4844% | -3.6% |  |
| 2021-10-28 | MYOV@2016-10-27 | MYOV | 0.05764 | 7.8% | 0.4522% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 2.25 | 1.48 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **50,780**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
