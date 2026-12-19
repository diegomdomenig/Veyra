# r2_fc31_cfo_resid_10q__z_h5

__h5 with a winsorised z-score instead of rank.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.05** |
| Sharpe, gross, unsmoothed | 2.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.04 / 2.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.08 / 2.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 25% / 17% |
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 4.06 |
| IC t-stat (Newey-West, 10 lags) | 7.74 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0221 / 8.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.73 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 2.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -6.76 |
| annual return, net of 5 bps | 1.32% |
| daily turnover | 38.3% |
| cost-model cost a year | 34.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.97% / 2.28% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.05 | 1.90 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.05 | 1.90 |
| residual Sharpe after momentum and reversal | 2.04 | 1.94 |
| Sharpe, gross, returns clipped at ±30% | 2.08 | 1.98 |
| rank IC x 100 | 0.56 | 0.60 |
| IC t-stat | 7.74 | 8.20 |
| P&L t-stat, gross, unsmoothed | 5.73 | 5.27 |
| Sharpe, gross, best-net half-life | 2.05 | 1.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.44 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.05 | **2.04** | 0.05 | -0.01 | 0.01 |
| unsmoothed (h0) | 2.05 | 2.04 | 0.05 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.10 | 0.01 | 0.02 | -0.02 | -0.05 | 0.05 | -0.01 | -0.01 | 0.08 | -0.04 | -0.03 | -0.01 | -0.04 | 0.05 | 0.03 | 0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.44 | 2.05 | 1.32% | 4.83% | 38.3% |
| 2 | 0.28 | 1.40 | 0.74% | 2.81% | 22.3% |
| 5 | -0.06 | 1.16 | -0.10% | 1.84% | 14.6% |
| 10 | -0.19 | 0.92 | -0.28% | 1.45% | 11.5% |
| 20 | 0.25 | 0.86 | 0.36% | 0.64% | 5.1% |
| 40 | 0.24 | 0.70 | 0.38% | 0.46% | 3.7% |
| 60 | 0.23 | 0.65 | 0.38% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.31 | 0.27 | 0.20 | 0.14 | 0.18 | 0.23 | 0.20 | 0.14 | 0.23 | 0.15 | 0.10 | 0.09 | -0.04 | 0.01 | -0.05 | 0.02 | 0.14 | 0.02 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.79 | 2.22 | -0.21 | 2.22 | -0.21 | 2.22 | -0.21 |
| 2013 | 0.70 | 3.23 | 0.71 | 3.23 | 0.71 | 3.23 | 0.71 |
| 2014 | 0.29 | 2.17 | 0.01 | 2.17 | 0.01 | 2.17 | 0.01 |
| 2015 | 0.46 | 2.71 | 0.87 | 2.71 | 0.87 | 2.71 | 0.87 |
| 2016 | 0.80 | 3.08 | 1.39 | 3.08 | 1.39 | 3.08 | 1.39 |
| 2017 | 1.12 | 3.26 | 1.08 | 3.26 | 1.08 | 3.26 | 1.08 |
| 2018 | 0.72 | 3.07 | 1.41 | 3.07 | 1.41 | 3.07 | 1.41 |
| 2019 | 0.47 | 1.67 | 0.04 | 1.67 | 0.04 | 1.67 | 0.04 |
| 2020 | 0.11 | 1.53 | 0.49 | 1.53 | 0.49 | 1.53 | 0.49 |
| 2021 | 0.30 | 0.31 | -1.07 | 0.31 | -1.07 | 0.31 | -1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.05

- Top 1% of name-days: 39% of the gross P&L (25% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 2.08 (return a year 6.31% against 6.26%).
- Against the market: long side 3.97% a year (Sharpe 1.59), short side 2.28% (Sharpe 0.90; positive = its names lagged the market); long share 63%. Raw: long 4.98%, short 1.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 3.82% | 1.73 | 0.13 |
| mid | 20% | 1.26% | 0.67 | 0.13 |
| high | 19% | 1.18% | 0.69 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTRN@2005-05-18 | CTRN | 0.253% | 4.0% | 87 |
| DOMO@2018-06-29 | DOMO | 0.180% | 2.9% | 14 |
| FRAN@2011-07-22 | FRAN | -0.180% | -2.9% | 68 |
| NAV@2004-01-02 | NAV | 0.171% | 2.7% | 97 |
| ZIXI@2004-01-02 | ZIXI | 0.170% | 2.7% | 10 |
| LORL@2005-12-08 | LORL | 0.162% | 2.6% | 153 |
| KMRT@2004-01-02 | SHLD | 0.159% | 2.5% | 40 |
| LE@2014-04-07 | LE | -0.150% | -2.4% | 79 |
| DDS@2004-01-02 | DDS | 0.147% | 2.3% | 117 |
| SCMP@2007-08-02 | SCMP | 0.141% | 2.2% | 45 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | FLXN@2014-02-12 | FLXN | -0.05025 | -32.2% | 1.6200% | 2.6% |  |
| 2020-03-18 | STML@2013-01-29 | STML | 0.07567 | -19.6% | -1.4813% | -2.4% |  |
| 2020-03-19 | STML@2013-01-29 | STML | 0.06293 | 22.9% | 1.4395% | 2.3% |  |
| 2020-03-16 | AXSM@2015-11-19 | AXSM | 0.04200 | -29.9% | -1.2551% | -2.0% |  |
| 2020-03-16 | LORL@2005-12-08 | LORL | -0.07920 | -15.5% | 1.2284% | 2.0% |  |
| 2020-03-18 | LORL@2005-12-08 | LORL | -0.04636 | -26.2% | 1.2146% | 1.9% |  |
| 2020-12-14 | DOMO@2018-06-29 | DOMO | 0.05746 | 20.8% | 1.1972% | 1.9% |  |
| 2020-03-16 | CAKE@2004-01-02 | CAKE | -0.04215 | -28.1% | 1.1832% | 1.9% |  |
| 2020-03-18 | TROX@2012-06-18 | TROX | 0.06110 | -19.2% | -1.1745% | -1.9% |  |
| 2019-09-09 | MIK@2014-06-27 | MIK | 0.06883 | 16.5% | 1.1353% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.85 | 0.46 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **74,615**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
