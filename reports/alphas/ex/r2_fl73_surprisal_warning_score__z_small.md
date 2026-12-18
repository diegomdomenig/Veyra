# r2_fl73_surprisal_warning_score__z_small

FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A; late 8-Ks; 5.02 bursts; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 126 sessions; z transform (the weights size the bets); the less liquid half only (ranks 1,001-2,000 by 63-session dollar volume through t-1; others neutral).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.69 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -63% / 14% / -17% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.30 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 28% |
| event IC (scored names only), mean / t-stat | 0.0029 / 3.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.23 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 0.67% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.62 |
| residual Sharpe after momentum and reversal | 0.69 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.53 |
| rank IC x 100 | -0.02 | 0.01 |
| IC t-stat | -0.30 | 0.19 |
| P&L t-stat, gross, unsmoothed | 2.23 | 1.87 |
| Sharpe, gross, best-net half-life | 0.67 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.28 |
| best-net half-life | 10 | 10 |
| style R² | 0.08 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.73 | **0.69** | 0.08 | -0.01 | 0.04 |
| unsmoothed (h0) | 0.73 | 0.69 | 0.08 | -0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | 0.07 | 0.06 | -0.02 | -0.03 | 0.19 | 0.03 | 0.13 | -0.00 | -0.07 | -0.18 | -0.13 | -0.19 | 0.08 | 0.08 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.29 | 0.73 | 0.52% | 0.52% | 4.1% |
| 2 | 0.32 | 0.70 | 0.56% | 0.41% | 3.2% |
| 5 | 0.33 | 0.69 | 0.57% | 0.37% | 2.9% |
| 10 | 0.33 | 0.67 | 0.57% | 0.34% | 2.7% |
| 20 | 0.31 | 0.65 | 0.53% | 0.31% | 2.5% |
| 40 | 0.26 | 0.59 | 0.43% | 0.29% | 2.3% |
| 60 | 0.24 | 0.56 | 0.40% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.02 | -0.01 | -0.02 | -0.02 | -0.03 | -0.02 | -0.02 | -0.03 | -0.03 | -0.04 | -0.04 | -0.04 | -0.03 | -0.03 | -0.04 | -0.03 | -0.04 | -0.05 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | -1.19 | -1.70 | -1.19 | -1.70 | -1.31 | -1.70 |
| 2013 | 0.16 | 3.08 | 2.57 | 3.08 | 2.57 | 2.95 | 2.56 |
| 2014 | -0.27 | 1.03 | 0.55 | 1.03 | 0.55 | 1.08 | 0.69 |
| 2015 | 0.11 | 0.85 | 0.44 | 0.85 | 0.44 | 0.75 | 0.44 |
| 2016 | 0.10 | -0.86 | -1.26 | -0.86 | -1.26 | -0.94 | -1.26 |
| 2017 | -0.05 | 2.32 | 1.86 | 2.32 | 1.86 | 2.14 | 1.81 |
| 2018 | 0.38 | 1.80 | 1.37 | 1.80 | 1.37 | 2.11 | 1.75 |
| 2019 | -0.21 | 0.59 | 0.16 | 0.59 | 0.16 | 0.47 | 0.13 |
| 2020 | -0.09 | 0.95 | 0.54 | 0.95 | 0.54 | 0.69 | 0.36 |
| 2021 | -0.06 | -0.65 | -1.06 | -0.65 | -1.06 | -0.60 | -0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.73

- Top 1% of name-days: -63% of the gross P&L (14% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.04% against 1.28%).
- Against the market: long side 0.61% a year (Sharpe 0.31), short side 0.65% (Sharpe 0.27; positive = its names lagged the market); long share 48%. Raw: long 8.49%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 130% | 1.67% | 1.09 | 0.68 |
| mid | -30% | -0.39% | -0.39 | 0.32 |
| high | 0% | 0.00% | 0.35 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRTC@2016-10-20 | IRTC | -0.085% | -6.6% | 647 |
| HIBB@2004-01-02 | HIBB | -0.084% | -6.6% | 2425 |
| RCII@2004-01-02 | RCII | -0.083% | -6.5% | 2195 |
| SXI@2004-01-02 | SXI | -0.080% | -6.3% | 2517 |
| SUPN@2012-05-01 | SUPN | -0.073% | -5.7% | 1482 |
| ADPT@2014-06-25 | ADPT | 0.067% | 5.2% | 226 |
| TEN@2004-01-02 | TEN | 0.063% | 4.9% | 744 |
| AEGR@2010-10-22 | AEGR | 0.060% | 4.7% | 385 |
| TWGP@2004-10-21 | TWGP | 0.060% | 4.7% | 462 |
| GB@2004-01-02 | ITGR | -0.060% | -4.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00347 | 103.9% | -0.3600% | -2.8% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00452 | 72.5% | -0.3276% | -2.6% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | -0.00505 | -60.4% | 0.3051% | 2.4% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | -0.00510 | 58.3% | -0.2970% | -2.3% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00390 | -75.9% | 0.2958% | 2.3% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | -0.00477 | 59.0% | -0.2816% | -2.2% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00436 | -62.3% | 0.2715% | 2.1% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00358 | 70.5% | -0.2522% | -2.0% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.00488 | -49.9% | 0.2436% | 1.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00085 | 281.1% | 0.2378% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | -0.12 | 3.85 |

## Trials

Trials in this window, every evaluation counted: **62,806**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
