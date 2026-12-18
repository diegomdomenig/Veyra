# r2_sh4_svr_trend__s42_small

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (42, 168), traded in the less liquid half only (63-session dollar volume through t-1).

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.88 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -21% / 11% / 7% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.23 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 1.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 0.51% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 0.62 |
| residual Sharpe after momentum and reversal | 0.71 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.78 |
| rank IC x 100 | 0.06 | 0.07 |
| IC t-stat | 1.23 | 1.36 |
| P&L t-stat, gross, unsmoothed | 2.41 | 2.11 |
| Sharpe, gross, best-net half-life | 0.65 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.70 | **0.71** | -0.01 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.70 | 0.71 | -0.01 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.09 | 0.01 | 0.04 | -0.00 | 0.03 | -0.03 | -0.03 | -0.07 | 0.09 | -0.05 | -0.03 | -0.06 | -0.02 | 0.01 | 0.04 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.70 | -0.38% | 1.23% | 9.8% |
| 2 | -0.06 | 0.61 | -0.09% | 0.80% | 6.3% |
| 5 | -0.03 | 0.55 | -0.05% | 0.66% | 5.2% |
| 10 | -0.02 | 0.51 | -0.03% | 0.57% | 4.6% |
| 20 | 0.06 | 0.54 | 0.09% | 0.50% | 4.0% |
| 40 | 0.19 | 0.63 | 0.31% | 0.44% | 3.5% |
| 60 | 0.24 | 0.65 | 0.40% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.07 | 0.07 | 0.06 | 0.06 | 0.07 | 0.08 | 0.07 | 0.08 | 0.07 | 0.07 | 0.06 | 0.06 | 0.05 | 0.04 | 0.04 | 0.06 | 0.06 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 0.06 | -1.14 | 0.06 | -1.14 | 0.85 | 0.43 |
| 2013 | 0.16 | 0.37 | -0.87 | 0.37 | -0.87 | -1.55 | -2.03 |
| 2014 | 0.29 | 2.08 | 1.01 | 2.08 | 1.01 | 0.91 | 0.45 |
| 2015 | 0.01 | -0.76 | -1.81 | -0.76 | -1.81 | -1.22 | -1.66 |
| 2016 | 0.15 | 1.65 | 0.75 | 1.65 | 0.75 | 2.26 | 1.85 |
| 2017 | -0.13 | -0.31 | -1.27 | -0.31 | -1.27 | 0.11 | -0.32 |
| 2018 | -0.00 | 0.91 | -0.02 | 0.91 | -0.02 | 0.85 | 0.43 |
| 2019 | 0.18 | -0.01 | -0.87 | -0.01 | -0.87 | 0.85 | 0.43 |
| 2020 | -0.02 | 1.21 | 0.50 | 1.21 | 0.50 | 1.72 | 1.39 |
| 2021 | 0.10 | 1.41 | 0.57 | 1.41 | 0.57 | 0.83 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.70

- Top 1% of name-days: -21% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 1.31% against 1.10%).
- Against the market: long side 0.69% a year (Sharpe 0.38), short side 0.41% (Sharpe 0.22; positive = its names lagged the market); long share 63%. Raw: long 8.56%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.11% | -0.08 | 0.65 |
| mid | 109% | 1.20% | 1.27 | 0.35 |
| high | 1% | 0.01% | 0.24 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.069% | -6.3% | 1335 |
| OSTK@2004-01-02 | OSTK | 0.059% | 5.4% | 1304 |
| CMTL@2004-01-02 | CMTL | 0.053% | 4.8% | 2517 |
| FOSL@2004-01-02 | FOSL | -0.051% | -4.7% | 520 |
| SNTA@2007-02-06 | MDGL | -0.047% | -4.2% | 1129 |
| PLT@2004-01-02 | POLY | 0.047% | 4.2% | 2470 |
| HA@2004-01-02 | HA | 0.045% | 4.1% | 1546 |
| APYw@2018-04-27 |  | 0.044% | 4.0% | 281 |
| HEES@2006-01-31 | HEES | 0.042% | 3.8% | 2411 |
| ESPR@2013-06-26 | ESPR | -0.041% | -3.7% | 1204 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00188 | 193.5% | -0.3642% | -3.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00196 | 171.6% | -0.3368% | -3.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00167 | 172.2% | -0.2875% | -2.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00218 | 121.7% | -0.2657% | -2.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00167 | 145.0% | -0.2415% | -2.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00193 | 120.1% | -0.2316% | -2.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00176 | 130.0% | 0.2282% | 2.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00165 | 130.4% | -0.2152% | -2.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00193 | 110.5% | -0.2133% | -1.9% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00224 | 92.4% | -0.2074% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.22 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **61,280**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
