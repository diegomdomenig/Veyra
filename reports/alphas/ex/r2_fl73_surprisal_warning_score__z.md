# r2_fl73_surprisal_warning_score__z

FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A; late 8-Ks; 5.02 bursts; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 126 sessions; z transform (the weights size the bets).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.59 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.60 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -82% / 15% / -42% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.29 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 24% |
| event IC (scored names only), mean / t-stat | 0.0025 / 4.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.95 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / 0.60% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.46 |
| residual Sharpe after momentum and reversal | 0.59 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.42 |
| rank IC x 100 | 0.07 | 0.16 |
| IC t-stat | 1.29 | 2.76 |
| P&L t-stat, gross, unsmoothed | 1.95 | 1.37 |
| Sharpe, gross, best-net half-life | 0.66 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.05 |
| best-net half-life | 0 | 0 |
| style R² | 0.19 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.59** | 0.10 | -0.01 | 0.11 |
| unsmoothed (h0) | 0.66 | 0.59 | 0.10 | -0.01 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.02 | 0.09 | 0.08 | -0.06 | -0.08 | 0.31 | 0.02 | 0.23 | 0.06 | -0.14 | -0.23 | -0.19 | -0.26 | 0.12 | 0.19 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.66 | 0.23% | 0.38% | 3.0% |
| 2 | 0.15 | 0.60 | 0.20% | 0.33% | 2.6% |
| 5 | 0.14 | 0.57 | 0.18% | 0.31% | 2.5% |
| 10 | 0.14 | 0.56 | 0.18% | 0.29% | 2.3% |
| 20 | 0.14 | 0.54 | 0.18% | 0.28% | 2.2% |
| 40 | 0.10 | 0.49 | 0.13% | 0.26% | 2.1% |
| 60 | 0.08 | 0.47 | 0.10% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.06 | 0.07 | 0.07 | 0.06 | 0.07 | 0.06 | 0.07 | 0.06 | 0.06 | 0.06 | 0.06 | 0.07 | 0.07 | 0.07 | 0.09 | 0.09 | 0.08 | 0.09 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -0.10 | -0.71 | -0.10 | -0.71 | -0.10 | -0.71 |
| 2013 | -0.14 | 0.57 | -0.03 | 0.57 | -0.03 | 0.57 | -0.03 |
| 2014 | -0.14 | 1.03 | 0.50 | 1.03 | 0.50 | 1.03 | 0.50 |
| 2015 | 0.12 | 0.70 | 0.19 | 0.70 | 0.19 | 0.70 | 0.19 |
| 2016 | 0.04 | -0.13 | -0.66 | -0.13 | -0.66 | -0.13 | -0.66 |
| 2017 | 0.15 | 2.13 | 1.61 | 2.13 | 1.61 | 2.13 | 1.61 |
| 2018 | 0.44 | 1.76 | 1.26 | 1.76 | 1.26 | 1.76 | 1.26 |
| 2019 | 0.17 | 0.76 | 0.28 | 0.76 | 0.28 | 0.76 | 0.28 |
| 2020 | 0.23 | 1.08 | 0.64 | 1.08 | 0.64 | 1.08 | 0.64 |
| 2021 | -0.08 | -0.66 | -1.04 | -0.66 | -1.04 | -0.66 | -1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: -82% of the gross P&L (15% of the absolute contributions); top 10 names: -42%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 0.74% against 0.86%).
- Against the market: long side 0.16% a year (Sharpe 0.27), short side 0.60% (Sharpe 0.55; positive = its names lagged the market); long share 21%. Raw: long 8.04%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 99% | 0.85% | 1.04 | 0.35 |
| mid | 1% | 0.01% | 0.01 | 0.33 |
| high | -0% | -0.00% | -0.00 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.067% | -7.8% | 2285 |
| BE@2018-07-25 | BE | -0.050% | -5.8% | 547 |
| RUBI@2014-04-02 | MGNI | -0.044% | -5.1% | 944 |
| RCII@2004-01-02 | RCII | -0.043% | -5.0% | 2517 |
| CSC@2004-01-02 |  | -0.041% | -4.8% | 1340 |
| SXI@2004-01-02 | SXI | -0.041% | -4.7% | 2517 |
| HIBB@2004-01-02 | HIBB | -0.041% | -4.7% | 2517 |
| ADPT@2014-06-25 | ADPT | 0.040% | 4.7% | 442 |
| MU@2004-01-02 | MU | -0.039% | -4.5% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.038% | -4.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00168 | 134.8% | -0.2263% | -2.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00172 | 103.9% | -0.1786% | -2.1% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00236 | 72.5% | -0.1713% | -2.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00055 | 295.4% | 0.1626% | 1.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00058 | 281.1% | 0.1617% | 1.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00172 | -92.8% | 0.1599% | 1.9% | yes |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00209 | -75.9% | 0.1585% | 1.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00170 | 92.7% | -0.1575% | -1.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00151 | 103.9% | -0.1574% | -1.8% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00199 | 76.2% | -0.1519% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | -0.14 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **62,092**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
