# r2_fc10_cash_vs_accrual_growth__ctrl_cfo_h2_n50

Control on the __h2_n50 book: the cash part SUR(cfo / A1) alone.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.96** |
| Sharpe, gross, unsmoothed | 1.96 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.96 / 1.96 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.98 / 1.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 14% / 7% |
| rank IC (1 session ahead), mean | 0.0309 |
| IC information ratio, annualised | 6.14 |
| IC t-stat (Newey-West, 10 lags) | 7.73 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0309 / 7.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 0.33% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.96 | 1.92 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.96 | 1.92 |
| residual Sharpe after momentum and reversal | 1.96 | 1.93 |
| Sharpe, gross, returns clipped at ±30% | 1.98 | 1.93 |
| rank IC x 100 | 3.09 | 2.98 |
| IC t-stat | 7.73 | 7.58 |
| P&L t-stat, gross, unsmoothed | 4.81 | 4.78 |
| Sharpe, gross, best-net half-life | 0.77 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.96 | **1.96** | 0.04 | -0.01 | 0.01 |
| unsmoothed (h0) | 1.96 | 1.96 | 0.04 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | 0.10 | 0.01 | -0.03 | -0.01 | 0.40 | 0.03 | 0.21 | 0.06 | -0.17 | -0.19 | -0.08 | -0.19 | 0.24 | 0.20 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 1.96 | -0.35% | 3.62% | 28.7% |
| 2 | -0.14 | 1.61 | -0.19% | 2.38% | 18.9% |
| 5 | 0.04 | 1.60 | 0.05% | 2.29% | 18.1% |
| 10 | -0.66 | 0.99 | -0.98% | 2.32% | 18.4% |
| 20 | -0.45 | 1.04 | -0.72% | 2.15% | 17.1% |
| 40 | 0.31 | 0.72 | 0.56% | 0.49% | 3.9% |
| 60 | 0.37 | 0.77 | 0.65% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 3.09 | 1.52 | 0.87 | 0.87 | 0.86 | 0.38 | 0.36 | 0.37 | 0.57 | 1.51 | 0.95 | 0.23 | 0.21 | 0.20 | 0.17 | 0.59 | 0.26 | 0.41 | -0.05 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.33 | 0.67 | -2.23 | 0.67 | -2.23 | 1.91 | 1.39 |
| 2013 | 2.51 | 2.46 | -0.20 | 2.46 | -0.20 | 0.75 | 0.20 |
| 2014 | 3.05 | 2.03 | -0.31 | 2.03 | -0.31 | 0.49 | -0.04 |
| 2015 | 4.47 | 3.78 | 1.50 | 3.78 | 1.50 | 2.97 | 2.57 |
| 2016 | 5.16 | 2.91 | 1.26 | 2.91 | 1.26 | -0.70 | -1.12 |
| 2017 | 6.93 | 4.29 | 2.40 | 4.29 | 2.40 | 1.12 | 0.74 |
| 2018 | 3.77 | 2.68 | 0.05 | 2.68 | 0.05 | 1.69 | 1.27 |
| 2019 | 1.17 | 0.77 | -1.88 | 0.77 | -1.88 | 0.45 | 0.08 |
| 2020 | 0.29 | -0.05 | -1.73 | -0.05 | -1.73 | -0.62 | -0.95 |
| 2021 | 1.79 | 0.50 | -1.39 | 0.50 | -1.39 | 0.58 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.96

- Top 1% of name-days: 10% of the gross P&L (14% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.98 (return a year 3.27% against 3.32%).
- Against the market: long side 2.18% a year (Sharpe 1.58), short side 1.14% (Sharpe 0.85; positive = its names lagged the market); long share 66%. Raw: long 2.71%, short 0.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 1.66% | 1.56 | 0.06 |
| mid | 21% | 0.71% | 0.73 | 0.07 |
| high | 29% | 0.95% | 1.09 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLSK@2020-01-24 | CLSK | -0.112% | -3.4% | 4 |
| OLG@2004-01-02 | BRS | 0.103% | 3.1% | 26 |
| ENTA@2013-03-21 | ENTA | 0.084% | 2.5% | 38 |
| VNDA@2006-04-12 | VNDA | -0.072% | -2.2% | 65 |
| BIIB@2004-01-02 | BIIB | 0.066% | 2.0% | 46 |
| DBD@2004-01-02 | DBD | 0.060% | 1.8% | 54 |
| MXL@2010-03-24 | MXL | 0.060% | 1.8% | 48 |
| VRSN@2004-01-02 | VRSN | 0.057% | 1.7% | 74 |
| OYOG@2004-01-02 | GEOS | 0.055% | 1.7% | 22 |
| LRW@2004-01-02 | TBI | -0.053% | -1.6% | 67 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-18 | CLSK@2020-01-24 | CLSK | -0.03783 | 25.9% | -0.9785% | -3.0% |  |
| 2016-02-10 | OLG@2004-01-02 | BRS | -0.04286 | -14.2% | 0.6073% | 1.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00568 | 95.9% | -0.5445% | -1.6% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00631 | 69.6% | 0.4392% | 1.3% |  |
| 2015-10-28 | MXIM@2004-01-02 | MXIM | 0.04676 | 9.3% | 0.4330% | 1.3% |  |
| 2016-02-16 | CRAY@2004-01-02 | CRAY | -0.02082 | 19.7% | -0.4092% | -1.2% |  |
| 2014-05-15 | ONE@2010-06-17 | ONE | -0.01569 | -24.9% | 0.3899% | 1.2% |  |
| 2019-10-28 | ASPS@2009-08-10 | ASPS | -0.05198 | -7.5% | 0.3886% | 1.2% |  |
| 2015-10-26 | ATHN@2007-09-20 | ATHN | -0.04634 | -8.3% | 0.3866% | 1.2% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00504 | -75.5% | 0.3805% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 5.42 | 2.54 | 2.52 |

## Trials

Trials in this window, every evaluation counted: **50,598**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
