# r2_fl73_surprisal_warning_score__z_hard_hl63

FL73 surprisal warning score: minus the sum over the firm's warning events (post hoc hard set: 8-K items 4.02, 4.01, 3.01; NT 10-K/10-Q; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 63 sessions; z transform (the weights size the bets).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.17** |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.18 / 1.18 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.12 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -78% / 28% / -17% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.49 |
| IC t-stat (Newey-West, 10 lags) | -1.64 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.78 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.80 |
| Sharpe, net, traded one session later | 0.75 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 1.71% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 1.94% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.17 | 0.93 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.17 | 0.93 |
| residual Sharpe after momentum and reversal | 1.18 | 1.03 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.93 |
| rank IC x 100 | -0.24 | 0.22 |
| IC t-stat | -1.64 | 2.05 |
| P&L t-stat, gross, unsmoothed | 3.78 | 2.85 |
| Sharpe, gross, best-net half-life | 1.17 | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.80 | 0.67 |
| best-net half-life | 0 | 0 |
| style R² | 0.07 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.17 | **1.18** | 0.03 | -0.02 | 0.01 |
| unsmoothed (h0) | 1.17 | 1.18 | 0.03 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.08 | -0.08 | 0.04 | 0.01 | -0.14 | 0.06 | 0.03 | 0.02 | 0.02 | -0.02 | -0.05 | -0.06 | -0.03 | -0.04 | 0.07 | 0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.80 | 1.17 | 1.71% | 0.55% | 4.3% |
| 2 | 0.77 | 1.11 | 1.64% | 0.46% | 3.6% |
| 5 | 0.75 | 1.06 | 1.57% | 0.41% | 3.3% |
| 10 | 0.72 | 1.02 | 1.49% | 0.37% | 3.0% |
| 20 | 0.64 | 0.94 | 1.29% | 0.34% | 2.7% |
| 40 | 0.52 | 0.81 | 0.99% | 0.31% | 2.5% |
| 60 | 0.45 | 0.75 | 0.84% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.26 | -0.27 | -0.29 | -0.28 | -0.26 | -0.27 | -0.22 | -0.22 | -0.22 | -0.24 | -0.25 | -0.25 | -0.23 | -0.22 | -0.19 | -0.20 | -0.21 | -0.19 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.39 | 0.90 | 0.45 | 0.90 | 0.45 | 0.90 | 0.45 |
| 2013 | -0.13 | 1.71 | 1.21 | 1.71 | 1.21 | 1.71 | 1.21 |
| 2014 | -0.78 | 1.41 | 0.96 | 1.41 | 0.96 | 1.41 | 0.96 |
| 2015 | -0.21 | 0.62 | 0.23 | 0.62 | 0.23 | 0.62 | 0.23 |
| 2016 | 0.56 | 1.32 | 0.96 | 1.32 | 0.96 | 1.32 | 0.96 |
| 2017 | -0.28 | 2.33 | 1.93 | 2.33 | 1.93 | 2.33 | 1.93 |
| 2018 | 0.49 | 2.93 | 2.50 | 2.93 | 2.50 | 2.93 | 2.50 |
| 2019 | -0.22 | 1.81 | 1.38 | 1.81 | 1.38 | 1.81 | 1.38 |
| 2020 | -0.10 | 0.84 | 0.53 | 0.84 | 0.53 | 0.84 | 0.53 |
| 2021 | -1.32 | -0.48 | -0.75 | -0.48 | -0.75 | -0.48 | -0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.17

- Top 1% of name-days: -78% of the gross P&L (28% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 2.31% against 2.51%).
- Against the market: long side 0.15% a year (Sharpe 0.13), short side 1.94% (Sharpe 0.81; positive = its names lagged the market); long share 7%. Raw: long 8.04%, short -5.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 1.56% | 1.05 | 0.42 |
| mid | 18% | 0.46% | 0.34 | 0.33 |
| high | 20% | 0.49% | 0.45 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.134% | -5.3% | 1340 |
| BE@2018-07-25 | BE | -0.124% | -4.9% | 547 |
| APPY@2007-08-28 | RIOT | 0.119% | 4.7% | 439 |
| TSLA@2010-06-29 | TSLA | -0.111% | -4.4% | 2517 |
| WTW@2004-01-02 | WW | 0.105% | 4.2% | 2411 |
| ERI@2014-09-22 | CZR | -0.092% | -3.7% | 1177 |
| DY@2004-01-02 | DY | -0.090% | -3.6% | 2517 |
| CVM@2004-01-02 | CVM | -0.084% | -3.4% | 588 |
| SUPN@2012-05-01 | SUPN | -0.084% | -3.3% | 1638 |
| XON@2013-08-08 |  | 0.081% | 3.2% | 1343 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00629 | 72.5% | -0.4565% | -1.8% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00417 | 108.3% | -0.4517% | -1.8% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00610 | -73.9% | 0.4509% | 1.8% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00644 | 64.9% | -0.4179% | -1.7% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00585 | 70.5% | -0.4123% | -1.6% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00534 | 76.2% | -0.4067% | -1.6% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00629 | -55.0% | 0.3462% | 1.4% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00510 | -62.3% | 0.3181% | 1.3% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | -0.00524 | 58.3% | -0.3055% | -1.2% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.00589 | -51.5% | 0.3029% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.25 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **63,779**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
