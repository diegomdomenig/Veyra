# r2_fl73_surprisal_warning_score__z_hl252

FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A; late 8-Ks; 5.02 bursts; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 252 sessions; z transform (the weights size the bets).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -91% / 14% / -49% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.79 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 24% |
| event IC (scored names only), mean / t-stat | 0.0030 / 5.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.63 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / 0.55% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.38 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.38 |
| residual Sharpe after momentum and reversal | 0.46 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.33 |
| rank IC x 100 | 0.10 | 0.14 |
| IC t-stat | 1.79 | 2.52 |
| P&L t-stat, gross, unsmoothed | 1.63 | 1.13 |
| Sharpe, gross, best-net half-life | 0.55 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.01 |
| best-net half-life | 0 | 0 |
| style R² | 0.29 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.46** | 0.12 | -0.01 | 0.16 |
| unsmoothed (h0) | 0.55 | 0.46 | 0.12 | -0.01 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.01 | 0.17 | 0.08 | -0.08 | -0.03 | 0.39 | 0.02 | 0.33 | 0.03 | -0.19 | -0.31 | -0.27 | -0.34 | 0.18 | 0.29 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.55 | 0.17% | 0.33% | 2.6% |
| 2 | 0.12 | 0.52 | 0.16% | 0.29% | 2.3% |
| 5 | 0.11 | 0.50 | 0.15% | 0.28% | 2.2% |
| 10 | 0.11 | 0.49 | 0.14% | 0.27% | 2.1% |
| 20 | 0.09 | 0.47 | 0.13% | 0.26% | 2.1% |
| 40 | 0.06 | 0.43 | 0.09% | 0.25% | 2.0% |
| 60 | 0.05 | 0.41 | 0.06% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.10 | 0.10 | 0.09 | 0.10 | 0.09 | 0.10 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.10 | 0.10 | 0.11 | 0.11 | 0.11 | 0.11 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -0.40 | -0.94 | -0.40 | -0.94 | -0.40 | -0.94 |
| 2013 | -0.10 | 0.55 | 0.01 | 0.55 | 0.01 | 0.55 | 0.01 |
| 2014 | -0.10 | 0.99 | 0.52 | 0.99 | 0.52 | 0.99 | 0.52 |
| 2015 | 0.09 | 0.95 | 0.53 | 0.95 | 0.53 | 0.95 | 0.53 |
| 2016 | 0.01 | -0.41 | -0.87 | -0.41 | -0.87 | -0.41 | -0.87 |
| 2017 | 0.36 | 2.07 | 1.60 | 2.07 | 1.60 | 2.07 | 1.60 |
| 2018 | 0.44 | 2.21 | 1.76 | 2.21 | 1.76 | 2.21 | 1.76 |
| 2019 | 0.16 | 0.70 | 0.28 | 0.70 | 0.28 | 0.70 | 0.28 |
| 2020 | 0.26 | 0.82 | 0.44 | 0.82 | 0.44 | 0.82 | 0.44 |
| 2021 | -0.04 | -1.18 | -1.51 | -1.18 | -1.51 | -1.18 | -1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: -91% of the gross P&L (14% of the absolute contributions); top 10 names: -49%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.63% against 0.75%).
- Against the market: long side 0.13% a year (Sharpe 0.22), short side 0.55% (Sharpe 0.51; positive = its names lagged the market); long share 19%. Raw: long 8.01%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 99% | 0.74% | 0.88 | 0.35 |
| mid | 9% | 0.07% | 0.09 | 0.33 |
| high | -8% | -0.06% | -0.07 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.071% | -9.4% | 2285 |
| BE@2018-07-25 | BE | -0.048% | -6.3% | 547 |
| RCII@2004-01-02 | RCII | -0.044% | -5.9% | 2517 |
| CSC@2004-01-02 |  | -0.044% | -5.9% | 1340 |
| SXI@2004-01-02 | SXI | -0.042% | -5.7% | 2517 |
| HIBB@2004-01-02 | HIBB | -0.042% | -5.6% | 2517 |
| TERP@2014-07-18 |  | -0.038% | -5.1% | 1281 |
| TEN@2004-01-02 | TEN | 0.035% | 4.7% | 2181 |
| MU@2004-01-02 | MU | -0.035% | -4.7% | 2517 |
| CUBI@2013-05-16 | CUBI | -0.035% | -4.6% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00171 | 134.8% | -0.2306% | -3.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00064 | 281.1% | 0.1791% | 2.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00168 | 103.9% | -0.1745% | -2.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00059 | 295.4% | 0.1736% | 2.3% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00233 | 72.5% | -0.1688% | -2.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00172 | 92.7% | -0.1597% | -2.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00159 | -92.8% | 0.1478% | 2.0% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00070 | 199.7% | 0.1406% | 1.9% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00219 | -62.3% | 0.1365% | 1.8% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | -0.00231 | 59.0% | -0.1362% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | -0.09 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **62,750**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
