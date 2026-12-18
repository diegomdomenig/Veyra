# r2_fl73_surprisal_warning_score__z_hard_hl42

FL73 surprisal warning score: minus the sum over the firm's warning events (post hoc hard set: 8-K items 4.02, 4.01, 3.01; NT 10-K/10-Q; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 42 sessions; z transform (the weights size the bets).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.22** |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.22 / 1.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.19 / 1.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -61% / 31% / -16% |
| rank IC (1 session ahead), mean | -0.0027 |
| IC information ratio, annualised | -0.54 |
| IC t-stat (Newey-West, 10 lags) | -1.79 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.93 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.85 |
| Sharpe, net, traded one session later | 0.80 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 2.05% |
| daily turnover | 5.0% |
| cost-model cost a year | 2.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / 2.33% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 1.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.22 | 1.00 |
| residual Sharpe after momentum and reversal | 1.22 | 1.09 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 1.01 |
| rank IC x 100 | -0.27 | 0.20 |
| IC t-stat | -1.79 | 1.75 |
| P&L t-stat, gross, unsmoothed | 3.93 | 3.08 |
| Sharpe, gross, best-net half-life | 1.22 | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.85 | 0.74 |
| best-net half-life | 0 | 0 |
| style R² | 0.07 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.22 | **1.22** | 0.03 | -0.02 | 0.00 |
| unsmoothed (h0) | 1.22 | 1.22 | 0.03 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.09 | -0.09 | 0.04 | 0.01 | -0.14 | 0.06 | 0.02 | 0.03 | 0.02 | -0.01 | -0.04 | -0.05 | -0.02 | -0.04 | 0.07 | 0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.85 | 1.22 | 2.05% | 0.63% | 5.0% |
| 2 | 0.83 | 1.15 | 1.98% | 0.52% | 4.1% |
| 5 | 0.82 | 1.12 | 1.92% | 0.46% | 3.7% |
| 10 | 0.81 | 1.10 | 1.86% | 0.41% | 3.3% |
| 20 | 0.75 | 1.02 | 1.65% | 0.37% | 2.9% |
| 40 | 0.61 | 0.89 | 1.28% | 0.33% | 2.6% |
| 60 | 0.54 | 0.83 | 1.09% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.27 | -0.30 | -0.32 | -0.33 | -0.32 | -0.30 | -0.31 | -0.26 | -0.25 | -0.25 | -0.27 | -0.28 | -0.28 | -0.25 | -0.24 | -0.20 | -0.22 | -0.23 | -0.21 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | 1.04 | 0.60 | 1.04 | 0.60 | 1.04 | 0.60 |
| 2013 | -0.19 | 1.77 | 1.27 | 1.77 | 1.27 | 1.77 | 1.27 |
| 2014 | -0.77 | 1.78 | 1.32 | 1.78 | 1.32 | 1.78 | 1.32 |
| 2015 | -0.22 | 0.67 | 0.27 | 0.67 | 0.27 | 0.67 | 0.27 |
| 2016 | 0.50 | 1.34 | 0.97 | 1.34 | 0.97 | 1.34 | 0.97 |
| 2017 | -0.35 | 2.37 | 1.97 | 2.37 | 1.97 | 2.37 | 1.97 |
| 2018 | 0.39 | 2.79 | 2.36 | 2.79 | 2.36 | 2.79 | 2.36 |
| 2019 | -0.25 | 2.28 | 1.85 | 2.28 | 1.85 | 2.28 | 1.85 |
| 2020 | -0.12 | 0.90 | 0.61 | 0.90 | 0.61 | 0.90 | 0.61 |
| 2021 | -1.39 | -0.73 | -0.98 | -0.73 | -0.98 | -0.73 | -0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.22

- Top 1% of name-days: -61% of the gross P&L (31% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 2.73% against 2.93%).
- Against the market: long side 0.07% a year (Sharpe 0.06), short side 2.33% (Sharpe 0.88; positive = its names lagged the market); long share 3%. Raw: long 7.96%, short -5.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 1.84% | 1.12 | 0.41 |
| mid | 21% | 0.61% | 0.40 | 0.33 |
| high | 16% | 0.47% | 0.38 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.165% | -5.6% | 547 |
| APPY@2007-08-28 | RIOT | 0.148% | 5.0% | 439 |
| CWEI@2004-01-02 |  | -0.144% | -4.9% | 1340 |
| WTW@2004-01-02 | WW | 0.121% | 4.1% | 2411 |
| CVM@2004-01-02 | CVM | -0.118% | -4.0% | 588 |
| TSLA@2010-06-29 | TSLA | -0.117% | -4.0% | 2517 |
| ERI@2014-09-22 | CZR | -0.099% | -3.4% | 1177 |
| SUPN@2012-05-01 | SUPN | -0.096% | -3.3% | 1638 |
| DY@2004-01-02 | DY | -0.095% | -3.3% | 2517 |
| XON@2013-08-08 |  | 0.095% | 3.2% | 1343 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00815 | 72.5% | -0.5911% | -2.0% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00530 | 108.3% | -0.5736% | -2.0% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00746 | -73.9% | 0.5512% | 1.9% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00828 | 64.9% | -0.5370% | -1.8% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00653 | 76.2% | -0.4976% | -1.7% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00695 | 70.5% | -0.4895% | -1.7% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00779 | -55.0% | 0.4285% | 1.5% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00642 | -62.3% | 0.4003% | 1.4% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.00752 | -49.9% | 0.3756% | 1.3% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | -0.00655 | -57.2% | 0.3750% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.26 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **64,864**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
