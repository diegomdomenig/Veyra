# r2_fc10_cash_vs_accrual_growth__fcf_h2_n50

__fcf (free cash flow) held 2 sessions from the 10-Q, on sessions with at least 50 live names.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.90** |
| Sharpe, gross, unsmoothed | 1.90 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.89 / 1.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.93 / 1.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3% / 13% / 7% |
| rank IC (1 session ahead), mean | 0.0285 |
| IC information ratio, annualised | 5.74 |
| IC t-stat (Newey-West, 10 lags) | 7.82 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0285 / 7.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.52 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.86% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.45% / 0.16% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.90 | 1.89 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.90 | 1.89 |
| residual Sharpe after momentum and reversal | 1.89 | 1.88 |
| Sharpe, gross, returns clipped at ±30% | 1.93 | 1.92 |
| rank IC x 100 | 2.85 | 2.86 |
| IC t-stat | 7.82 | 7.82 |
| P&L t-stat, gross, unsmoothed | 5.52 | 5.53 |
| Sharpe, gross, best-net half-life | 0.94 | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.53 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.90 | **1.89** | 0.01 | -0.00 | 0.00 |
| unsmoothed (h0) | 1.90 | 1.89 | 0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.04 | -0.00 | 0.01 | -0.00 | -0.01 | 0.06 | 0.07 | -0.01 | 0.00 | -0.02 | 0.02 | -0.01 | -0.02 | 0.04 | 0.02 | 0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 1.90 | -0.61% | 3.52% | 27.9% |
| 2 | -0.10 | 1.72 | -0.13% | 2.31% | 18.4% |
| 5 | -0.12 | 1.53 | -0.16% | 2.22% | 17.6% |
| 10 | -0.53 | 1.11 | -0.77% | 2.25% | 17.8% |
| 20 | -0.23 | 1.23 | -0.36% | 2.11% | 16.7% |
| 40 | 0.50 | 0.94 | 0.86% | 0.51% | 4.1% |
| 60 | 0.42 | 0.85 | 0.71% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 2.85 | 1.65 | 0.87 | 0.49 | 0.91 | 0.39 | 0.44 | 0.27 | 0.48 | 0.86 | 0.72 | -0.20 | -0.13 | -0.12 | 0.37 | 0.48 | 0.23 | 0.27 | -0.05 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.00 | 0.48 | -2.52 | 0.48 | -2.52 | 1.71 | 1.25 |
| 2013 | 3.86 | 3.11 | 0.32 | 3.11 | 0.32 | -0.22 | -0.80 |
| 2014 | 2.04 | 1.69 | -0.85 | 1.69 | -0.85 | 1.08 | 0.54 |
| 2015 | 3.12 | 2.58 | 0.23 | 2.58 | 0.23 | 2.62 | 2.04 |
| 2016 | 4.31 | 2.49 | 0.62 | 2.49 | 0.62 | 0.55 | 0.10 |
| 2017 | 6.51 | 4.35 | 2.31 | 4.35 | 2.31 | 1.52 | 1.05 |
| 2018 | 3.32 | 1.69 | -0.93 | 1.69 | -0.93 | 1.60 | 1.11 |
| 2019 | 1.34 | 1.57 | -1.03 | 1.57 | -1.03 | 1.24 | 0.84 |
| 2020 | 0.71 | 0.70 | -1.09 | 0.70 | -1.09 | -1.89 | -2.26 |
| 2021 | 1.23 | 0.51 | -1.62 | 0.51 | -1.62 | 2.24 | 1.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.90

- Top 1% of name-days: 3% of the gross P&L (13% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.93 (return a year 2.99% against 2.96%).
- Against the market: long side 1.61% a year (Sharpe 1.27), short side 1.36% (Sharpe 1.05; positive = its names lagged the market); long share 54%. Raw: long 1.98%, short 0.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 1.61% | 1.56 | 0.06 |
| mid | 20% | 0.61% | 0.61 | 0.07 |
| high | 25% | 0.75% | 0.80 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OLG@2004-01-02 | BRS | 0.104% | 3.5% | 26 |
| ENTA@2013-03-21 | ENTA | 0.089% | 3.0% | 38 |
| ONE@2010-06-17 | ONE | 0.073% | 2.5% | 6 |
| MGNX@2013-10-10 | MGNX | 0.068% | 2.3% | 50 |
| VNDA@2006-04-12 | VNDA | -0.066% | -2.2% | 56 |
| ACXM@2004-01-02 | RAMP | -0.064% | -2.2% | 55 |
| LRCX@2004-01-02 | LRCX | 0.059% | 2.0% | 34 |
| USTR@2004-01-02 | ESND | -0.058% | -2.0% | 35 |
| BIIB@2004-01-02 | BIIB | 0.057% | 1.9% | 42 |
| CDE@2004-01-02 | CDE | -0.054% | -1.8% | 36 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-05-15 | ONE@2010-06-17 | ONE | -0.02688 | -24.9% | 0.6681% | 2.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00500 | 95.9% | -0.4793% | -1.6% |  |
| 2016-02-16 | VSAT@2004-01-02 | VSAT | -0.03922 | 11.8% | -0.4622% | -1.6% |  |
| 2016-02-10 | OLG@2004-01-02 | BRS | -0.03186 | -14.2% | 0.4515% | 1.5% |  |
| 2020-04-30 | LRCX@2004-01-02 | LRCX | -0.04946 | -8.8% | 0.4365% | 1.5% |  |
| 2016-02-16 | CRAY@2004-01-02 | CRAY | -0.02197 | 19.7% | -0.4317% | -1.5% |  |
| 2012-10-31 | RVBD@2006-09-21 | RVBD | 0.02243 | -18.3% | -0.4114% | -1.4% |  |
| 2019-11-14 | RETA@2016-05-26 | RETA | -0.04545 | 8.5% | -0.3869% | -1.3% |  |
| 2020-04-30 | OMC@2004-01-02 | OMC | -0.05364 | -7.1% | 0.3785% | 1.3% |  |
| 2016-02-08 | CUB@2004-01-02 | CUB | -0.03760 | -9.3% | 0.3505% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 5.37 | 2.54 | 2.57 |

## Trials

Trials in this window, every evaluation counted: **50,332**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
