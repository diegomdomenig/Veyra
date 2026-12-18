# r2_fc10_cash_vs_accrual_growth__fcf_h5_n50

__fcf held 5 sessions from the 10-Q, on sessions where at least 50 names have one.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.67** |
| Sharpe, gross, unsmoothed | 1.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.58 / 1.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.82 / 1.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 22% / 13% |
| rank IC (1 session ahead), mean | 0.0222 |
| IC information ratio, annualised | 4.03 |
| IC t-stat (Newey-West, 10 lags) | 8.06 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0219 / 7.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.41 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.41% / -0.04% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 5% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.67 | 1.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.67 | 1.66 |
| residual Sharpe after momentum and reversal | 1.58 | 1.65 |
| Sharpe, gross, returns clipped at ±30% | 1.82 | 1.81 |
| rank IC x 100 | 2.22 | 2.24 |
| IC t-stat | 8.06 | 7.76 |
| P&L t-stat, gross, unsmoothed | 5.41 | 5.09 |
| Sharpe, gross, best-net half-life | 0.81 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.37 |
| best-net half-life | 40 | 40 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.67 | **1.58** | 0.02 | 0.08 | 0.01 |
| unsmoothed (h0) | 1.67 | 1.58 | 0.02 | 0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.06 | -0.04 | -0.02 | -0.00 | -0.06 | 0.09 | -0.04 | -0.01 | 0.02 | 0.00 | 0.01 | 0.02 | -0.01 | 0.07 | 0.04 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 1.67 | 0.43% | 4.10% | 32.5% |
| 2 | 0.06 | 1.39 | 0.17% | 3.51% | 27.9% |
| 5 | -0.14 | 1.16 | -0.36% | 3.25% | 25.8% |
| 10 | -0.47 | 0.80 | -1.10% | 2.76% | 21.9% |
| 20 | -0.68 | 0.37 | -1.38% | 1.88% | 14.9% |
| 40 | 0.39 | 0.81 | 0.66% | 0.47% | 3.7% |
| 60 | 0.21 | 0.60 | 0.38% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 2.22 | 1.55 | 1.19 | 0.75 | 0.90 | 0.99 | 0.67 | 0.23 | 0.42 | 0.03 | 0.15 | -0.04 | -0.04 | -0.09 | 0.01 | -0.01 | 0.02 | 0.38 | 0.17 | 0.72 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.59 | 2.44 | 0.13 | 2.44 | 0.13 | 2.11 | 1.61 |
| 2013 | 3.52 | 2.88 | 0.41 | 2.88 | 0.41 | -0.27 | -0.85 |
| 2014 | 2.14 | 2.32 | 0.24 | 2.32 | 0.24 | -0.13 | -0.64 |
| 2015 | 1.97 | 2.27 | 0.33 | 2.27 | 0.33 | 1.79 | 1.25 |
| 2016 | 2.18 | 3.27 | 1.39 | 3.27 | 1.39 | 1.29 | 0.84 |
| 2017 | 4.47 | 3.84 | 1.82 | 3.84 | 1.82 | 1.52 | 1.09 |
| 2018 | 2.52 | 1.81 | 0.35 | 1.81 | 0.35 | 1.73 | 1.33 |
| 2019 | 0.71 | 0.36 | -1.75 | 0.36 | -1.75 | 1.62 | 1.21 |
| 2020 | 1.27 | 1.08 | 0.24 | 1.08 | 0.24 | -2.13 | -2.49 |
| 2021 | 1.36 | 0.38 | -0.99 | 0.38 | -0.99 | 1.48 | 1.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.67

- Top 1% of name-days: 37% of the gross P&L (22% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.82 (return a year 4.81% against 4.63%).
- Against the market: long side 3.44% a year (Sharpe 1.53), short side 1.19% (Sharpe 0.51; positive = its names lagged the market); long share 74%. Raw: long 4.31%, short 0.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 2.83% | 1.49 | 0.12 |
| mid | 20% | 0.92% | 0.51 | 0.13 |
| high | 19% | 0.88% | 0.55 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LE@2014-04-07 | LE | -0.186% | -4.0% | 77 |
| AVM@2004-01-02 |  | -0.181% | -3.9% | 94 |
| ARNA@2004-01-02 | ARNA | 0.173% | 3.7% | 99 |
| DOMO@2018-06-29 | DOMO | 0.160% | 3.4% | 12 |
| CTRN@2005-05-18 | CTRN | 0.159% | 3.4% | 78 |
| CMTL@2004-01-02 | CMTL | 0.156% | 3.4% | 107 |
| NAV@2004-01-02 | NAV | 0.156% | 3.4% | 89 |
| COHU@2004-01-02 | COHU | 0.143% | 3.1% | 57 |
| DDS@2004-01-02 | DDS | 0.142% | 3.1% | 105 |
| AXSM@2015-11-19 | AXSM | -0.140% | -3.0% | 34 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | AXSM@2015-11-19 | AXSM | 0.06881 | -29.9% | -2.0564% | -4.4% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.04349 | 46.8% | -2.0369% | -4.4% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.02772 | 58.4% | -1.6187% | -3.5% |  |
| 2020-03-16 | REGI@2012-01-19 | REGI | -0.05639 | -26.6% | 1.4997% | 3.2% |  |
| 2018-03-20 | ARNA@2004-01-02 | ARNA | 0.04954 | 28.7% | 1.4209% | 3.1% |  |
| 2020-03-16 | COHU@2004-01-02 | COHU | -0.05926 | -19.7% | 1.1651% | 2.5% |  |
| 2020-03-18 | TROX@2012-06-18 | TROX | 0.05540 | -19.2% | -1.0651% | -2.3% |  |
| 2020-03-13 | CCRN@2004-01-02 | CCRN | -0.04455 | 22.7% | -1.0115% | -2.2% |  |
| 2020-12-14 | DOMO@2018-06-29 | DOMO | 0.04836 | 20.8% | 1.0077% | 2.2% |  |
| 2020-03-16 | FLXN@2014-02-12 | FLXN | -0.03100 | -32.2% | 0.9993% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 3.00 | 1.68 | 1.41 |

## Trials

Trials in this window, every evaluation counted: **49,534**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
