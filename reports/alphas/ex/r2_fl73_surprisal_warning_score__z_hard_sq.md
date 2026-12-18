# r2_fl73_surprisal_warning_score__z_hard_sq

FL73 surprisal warning score: minus the square of the sum over the firm's warning events (post hoc hard set: 8-K items 4.02, 4.01, 3.01; NT 10-K/10-Q; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 126 sessions; z transform (the weights size the bets) (convex).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.90 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -108% / 32% / -12% |
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.45 |
| IC t-stat (Newey-West, 10 lags) | -1.52 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.20 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.63 |
| Sharpe, net, traded one session later | 0.59 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 1.58% |
| daily turnover | 4.3% |
| cost-model cost a year | 2.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 1.84% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.76 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.95 | 0.76 |
| residual Sharpe after momentum and reversal | 0.91 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.75 |
| rank IC x 100 | -0.23 | 0.29 |
| IC t-stat | -1.52 | 2.53 |
| P&L t-stat, gross, unsmoothed | 3.20 | 2.40 |
| Sharpe, gross, best-net half-life | 0.95 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 | 0.53 |
| best-net half-life | 0 | 0 |
| style R² | 0.06 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.95 | **0.91** | 0.07 | -0.00 | 0.02 |
| unsmoothed (h0) | 0.95 | 0.91 | 0.07 | -0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.05 | -0.07 | 0.04 | 0.01 | -0.11 | 0.11 | 0.01 | 0.05 | 0.05 | -0.06 | -0.07 | -0.09 | -0.06 | 0.01 | 0.06 | 0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.63 | 0.95 | 1.58% | 0.55% | 4.3% |
| 2 | 0.61 | 0.89 | 1.52% | 0.44% | 3.5% |
| 5 | 0.60 | 0.86 | 1.47% | 0.40% | 3.2% |
| 10 | 0.58 | 0.83 | 1.41% | 0.37% | 2.9% |
| 20 | 0.53 | 0.77 | 1.26% | 0.34% | 2.7% |
| 40 | 0.44 | 0.69 | 1.01% | 0.31% | 2.5% |
| 60 | 0.39 | 0.64 | 0.86% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.24 | -0.25 | -0.25 | -0.24 | -0.22 | -0.22 | -0.20 | -0.20 | -0.20 | -0.21 | -0.22 | -0.23 | -0.21 | -0.20 | -0.16 | -0.18 | -0.18 | -0.17 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.45 | 0.49 | 0.08 | 0.49 | 0.08 | 0.49 | 0.08 |
| 2013 | -0.11 | 1.66 | 1.25 | 1.66 | 1.25 | 1.66 | 1.25 |
| 2014 | -0.67 | 1.45 | 1.08 | 1.45 | 1.08 | 1.45 | 1.08 |
| 2015 | -0.04 | 0.56 | 0.26 | 0.56 | 0.26 | 0.56 | 0.26 |
| 2016 | 0.41 | 0.46 | 0.16 | 0.46 | 0.16 | 0.46 | 0.16 |
| 2017 | -0.16 | 1.93 | 1.63 | 1.93 | 1.63 | 1.93 | 1.63 |
| 2018 | 0.30 | 2.72 | 2.40 | 2.72 | 2.40 | 2.72 | 2.40 |
| 2019 | -0.18 | 1.38 | 0.97 | 1.38 | 0.97 | 1.38 | 0.97 |
| 2020 | -0.00 | 0.67 | 0.38 | 0.67 | 0.38 | 0.67 | 0.38 |
| 2021 | -1.38 | -0.58 | -0.83 | -0.58 | -0.83 | -0.58 | -0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.95

- Top 1% of name-days: -108% of the gross P&L (32% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 2.17% against 2.38%).
- Against the market: long side 0.24% a year (Sharpe 0.19), short side 1.84% (Sharpe 0.67; positive = its names lagged the market); long share 11%. Raw: long 8.12%, short -5.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.44% | 0.81 | 0.43 |
| mid | 21% | 0.49% | 0.32 | 0.33 |
| high | 19% | 0.45% | 0.37 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.175% | -7.4% | 547 |
| TSLA@2010-06-29 | TSLA | -0.169% | -7.1% | 2517 |
| APPY@2007-08-28 | RIOT | 0.154% | 6.5% | 439 |
| SUPN@2012-05-01 | SUPN | -0.141% | -5.9% | 1638 |
| TWGP@2004-10-21 | TWGP | 0.140% | 5.9% | 462 |
| XON@2013-08-08 |  | 0.125% | 5.3% | 1343 |
| OCN@2004-01-02 | OCN | 0.119% | 5.0% | 1125 |
| BABY@2004-01-02 | NTUS | -0.116% | -4.9% | 2475 |
| HIBB@2004-01-02 | HIBB | -0.112% | -4.7% | 2517 |
| TERP@2014-07-18 |  | -0.111% | -4.7% | 1281 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-02-13 | MX@2011-03-11 | MX | -0.01223 | -49.9% | 0.6105% | 2.6% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00782 | 72.5% | -0.5673% | -2.4% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00860 | -62.3% | 0.5361% | 2.3% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | -0.00876 | 58.3% | -0.5103% | -2.1% |  |
| 2016-02-01 | IMA@2004-01-02 | ALR | -0.01103 | 45.5% | -0.5013% | -2.1% |  |
| 2018-07-17 | APPY@2007-08-28 | RIOT | -0.01237 | 37.6% | -0.4657% | -2.0% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.01129 | -41.2% | 0.4647% | 2.0% |  |
| 2018-07-02 | MDXG@2013-04-25 | MDXG | -0.01197 | -38.5% | 0.4607% | 1.9% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00687 | 64.9% | -0.4454% | -1.9% |  |
| 2013-10-08 | TWGP@2004-10-21 | TWGP | -0.01078 | -40.8% | 0.4392% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.24 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **63,807**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
