# r2_fl73_surprisal_warning_score__z_xqa

FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; late 8-Ks; 5.02 bursts; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; post hoc: without 10-Q/A; half-life 126 sessions; z transform (the weights size the bets).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -99% / 15% / -47% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 26% |
| event IC (scored names only), mean / t-stat | 0.0028 / 4.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.07 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 0.62% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.71 | 0.50 |
| residual Sharpe after momentum and reversal | 0.65 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.48 |
| rank IC x 100 | 0.10 | 0.17 |
| IC t-stat | 1.84 | 2.96 |
| P&L t-stat, gross, unsmoothed | 2.07 | 1.47 |
| Sharpe, gross, best-net half-life | 0.71 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.09 |
| best-net half-life | 0 | 0 |
| style R² | 0.24 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.71 | **0.65** | 0.11 | -0.01 | 0.14 |
| unsmoothed (h0) | 0.71 | 0.65 | 0.11 | -0.01 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.02 | 0.11 | 0.07 | -0.06 | -0.07 | 0.34 | 0.03 | 0.27 | 0.05 | -0.17 | -0.27 | -0.23 | -0.31 | 0.14 | 0.24 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.71 | 0.31% | 0.38% | 3.0% |
| 2 | 0.21 | 0.65 | 0.28% | 0.33% | 2.6% |
| 5 | 0.20 | 0.62 | 0.27% | 0.31% | 2.4% |
| 10 | 0.20 | 0.61 | 0.27% | 0.29% | 2.3% |
| 20 | 0.19 | 0.59 | 0.25% | 0.28% | 2.2% |
| 40 | 0.15 | 0.53 | 0.20% | 0.26% | 2.1% |
| 60 | 0.13 | 0.51 | 0.17% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.09 | 0.09 | 0.09 | 0.10 | 0.09 | 0.10 | 0.09 | 0.09 | 0.10 | 0.09 | 0.10 | 0.10 | 0.11 | 0.12 | 0.12 | 0.11 | 0.12 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 0.42 | -0.18 | 0.42 | -0.18 | 0.42 | -0.18 |
| 2013 | -0.10 | 0.76 | 0.17 | 0.76 | 0.17 | 0.76 | 0.17 |
| 2014 | -0.08 | 0.96 | 0.42 | 0.96 | 0.42 | 0.96 | 0.42 |
| 2015 | 0.19 | 0.64 | 0.15 | 0.64 | 0.15 | 0.64 | 0.15 |
| 2016 | -0.04 | -0.50 | -0.99 | -0.50 | -0.99 | -0.50 | -0.99 |
| 2017 | 0.20 | 2.66 | 2.15 | 2.66 | 2.15 | 2.66 | 2.15 |
| 2018 | 0.49 | 1.99 | 1.50 | 1.99 | 1.50 | 1.99 | 1.50 |
| 2019 | 0.16 | 0.60 | 0.15 | 0.60 | 0.15 | 0.60 | 0.15 |
| 2020 | 0.30 | 1.04 | 0.61 | 1.04 | 0.61 | 1.04 | 0.61 |
| 2021 | 0.01 | -0.72 | -1.09 | -0.72 | -1.09 | -0.72 | -1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.71

- Top 1% of name-days: -99% of the gross P&L (15% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 0.86% against 0.94%).
- Against the market: long side 0.23% a year (Sharpe 0.39), short side 0.62% (Sharpe 0.56; positive = its names lagged the market); long share 27%. Raw: long 8.11%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | 0.86% | 1.07 | 0.34 |
| mid | 6% | 0.06% | 0.07 | 0.33 |
| high | 2% | 0.02% | 0.03 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.065% | -6.9% | 2285 |
| BE@2018-07-25 | BE | -0.049% | -5.2% | 547 |
| RUBI@2014-04-02 | MGNI | -0.046% | -4.9% | 944 |
| RCII@2004-01-02 | RCII | -0.044% | -4.6% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.042% | -4.5% | 2517 |
| HIBB@2004-01-02 | HIBB | -0.042% | -4.5% | 2517 |
| CSC@2004-01-02 |  | -0.039% | -4.1% | 1340 |
| TERP@2014-07-18 |  | -0.038% | -4.0% | 1281 |
| SXI@2004-01-02 | SXI | -0.037% | -3.9% | 2517 |
| IRTC@2016-10-20 | IRTC | -0.037% | -3.9% | 1048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00163 | 134.8% | -0.2193% | -2.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00189 | 103.9% | -0.1967% | -2.1% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00239 | 72.5% | -0.1736% | -1.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00052 | 295.4% | 0.1530% | 1.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00165 | 92.7% | -0.1527% | -1.6% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00199 | 76.2% | -0.1515% | -1.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00054 | 281.1% | 0.1513% | 1.6% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00233 | 64.9% | -0.1512% | -1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00145 | 103.9% | -0.1506% | -1.6% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | -0.00257 | 58.3% | -0.1496% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | -0.08 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **63,310**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
