# r2_fc31_cfo_resid_10q__hold2

r = SUR(cfo_q / assets[1]) minus its cross-sectional OLS fit on SUR(net_income_q / assets[1]), each session over names whose 10-Q became usable in the last 63 sessions; r held flat for the 10-Q's first 2 sessions (no decay); other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.94** |
| Sharpe, gross, unsmoothed | 1.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.93 / 1.93 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.95 / 1.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2% / 13% / 5% |
| rank IC (1 session ahead), mean | 0.0076 |
| IC information ratio, annualised | 5.77 |
| IC t-stat (Newey-West, 10 lags) | 6.46 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0280 / 7.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 22% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.94 | 1.89 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.94 | 1.89 |
| residual Sharpe after momentum and reversal | 1.93 | 1.90 |
| Sharpe, gross, returns clipped at ±30% | 1.95 | 1.91 |
| rank IC x 100 | 0.76 | 0.74 |
| IC t-stat | 6.46 | 6.49 |
| P&L t-stat, gross, unsmoothed | 4.89 | 4.94 |
| Sharpe, gross, best-net half-life | 0.61 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.94 | **1.93** | 0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.94 | 1.93 | 0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | 0.01 | 0.01 | -0.00 | -0.07 | 0.29 | 0.06 | 0.11 | 0.03 | -0.11 | -0.14 | -0.02 | -0.12 | 0.16 | 0.11 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 1.94 | -0.59% | 3.62% | 28.7% |
| 2 | -0.21 | 1.48 | -0.27% | 2.05% | 16.3% |
| 5 | -0.37 | 1.16 | -0.43% | 1.71% | 13.6% |
| 10 | -0.44 | 0.95 | -0.55% | 1.62% | 12.9% |
| 20 | -0.57 | 0.56 | -0.79% | 1.36% | 10.8% |
| 40 | 0.11 | 0.56 | 0.17% | 0.44% | 3.5% |
| 60 | 0.20 | 0.61 | 0.32% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.76 | 0.29 | 0.20 | 0.21 | 0.25 | 0.14 | 0.04 | 0.09 | 0.04 | 0.32 | 0.16 | 0.03 | 0.03 | -0.00 | 0.05 | 0.10 | 0.10 | 0.09 | 0.07 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 1.26 | -2.09 | 1.26 | -2.09 | 0.99 | 0.53 |
| 2013 | 0.44 | 2.55 | -0.14 | 2.55 | -0.14 | 1.16 | 0.59 |
| 2014 | 0.75 | 1.96 | -0.41 | 1.96 | -0.41 | 0.03 | -0.52 |
| 2015 | 0.67 | 3.25 | 0.91 | 3.25 | 0.91 | 2.19 | 1.75 |
| 2016 | 1.52 | 2.69 | 0.83 | 2.69 | 0.83 | -0.73 | -1.20 |
| 2017 | 1.95 | 3.93 | 1.86 | 3.93 | 1.86 | 0.78 | 0.40 |
| 2018 | 1.15 | 2.56 | -0.07 | 2.56 | -0.07 | 2.60 | 2.19 |
| 2019 | 0.36 | 1.10 | -1.65 | 1.10 | -1.65 | 0.15 | -0.23 |
| 2020 | 0.17 | 0.02 | -1.94 | 0.02 | -1.94 | -1.79 | -2.16 |
| 2021 | 0.39 | 0.42 | -1.59 | 0.42 | -1.59 | 1.57 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.94

- Top 1% of name-days: 2% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.95 (return a year 3.05% against 3.08%).
- Against the market: long side 1.97% a year (Sharpe 1.48), short side 1.11% (Sharpe 0.84; positive = its names lagged the market); long share 64%. Raw: long 2.50%, short 0.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 1.51% | 1.48 | 0.06 |
| mid | 23% | 0.69% | 0.73 | 0.07 |
| high | 29% | 0.88% | 0.98 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLSK@2020-01-24 | CLSK | -0.110% | -3.6% | 4 |
| OLG@2004-01-02 | BRS | 0.098% | 3.2% | 26 |
| MXIM@2004-01-02 | MXIM | 0.082% | 2.7% | 29 |
| ENTA@2013-03-21 | ENTA | 0.074% | 2.4% | 38 |
| VNDA@2006-04-12 | VNDA | -0.069% | -2.2% | 65 |
| VRSN@2004-01-02 | VRSN | 0.064% | 2.1% | 74 |
| DBD@2004-01-02 | DBD | 0.063% | 2.1% | 54 |
| MXL@2010-03-24 | MXL | 0.059% | 1.9% | 48 |
| FTK@2005-07-27 | FTK | -0.058% | -1.9% | 25 |
| ACXM@2004-01-02 | RAMP | -0.054% | -1.8% | 55 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-18 | CLSK@2020-01-24 | CLSK | -0.03688 | 25.9% | -0.9541% | -3.1% |  |
| 2015-10-28 | MXIM@2004-01-02 | MXIM | 0.07754 | 9.3% | 0.7179% | 2.3% |  |
| 2016-02-10 | OLG@2004-01-02 | BRS | -0.04060 | -14.2% | 0.5752% | 1.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00566 | 95.9% | -0.5428% | -1.8% |  |
| 2015-10-26 | ATHN@2007-09-20 | ATHN | -0.05387 | -8.3% | 0.4495% | 1.5% |  |
| 2014-05-15 | ONE@2010-06-17 | ONE | -0.01772 | -24.9% | 0.4405% | 1.4% |  |
| 2016-02-16 | VSAT@2004-01-02 | VSAT | -0.03126 | 11.8% | -0.3685% | -1.2% |  |
| 2014-04-29 | ORB@2004-01-02 | ORB | 0.02186 | 16.5% | 0.3612% | 1.2% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00478 | -75.5% | 0.3606% | 1.2% |  |
| 2015-02-03 | GY@2004-01-02 | GY | 0.08133 | 4.4% | 0.3599% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.12 | 0.53 | 0.64 |

## Trials

Trials in this window, every evaluation counted: **74,503**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
