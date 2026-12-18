# r2_fl73_surprisal_warning_score__z_hard_small

FL73 surprisal warning score: minus the sum over the firm's warning events (post hoc hard set: 8-K items 4.02, 4.01, 3.01; NT 10-K/10-Q; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 126 sessions; z transform (the weights size the bets); the less liquid half only (ranks 1,001-2,000 by 63-session dollar volume through t-1; others neutral).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.66 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -110% / 22% / -27% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.46 |
| IC t-stat (Newey-West, 10 lags) | -1.54 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 80% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.39 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.93% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / 1.20% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.62 |
| residual Sharpe after momentum and reversal | 0.72 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.58 |
| rank IC x 100 | -0.22 | -0.14 |
| IC t-stat | -1.54 | -0.98 |
| P&L t-stat, gross, unsmoothed | 2.39 | 1.97 |
| Sharpe, gross, best-net half-life | 0.68 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.36 |
| best-net half-life | 5 | 5 |
| style R² | 0.03 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.72** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.72 | 0.72 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.02 | -0.02 | 0.01 | 0.04 | -0.10 | 0.02 | 0.05 | -0.01 | -0.03 | 0.01 | -0.04 | -0.02 | -0.05 | -0.02 | 0.03 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.37 | 0.72 | 0.88% | 0.57% | 4.5% |
| 2 | 0.40 | 0.70 | 0.94% | 0.44% | 3.5% |
| 5 | 0.40 | 0.68 | 0.93% | 0.39% | 3.1% |
| 10 | 0.37 | 0.63 | 0.84% | 0.36% | 2.9% |
| 20 | 0.27 | 0.53 | 0.60% | 0.33% | 2.6% |
| 40 | 0.12 | 0.38 | 0.26% | 0.31% | 2.5% |
| 60 | 0.03 | 0.30 | 0.07% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.21 | -0.21 | -0.22 | -0.21 | -0.21 | -0.20 | -0.19 | -0.20 | -0.19 | -0.22 | -0.23 | -0.25 | -0.24 | -0.24 | -0.24 | -0.24 | -0.24 | -0.23 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.52 | -1.25 | -1.61 | -1.25 | -1.61 | -1.38 | -1.67 |
| 2013 | 0.11 | 2.90 | 2.48 | 2.90 | 2.48 | 2.99 | 2.64 |
| 2014 | -0.73 | 0.71 | 0.31 | 0.71 | 0.31 | 0.63 | 0.31 |
| 2015 | 0.05 | 0.85 | 0.51 | 0.85 | 0.51 | 0.92 | 0.65 |
| 2016 | 0.44 | 0.36 | 0.02 | 0.36 | 0.02 | 0.28 | 0.00 |
| 2017 | -0.53 | 1.78 | 1.39 | 1.78 | 1.39 | 1.78 | 1.49 |
| 2018 | 0.28 | 1.96 | 1.63 | 1.96 | 1.63 | 2.05 | 1.78 |
| 2019 | -0.34 | 1.05 | 0.67 | 1.05 | 0.67 | 0.86 | 0.55 |
| 2020 | -0.47 | -0.22 | -0.51 | -0.22 | -0.51 | -0.11 | -0.35 |
| 2021 | -0.47 | -0.05 | -0.37 | -0.05 | -0.37 | -0.29 | -0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: -110% of the gross P&L (22% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.48% against 1.70%).
- Against the market: long side 0.31% a year (Sharpe 0.14), short side 1.27% (Sharpe 0.44; positive = its names lagged the market); long share 20%. Raw: long 8.20%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 110% | 1.87% | 0.87 | 0.70 |
| mid | -10% | -0.18% | -0.12 | 0.30 |
| high | 0% | 0.00% | 0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PI@2016-07-21 | PI | -0.137% | -8.1% | 1057 |
| SUPN@2012-05-01 | SUPN | -0.134% | -7.9% | 1482 |
| ESI@2004-01-02 | ESI | 0.118% | 6.9% | 497 |
| TWGP@2004-10-21 | TWGP | 0.113% | 6.7% | 462 |
| HIBB@2004-01-02 | HIBB | -0.113% | -6.6% | 2425 |
| CWEI@2004-01-02 | CWEI | -0.111% | -6.5% | 1187 |
| XON@2013-08-08 |  | 0.106% | 6.2% | 797 |
| BABY@2004-01-02 | NTUS | -0.104% | -6.1% | 2475 |
| DY@2004-01-02 | DY | -0.101% | -5.9% | 1648 |
| NSTG@2013-06-26 | NSTG | -0.096% | -5.6% | 635 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-31 | END@2004-06-15 | END | -0.00851 | 70.5% | -0.6001% | -3.5% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00778 | 72.5% | -0.5640% | -3.3% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00659 | -73.9% | 0.4871% | 2.9% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | -0.00778 | 58.3% | -0.4532% | -2.7% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.00895 | -49.9% | 0.4470% | 2.6% |  |
| 2021-08-09 | LCA@2019-06-06 | GNOG | -0.00836 | 50.8% | -0.4244% | -2.5% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00674 | -62.3% | 0.4201% | 2.5% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.00972 | -41.2% | 0.3998% | 2.4% |  |
| 2017-06-02 | CKH@2004-01-02 | CKH | -0.00992 | -39.7% | 0.3942% | 2.3% |  |
| 2018-07-17 | APPY@2007-08-28 | RIOT | -0.01026 | 37.6% | -0.3863% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.14 | 2.19 |

## Trials

Trials in this window, every evaluation counted: **63,905**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
