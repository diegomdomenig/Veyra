# r2_fc10_cash_vs_accrual_growth__ctrl_cfo_fb_h2_n50

Control on the __fcf_h2_n50 book: the cash part alone, SUR(cfo_q / assets[1]).

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.91** |
| Sharpe, gross, unsmoothed | 1.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.91 / 1.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.93 / 1.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 13% / 8% |
| rank IC (1 session ahead), mean | 0.0315 |
| IC information ratio, annualised | 5.88 |
| IC t-stat (Newey-West, 10 lags) | 7.50 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0315 / 7.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.91 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.54% / 0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.91 | 1.90 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.91 | 1.90 |
| residual Sharpe after momentum and reversal | 1.91 | 1.91 |
| Sharpe, gross, returns clipped at ±30% | 1.93 | 1.92 |
| rank IC x 100 | 3.15 | 3.08 |
| IC t-stat | 7.50 | 7.14 |
| P&L t-stat, gross, unsmoothed | 4.91 | 4.90 |
| Sharpe, gross, best-net half-life | 0.85 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.37 |
| best-net half-life | 40 | 60 |
| style R² | 0.20 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.91 | **1.91** | 0.05 | -0.02 | 0.01 |
| unsmoothed (h0) | 1.91 | 1.91 | 0.05 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | 0.09 | 0.03 | -0.04 | 0.02 | 0.40 | 0.04 | 0.21 | 0.05 | -0.18 | -0.17 | -0.08 | -0.16 | 0.25 | 0.20 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 1.91 | -0.14% | 3.52% | 28.0% |
| 2 | 0.01 | 1.61 | 0.02% | 2.32% | 18.4% |
| 5 | 0.16 | 1.60 | 0.26% | 2.22% | 17.6% |
| 10 | -0.58 | 0.95 | -0.91% | 2.25% | 17.8% |
| 20 | -0.16 | 1.21 | -0.27% | 2.11% | 16.7% |
| 40 | 0.45 | 0.85 | 0.85% | 0.50% | 4.0% |
| 60 | 0.45 | 0.84 | 0.82% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 3.15 | 1.70 | 0.96 | 0.76 | 0.80 | 0.69 | 0.72 | 0.46 | 0.64 | 1.30 | 1.08 | 0.20 | 0.05 | 0.25 | 0.05 | 0.76 | 0.45 | 0.16 | -0.18 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.44 | 0.19 | -2.22 | 0.19 | -2.22 | 2.14 | 1.65 |
| 2013 | 2.96 | 2.25 | -0.06 | 2.25 | -0.06 | 0.80 | 0.27 |
| 2014 | 2.59 | 1.64 | -0.39 | 1.64 | -0.39 | 0.28 | -0.27 |
| 2015 | 4.21 | 3.22 | 1.21 | 3.22 | 1.21 | 3.26 | 2.82 |
| 2016 | 5.72 | 2.98 | 1.34 | 2.98 | 1.34 | -1.32 | -1.73 |
| 2017 | 6.87 | 4.39 | 2.58 | 4.39 | 2.58 | 0.97 | 0.59 |
| 2018 | 4.19 | 2.57 | 0.20 | 2.57 | 0.20 | 1.73 | 1.31 |
| 2019 | 0.94 | 1.03 | -1.46 | 1.03 | -1.46 | 0.57 | 0.23 |
| 2020 | 1.25 | 0.89 | -0.71 | 0.89 | -0.71 | -0.78 | -1.11 |
| 2021 | 0.96 | 0.05 | -1.59 | 0.05 | -1.59 | 1.71 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.91

- Top 1% of name-days: 15% of the gross P&L (13% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.93 (return a year 3.38% against 3.43%).
- Against the market: long side 2.02% a year (Sharpe 1.47), short side 1.41% (Sharpe 1.02; positive = its names lagged the market); long share 59%. Raw: long 2.40%, short 1.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 1.69% | 1.45 | 0.06 |
| mid | 21% | 0.72% | 0.69 | 0.07 |
| high | 30% | 1.03% | 1.11 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OLG@2004-01-02 | BRS | 0.115% | 3.4% | 26 |
| CLSK@2020-01-24 | CLSK | -0.114% | -3.3% | 4 |
| ENTA@2013-03-21 | ENTA | 0.091% | 2.7% | 38 |
| VNDA@2006-04-12 | VNDA | -0.079% | -2.3% | 56 |
| ONE@2010-06-17 | ONE | 0.068% | 2.0% | 6 |
| BIIB@2004-01-02 | BIIB | 0.065% | 1.9% | 42 |
| MXL@2010-03-24 | MXL | 0.060% | 1.7% | 47 |
| DO@2004-01-02 | DO | 0.058% | 1.7% | 59 |
| OYOG@2004-01-02 | GEOS | 0.058% | 1.7% | 22 |
| USTR@2004-01-02 | ESND | -0.058% | -1.7% | 35 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-18 | CLSK@2020-01-24 | CLSK | -0.03813 | 25.9% | -0.9862% | -2.9% |  |
| 2016-02-10 | OLG@2004-01-02 | BRS | -0.05085 | -14.2% | 0.7205% | 2.1% |  |
| 2014-05-15 | ONE@2010-06-17 | ONE | -0.02463 | -24.9% | 0.6122% | 1.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00607 | 95.9% | -0.5825% | -1.7% |  |
| 2015-10-26 | ATHN@2007-09-20 | ATHN | -0.06210 | -8.3% | 0.5181% | 1.5% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00736 | 69.6% | 0.5128% | 1.5% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | 0.00800 | 61.9% | 0.4958% | 1.4% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00626 | -75.5% | 0.4723% | 1.4% |  |
| 2019-10-28 | ASPS@2009-08-10 | ASPS | -0.05808 | -7.5% | 0.4342% | 1.3% |  |
| 2016-02-16 | CRAY@2004-01-02 | CRAY | -0.02150 | 19.7% | -0.4225% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 5.74 | 2.63 | 2.85 |

## Trials

Trials in this window, every evaluation counted: **51,256**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
