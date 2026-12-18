# r2_fl73_surprisal_warning_score__z_hard

FL73 surprisal warning score: minus the sum over the firm's warning events (post hoc hard set: 8-K items 4.02, 4.01, 3.01; NT 10-K/10-Q; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 126 sessions; z transform (the weights size the bets).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.04 / 1.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.98 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -99% / 23% / -19% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.43 |
| IC t-stat (Newey-West, 10 lags) | -1.42 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | 0.0030 / 2.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.29 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.66 |
| Sharpe, net, traded one session later | 0.61 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 1.20% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / 1.33% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.81 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 0.81 |
| residual Sharpe after momentum and reversal | 1.04 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.79 |
| rank IC x 100 | -0.19 | 0.29 |
| IC t-stat | -1.42 | 2.93 |
| P&L t-stat, gross, unsmoothed | 3.29 | 2.43 |
| Sharpe, gross, best-net half-life | 1.05 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 | 0.54 |
| best-net half-life | 0 | 0 |
| style R² | 0.07 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.05 | **1.04** | 0.04 | -0.02 | 0.01 |
| unsmoothed (h0) | 1.05 | 1.04 | 0.04 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.07 | -0.05 | 0.05 | -0.01 | -0.14 | 0.08 | 0.03 | 0.04 | 0.02 | -0.03 | -0.07 | -0.08 | -0.06 | -0.03 | 0.07 | 0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.66 | 1.05 | 1.20% | 0.44% | 3.5% |
| 2 | 0.63 | 0.98 | 1.13% | 0.38% | 3.0% |
| 5 | 0.60 | 0.94 | 1.07% | 0.35% | 2.8% |
| 10 | 0.57 | 0.89 | 1.01% | 0.32% | 2.6% |
| 20 | 0.50 | 0.82 | 0.87% | 0.30% | 2.4% |
| 40 | 0.39 | 0.71 | 0.65% | 0.28% | 2.3% |
| 60 | 0.32 | 0.64 | 0.52% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.21 | -0.22 | -0.23 | -0.22 | -0.21 | -0.21 | -0.18 | -0.18 | -0.18 | -0.20 | -0.21 | -0.21 | -0.20 | -0.20 | -0.17 | -0.18 | -0.19 | -0.18 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.52 | 0.40 | -0.08 | 0.40 | -0.08 | 0.40 | -0.08 |
| 2013 | -0.04 | 1.78 | 1.29 | 1.78 | 1.29 | 1.78 | 1.29 |
| 2014 | -0.70 | 0.95 | 0.53 | 0.95 | 0.53 | 0.95 | 0.53 |
| 2015 | -0.22 | 0.54 | 0.15 | 0.54 | 0.15 | 0.54 | 0.15 |
| 2016 | 0.64 | 1.32 | 0.96 | 1.32 | 0.96 | 1.32 | 0.96 |
| 2017 | -0.15 | 1.95 | 1.55 | 1.95 | 1.55 | 1.95 | 1.55 |
| 2018 | 0.57 | 3.35 | 2.93 | 3.35 | 2.93 | 3.35 | 2.93 |
| 2019 | -0.25 | 1.35 | 0.90 | 1.35 | 0.90 | 1.35 | 0.90 |
| 2020 | -0.06 | 0.59 | 0.27 | 0.59 | 0.27 | 0.59 | 0.27 |
| 2021 | -1.20 | -0.41 | -0.69 | -0.41 | -0.69 | -0.41 | -0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.05

- Top 1% of name-days: -99% of the gross P&L (23% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 1.70% against 1.89%).
- Against the market: long side 0.26% a year (Sharpe 0.24), short side 1.33% (Sharpe 0.66; positive = its names lagged the market); long share 16%. Raw: long 8.15%, short -6.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.09% | 0.86 | 0.42 |
| mid | 17% | 0.32% | 0.28 | 0.33 |
| high | 25% | 0.48% | 0.52 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.101% | -5.4% | 2517 |
| CWEI@2004-01-02 |  | -0.100% | -5.3% | 1340 |
| BE@2018-07-25 | BE | -0.088% | -4.6% | 547 |
| OCN@2004-01-02 | OCN | 0.080% | 4.2% | 1125 |
| PI@2016-07-21 | PI | -0.078% | -4.1% | 1113 |
| APPY@2007-08-28 | RIOT | 0.078% | 4.1% | 439 |
| ERI@2014-09-22 | CZR | -0.074% | -3.9% | 1177 |
| DY@2004-01-02 | DY | -0.073% | -3.9% | 2517 |
| HIBB@2004-01-02 | HIBB | -0.071% | -3.7% | 2517 |
| WTW@2004-01-02 | WW | 0.068% | 3.6% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00332 | 108.3% | -0.3601% | -1.9% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00444 | 70.5% | -0.3130% | -1.7% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00431 | 72.5% | -0.3129% | -1.7% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00394 | 76.2% | -0.2999% | -1.6% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00446 | 64.9% | -0.2896% | -1.5% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00378 | -73.9% | 0.2792% | 1.5% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00475 | -55.0% | 0.2614% | 1.4% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | -0.00436 | 58.3% | -0.2543% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00147 | 170.8% | -0.2506% | -1.3% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.00483 | -49.9% | 0.2410% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | -0.22 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **63,282**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
