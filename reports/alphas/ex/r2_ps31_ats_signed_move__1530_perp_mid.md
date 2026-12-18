# r2_ps31_ats_signed_move__1530_perp_mid

__1530_perp within PS14's middle third.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.61 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 11% / -9% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.79 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 3.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.04 |
| Sharpe, net, traded one session later | -1.25 |
| Sharpe, net of the cost model ($100M) | -2.45 |
| annual return, net of 5 bps | -1.73% |
| daily turnover | 9.1% |
| cost-model cost a year | 2.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / -0.39% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 0.56 |
| residual Sharpe after momentum and reversal | 0.49 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.58 |
| rank IC x 100 | 0.11 | 0.11 |
| IC t-stat | 2.79 | 2.76 |
| P&L t-stat, gross, unsmoothed | 1.90 | 1.82 |
| Sharpe, gross, best-net half-life | -0.24 | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.23 | -1.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.60 | **0.49** | 0.01 | 0.06 | 0.02 |
| unsmoothed (h0) | 0.60 | 0.49 | 0.01 | 0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.09 | 0.14 | -0.01 | 0.02 | 0.19 | 0.03 | -0.29 | 0.13 | 0.01 | -0.08 | -0.06 | -0.07 | -0.06 | 0.15 | 0.15 | -1.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.04 | 0.60 | -10.77% | 11.43% | 90.7% |
| 2 | -4.25 | 0.12 | -6.38% | 6.31% | 50.1% |
| 5 | -2.96 | 0.03 | -4.43% | 4.23% | 33.5% |
| 10 | -2.17 | 0.03 | -3.18% | 2.98% | 23.7% |
| 20 | -1.66 | -0.05 | -2.37% | 2.05% | 16.3% |
| 40 | -1.36 | -0.18 | -1.91% | 1.41% | 11.2% |
| 60 | -1.23 | -0.24 | -1.73% | 1.15% | 9.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.01 | -0.04 | 0.01 | -0.03 | 0.04 | -0.00 | 0.01 | 0.01 | 0.01 | 0.03 | 0.06 | 0.10 | 0.07 | 0.02 | -0.03 | -0.01 | 0.08 | 0.10 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 1.50 | -7.59 | 1.50 | -7.59 | 0.25 | -0.93 |
| 2013 | 0.16 | 0.59 | -7.92 | 0.59 | -7.92 | 1.30 | -0.04 |
| 2014 | 0.32 | 0.23 | -9.39 | 0.23 | -9.39 | -2.21 | -3.35 |
| 2015 | -0.17 | -0.92 | -9.56 | -0.92 | -9.56 | -0.78 | -1.91 |
| 2016 | -0.01 | 1.32 | -7.11 | 1.32 | -7.11 | 0.09 | -1.06 |
| 2017 | 0.23 | 1.69 | -7.02 | 1.69 | -7.02 | -0.38 | -1.81 |
| 2018 | 0.10 | 1.16 | -6.65 | 1.16 | -6.65 | -0.17 | -1.26 |
| 2019 | -0.05 | -0.66 | -8.67 | -0.66 | -8.67 | -0.60 | -1.68 |
| 2020 | 0.13 | 0.51 | -4.21 | 0.51 | -4.21 | 0.19 | -0.37 |
| 2021 | 0.18 | 0.83 | -7.03 | 0.83 | -7.03 | -0.41 | -1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.60

- Top 1% of name-days: 1% of the gross P&L (11% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 0.92% against 0.91%).
- Against the market: long side 0.25% a year (Sharpe 0.18), short side 0.66% (Sharpe 0.50; positive = its names lagged the market); long share 27%. Raw: long 8.13%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.62% | 0.52 | 0.36 |
| mid | 42% | 0.39% | 0.41 | 0.33 |
| high | -11% | -0.10% | -0.12 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CIR@2004-01-02 | CIR | -0.048% | -5.3% | 1445 |
| NANO@2004-01-02 | ONTO | 0.047% | 5.1% | 1041 |
| MINI@2004-01-02 |  | -0.047% | -5.1% | 1479 |
| CUBI@2013-05-16 | CUBI | 0.047% | 5.1% | 644 |
| VRTX@2004-01-02 | VRTX | -0.046% | -5.0% | 1304 |
| VDSI@2004-01-02 | OSPN | 0.045% | 5.0% | 1081 |
| RHI@2004-01-02 | RHI | 0.045% | 4.9% | 1748 |
| OTIC@2014-08-13 | OTIC | -0.045% | -4.9% | 203 |
| NSIT@2004-01-02 | NSIT | -0.042% | -4.7% | 1794 |
| ERF@2004-01-02 | ERF | -0.042% | -4.6% | 1578 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00387 | 80.4% | -0.3113% | -3.4% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00351 | -82.8% | -0.2907% | -3.2% | yes |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.00337 | -73.9% | -0.2489% | -2.7% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00289 | 83.4% | 0.2412% | 2.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00248 | -89.9% | 0.2230% | 2.4% | yes |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00299 | 65.4% | -0.1953% | -2.1% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00235 | 82.0% | 0.1923% | 2.1% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00222 | 84.2% | 0.1867% | 2.0% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00314 | -58.4% | -0.1834% | -2.0% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | 0.00391 | -44.6% | -0.1747% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.16 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **30,508**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
