# r2_fc31_cfo_resid_10q__frz_h5

__frz (residual taken on the 10-Q's first session and kept) at DECAY 5.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.01** |
| Sharpe, gross, unsmoothed | 2.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.98 / 1.98 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.06 / 2.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 23% / 19% |
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 4.35 |
| IC t-stat (Newey-West, 10 lags) | 8.11 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0230 / 8.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.96 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 2.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -6.69 |
| annual return, net of 5 bps | 0.91% |
| daily turnover | 35.4% |
| cost-model cost a year | 30.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.44% / 2.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.01 | 1.87 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.01 | 1.87 |
| residual Sharpe after momentum and reversal | 1.98 | 1.90 |
| Sharpe, gross, returns clipped at ±30% | 2.06 | 1.96 |
| rank IC x 100 | 0.60 | 0.60 |
| IC t-stat | 8.11 | 7.73 |
| P&L t-stat, gross, unsmoothed | 5.96 | 5.26 |
| Sharpe, gross, best-net half-life | 2.01 | 1.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.35 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.01 | **1.98** | 0.04 | 0.01 | 0.00 |
| unsmoothed (h0) | 2.01 | 1.98 | 0.04 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.10 | 0.03 | -0.01 | -0.02 | -0.05 | 0.05 | -0.03 | -0.01 | 0.06 | -0.04 | -0.05 | -0.06 | -0.04 | 0.08 | 0.03 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.34 | 2.01 | 0.91% | 4.46% | 35.4% |
| 2 | 0.30 | 1.51 | 0.70% | 2.68% | 21.3% |
| 5 | -0.22 | 1.11 | -0.32% | 1.77% | 14.0% |
| 10 | -0.48 | 0.74 | -0.63% | 1.39% | 11.1% |
| 20 | -0.01 | 0.67 | -0.01% | 0.63% | 5.0% |
| 40 | 0.04 | 0.55 | 0.05% | 0.47% | 3.7% |
| 60 | 0.05 | 0.51 | 0.07% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | 0.35 | 0.26 | 0.23 | 0.18 | 0.16 | 0.20 | 0.17 | 0.14 | 0.18 | 0.15 | 0.09 | 0.09 | 0.01 | 0.01 | -0.02 | 0.04 | 0.12 | 0.02 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 1.80 | -0.52 | 1.80 | -0.52 | 1.80 | -0.52 |
| 2013 | 0.67 | 3.08 | 0.43 | 3.08 | 0.43 | 3.08 | 0.43 |
| 2014 | 0.47 | 2.06 | -0.17 | 2.06 | -0.17 | 2.06 | -0.17 |
| 2015 | 0.64 | 2.91 | 0.89 | 2.91 | 0.89 | 2.91 | 0.89 |
| 2016 | 0.73 | 3.40 | 1.46 | 3.40 | 1.46 | 3.40 | 1.46 |
| 2017 | 1.31 | 3.15 | 1.06 | 3.15 | 1.06 | 3.15 | 1.06 |
| 2018 | 0.84 | 2.57 | 0.91 | 2.57 | 0.91 | 2.57 | 0.91 |
| 2019 | 0.48 | 1.43 | -0.40 | 1.43 | -0.40 | 1.43 | -0.40 |
| 2020 | 0.35 | 1.67 | 0.69 | 1.67 | 0.69 | 1.67 | 0.69 |
| 2021 | -0.07 | 0.40 | -1.18 | 0.40 | -1.18 | 0.40 | -1.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.01

- Top 1% of name-days: 39% of the gross P&L (23% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 2.06 (return a year 5.53% against 5.48%).
- Against the market: long side 3.44% a year (Sharpe 1.52), short side 2.03% (Sharpe 0.88; positive = its names lagged the market); long share 63%. Raw: long 4.45%, short 1.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 3.15% | 1.62 | 0.13 |
| mid | 27% | 1.49% | 0.81 | 0.13 |
| high | 15% | 0.84% | 0.56 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | 0.190% | 3.5% | 116 |
| ZIXI@2004-01-02 | ZIXI | 0.188% | 3.4% | 10 |
| CTRN@2005-05-18 | CTRN | 0.177% | 3.2% | 86 |
| KMRT@2004-01-02 | SHLD | 0.169% | 3.1% | 40 |
| DOMO@2018-06-29 | DOMO | 0.160% | 2.9% | 14 |
| LORL@2005-12-08 | LORL | 0.158% | 2.9% | 153 |
| FRAN@2011-07-22 | FRAN | -0.155% | -2.8% | 68 |
| JWN@2004-01-02 | JWN | 0.147% | 2.7% | 118 |
| LE@2014-04-07 | LE | -0.141% | -2.6% | 79 |
| NAV@2004-01-02 | NAV | 0.141% | 2.6% | 96 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | FLXN@2014-02-12 | FLXN | -0.04804 | -32.2% | 1.5486% | 2.8% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.03098 | 46.8% | -1.4509% | -2.7% |  |
| 2020-03-16 | AXSM@2015-11-19 | AXSM | 0.04216 | -29.9% | -1.2599% | -2.3% |  |
| 2020-03-18 | LORL@2005-12-08 | LORL | -0.04733 | -26.2% | 1.2402% | 2.3% |  |
| 2020-03-19 | HDS@2013-06-27 | HDS | -0.05114 | 23.6% | -1.2080% | -2.2% |  |
| 2020-03-18 | TRMR@2013-06-27 | TLRA | -0.04838 | -20.7% | 1.0010% | 1.8% |  |
| 2020-03-16 | LORL@2005-12-08 | LORL | -0.06238 | -15.5% | 0.9676% | 1.8% |  |
| 2020-12-14 | DOMO@2018-06-29 | DOMO | 0.04565 | 20.8% | 0.9512% | 1.7% |  |
| 2020-03-18 | STML@2013-01-29 | STML | 0.04592 | -19.6% | -0.8988% | -1.6% |  |
| 2020-03-19 | STML@2013-01-29 | STML | 0.03901 | 22.9% | 0.8924% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.94 | 0.49 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **74,811**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
