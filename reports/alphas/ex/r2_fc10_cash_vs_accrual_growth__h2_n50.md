# r2_fc10_cash_vs_accrual_growth__h2_n50

The main score held 2 sessions from the 10-Q, on sessions where at least 50 names have one (no position otherwise).

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.75** |
| Sharpe, gross, unsmoothed | 1.75 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.75 / 1.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.78 / 1.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4% / 13% / 7% |
| rank IC (1 session ahead), mean | 0.0255 |
| IC information ratio, annualised | 5.44 |
| IC t-stat (Newey-West, 10 lags) | 7.51 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0254 / 7.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.01 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.69 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.18% / -0.02% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.75 | 1.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.75 | 1.69 |
| residual Sharpe after momentum and reversal | 1.75 | 1.70 |
| Sharpe, gross, returns clipped at ±30% | 1.78 | 1.72 |
| rank IC x 100 | 2.55 | 2.42 |
| IC t-stat | 7.51 | 7.03 |
| P&L t-stat, gross, unsmoothed | 5.01 | 5.01 |
| Sharpe, gross, best-net half-life | 0.72 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.17 |
| best-net half-life | 40 | 60 |
| style R² | 0.03 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.75 | **1.75** | 0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.75 | 1.75 | 0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.01 | 0.02 | 0.02 | -0.03 | -0.03 | 0.13 | 0.06 | 0.03 | -0.01 | -0.04 | -0.04 | -0.03 | -0.07 | 0.07 | 0.03 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | 1.75 | -1.03% | 3.62% | 28.7% |
| 2 | -0.51 | 1.40 | -0.65% | 2.39% | 18.9% |
| 5 | -0.43 | 1.26 | -0.61% | 2.29% | 18.2% |
| 10 | -0.89 | 0.84 | -1.27% | 2.32% | 18.4% |
| 20 | -0.56 | 1.02 | -0.84% | 2.16% | 17.1% |
| 40 | 0.26 | 0.72 | 0.42% | 0.50% | 4.0% |
| 60 | 0.25 | 0.70 | 0.40% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 2.55 | 1.10 | 0.45 | 0.31 | 0.55 | 0.07 | 0.05 | 0.17 | 0.50 | 1.08 | 0.66 | -0.07 | 0.09 | 0.05 | 0.28 | 0.51 | 0.02 | 0.24 | -0.12 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.30 | 0.66 | -2.46 | 0.66 | -2.46 | 1.48 | 0.93 |
| 2013 | 2.36 | 2.38 | -0.38 | 2.38 | -0.38 | 0.74 | 0.13 |
| 2014 | 1.89 | 1.75 | -1.32 | 1.75 | -1.32 | 0.54 | -0.02 |
| 2015 | 3.42 | 2.90 | 0.56 | 2.90 | 0.56 | 2.80 | 2.24 |
| 2016 | 3.46 | 1.79 | -0.05 | 1.79 | -0.05 | 0.14 | -0.37 |
| 2017 | 5.74 | 3.39 | 1.11 | 3.39 | 1.11 | 1.19 | 0.72 |
| 2018 | 3.37 | 2.32 | -0.46 | 2.32 | -0.46 | 1.08 | 0.58 |
| 2019 | 1.34 | 1.31 | -1.70 | 1.31 | -1.70 | 1.29 | 0.86 |
| 2020 | -0.02 | -0.15 | -1.98 | -0.15 | -1.98 | -2.12 | -2.50 |
| 2021 | 2.38 | 1.50 | -1.02 | 1.50 | -1.02 | 1.58 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.75

- Top 1% of name-days: -4% of the gross P&L (13% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.78 (return a year 2.67% against 2.65%).
- Against the market: long side 1.84% a year (Sharpe 1.39), short side 0.81% (Sharpe 0.64; positive = its names lagged the market); long share 70%. Raw: long 2.37%, short 0.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 1.50% | 1.49 | 0.06 |
| mid | 17% | 0.46% | 0.49 | 0.07 |
| high | 26% | 0.69% | 0.72 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MXIM@2004-01-02 | MXIM | 0.101% | 3.8% | 29 |
| OLG@2004-01-02 | BRS | 0.088% | 3.3% | 26 |
| ENTA@2013-03-21 | ENTA | 0.080% | 3.0% | 38 |
| VNDA@2006-04-12 | VNDA | -0.073% | -2.8% | 65 |
| FTK@2005-07-27 | FTK | -0.063% | -2.4% | 25 |
| ACXM@2004-01-02 | RAMP | -0.061% | -2.3% | 55 |
| BIIB@2004-01-02 | BIIB | 0.057% | 2.1% | 46 |
| DBD@2004-01-02 | DBD | 0.056% | 2.1% | 54 |
| CREE@2004-01-02 | WOLF | -0.056% | -2.1% | 26 |
| LRCX@2004-01-02 | LRCX | 0.055% | 2.1% | 35 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-28 | MXIM@2004-01-02 | MXIM | 0.09321 | 9.3% | 0.8630% | 3.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00589 | 95.9% | -0.5649% | -2.1% |  |
| 2016-02-22 | LPI@2011-12-15 | LPI | 0.03661 | 13.9% | 0.5090% | 1.9% |  |
| 2021-02-22 | SM@2004-01-02 | SM | 0.02741 | 18.4% | 0.5037% | 1.9% |  |
| 2014-05-15 | ONE@2010-06-17 | ONE | -0.01809 | -24.9% | 0.4495% | 1.7% |  |
| 2021-02-18 | CLSK@2020-01-24 | CLSK | -0.01706 | 25.9% | -0.4412% | -1.7% |  |
| 2016-02-16 | CRAY@2004-01-02 | CRAY | -0.02199 | 19.7% | -0.4322% | -1.6% |  |
| 2016-02-16 | VSAT@2004-01-02 | VSAT | -0.03538 | 11.8% | -0.4170% | -1.6% |  |
| 2012-10-31 | RVBD@2006-09-21 | RVBD | 0.02014 | -18.3% | -0.3694% | -1.4% |  |
| 2015-10-26 | ATHN@2007-09-20 | ATHN | -0.04390 | -8.3% | 0.3663% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 4.68 | 2.03 | 1.88 |

## Trials

Trials in this window, every evaluation counted: **49,296**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
