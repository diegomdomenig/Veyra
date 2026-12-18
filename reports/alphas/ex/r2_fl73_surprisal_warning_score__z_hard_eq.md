# r2_fl73_surprisal_warning_score__z_hard_eq

FL73 surprisal warning score: minus the sum over the firm's warning events (post hoc hard set: 8-K items 4.02, 4.01, 3.01; NT 10-K/10-Q; known by 15:30, member on the known day, same kind within 5 sessions counted once) of 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; equal weights; half-life 126 sessions; z transform (the weights size the bets).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.07** |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.07 / 1.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -97% / 23% / -19% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.39 |
| IC t-stat (Newey-West, 10 lags) | -1.28 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | 0.0030 / 2.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.33 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.68 |
| Sharpe, net, traded one session later | 0.62 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 1.23% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / 1.32% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 0.82 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.07 | 0.82 |
| residual Sharpe after momentum and reversal | 1.07 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.81 |
| rank IC x 100 | -0.17 | 0.27 |
| IC t-stat | -1.28 | 2.75 |
| P&L t-stat, gross, unsmoothed | 3.33 | 2.46 |
| Sharpe, gross, best-net half-life | 1.07 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 | 0.54 |
| best-net half-life | 0 | 0 |
| style R² | 0.07 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.07 | **1.07** | 0.03 | -0.02 | 0.01 |
| unsmoothed (h0) | 1.07 | 1.07 | 0.03 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.07 | -0.04 | 0.05 | -0.01 | -0.14 | 0.08 | 0.04 | 0.04 | 0.01 | -0.02 | -0.07 | -0.08 | -0.06 | -0.03 | 0.07 | 0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.68 | 1.07 | 1.23% | 0.45% | 3.6% |
| 2 | 0.64 | 1.00 | 1.15% | 0.38% | 3.0% |
| 5 | 0.61 | 0.95 | 1.09% | 0.35% | 2.8% |
| 10 | 0.59 | 0.91 | 1.03% | 0.33% | 2.6% |
| 20 | 0.52 | 0.84 | 0.89% | 0.30% | 2.4% |
| 40 | 0.41 | 0.73 | 0.68% | 0.28% | 2.3% |
| 60 | 0.34 | 0.66 | 0.56% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.19 | -0.20 | -0.21 | -0.20 | -0.19 | -0.19 | -0.16 | -0.16 | -0.17 | -0.18 | -0.19 | -0.19 | -0.18 | -0.18 | -0.15 | -0.16 | -0.17 | -0.16 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.51 | 0.47 | -0.01 | 0.47 | -0.01 | 0.47 | -0.01 |
| 2013 | -0.04 | 1.69 | 1.18 | 1.69 | 1.18 | 1.69 | 1.18 |
| 2014 | -0.70 | 0.93 | 0.49 | 0.93 | 0.49 | 0.93 | 0.49 |
| 2015 | -0.17 | 0.58 | 0.18 | 0.58 | 0.18 | 0.58 | 0.18 |
| 2016 | 0.65 | 1.41 | 1.04 | 1.41 | 1.04 | 1.41 | 1.04 |
| 2017 | -0.13 | 2.12 | 1.71 | 2.12 | 1.71 | 2.12 | 1.71 |
| 2018 | 0.62 | 3.46 | 3.03 | 3.46 | 3.03 | 3.46 | 3.03 |
| 2019 | -0.23 | 1.30 | 0.86 | 1.30 | 0.86 | 1.30 | 0.86 |
| 2020 | -0.06 | 0.57 | 0.25 | 0.57 | 0.25 | 0.57 | 0.25 |
| 2021 | -1.15 | -0.46 | -0.75 | -0.46 | -0.75 | -0.46 | -0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.07

- Top 1% of name-days: -97% of the gross P&L (23% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 1.74% against 1.92%).
- Against the market: long side 0.29% a year (Sharpe 0.28), short side 1.32% (Sharpe 0.67; positive = its names lagged the market); long share 18%. Raw: long 8.17%, short -6.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 1.08% | 0.86 | 0.41 |
| mid | 18% | 0.35% | 0.30 | 0.33 |
| high | 26% | 0.50% | 0.54 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.098% | -5.1% | 1340 |
| TSLA@2010-06-29 | TSLA | -0.098% | -5.1% | 2517 |
| BE@2018-07-25 | BE | -0.087% | -4.5% | 547 |
| RUBI@2014-04-02 | MGNI | -0.082% | -4.2% | 944 |
| APPY@2007-08-28 | RIOT | 0.078% | 4.0% | 439 |
| PI@2016-07-21 | PI | -0.076% | -3.9% | 1113 |
| OCN@2004-01-02 | OCN | 0.075% | 3.9% | 1125 |
| ERI@2014-09-22 | CZR | -0.072% | -3.7% | 1177 |
| HIBB@2004-01-02 | HIBB | -0.072% | -3.7% | 2517 |
| WTW@2004-01-02 | WW | 0.070% | 3.7% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00336 | 108.3% | -0.3644% | -1.9% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00458 | -73.9% | 0.3383% | 1.8% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00433 | 72.5% | -0.3142% | -1.6% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00439 | 70.5% | -0.3096% | -1.6% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00387 | 76.2% | -0.2951% | -1.5% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00448 | 64.9% | -0.2908% | -1.5% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00469 | -55.0% | 0.2577% | 1.3% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | -0.00429 | 58.3% | -0.2497% | -1.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00212 | 114.4% | -0.2422% | -1.3% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00385 | -62.3% | 0.2401% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.20 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **63,709**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
