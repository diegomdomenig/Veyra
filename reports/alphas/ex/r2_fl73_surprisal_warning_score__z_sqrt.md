# r2_fl73_surprisal_warning_score__z_sqrt

FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A; late 8-Ks; 5.02 bursts; known by 15:30, member on the known day, same kind within 5 sessions counted once) of sqrt(w_k) x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 126 sessions; z transform (the weights size the bets).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.61 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -83% / 14% / -39% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.77 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 24% |
| event IC (scored names only), mean / t-stat | 0.0028 / 4.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.96 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / 0.56% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.45 |
| residual Sharpe after momentum and reversal | 0.61 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.39 |
| rank IC x 100 | 0.09 | 0.16 |
| IC t-stat | 1.77 | 2.79 |
| P&L t-stat, gross, unsmoothed | 1.96 | 1.34 |
| Sharpe, gross, best-net half-life | 0.67 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.03 |
| best-net half-life | 0 | 0 |
| style R² | 0.20 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.67 | **0.61** | 0.09 | -0.01 | 0.12 |
| unsmoothed (h0) | 0.67 | 0.61 | 0.09 | -0.01 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.01 | 0.10 | 0.08 | -0.07 | -0.08 | 0.32 | 0.03 | 0.24 | 0.07 | -0.14 | -0.22 | -0.19 | -0.27 | 0.13 | 0.20 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.67 | 0.21% | 0.38% | 3.0% |
| 2 | 0.16 | 0.62 | 0.20% | 0.33% | 2.6% |
| 5 | 0.15 | 0.59 | 0.19% | 0.31% | 2.5% |
| 10 | 0.15 | 0.58 | 0.19% | 0.29% | 2.3% |
| 20 | 0.14 | 0.56 | 0.18% | 0.28% | 2.2% |
| 40 | 0.11 | 0.51 | 0.14% | 0.26% | 2.1% |
| 60 | 0.09 | 0.48 | 0.12% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.09 | 0.09 | 0.09 | 0.08 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.10 | 0.10 | 0.11 | 0.11 | 0.11 | 0.11 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | -0.02 | -0.61 | -0.02 | -0.61 | -0.02 | -0.61 |
| 2013 | -0.15 | 0.50 | -0.10 | 0.50 | -0.10 | 0.50 | -0.10 |
| 2014 | -0.12 | 0.75 | 0.20 | 0.75 | 0.20 | 0.75 | 0.20 |
| 2015 | 0.15 | 0.91 | 0.38 | 0.91 | 0.38 | 0.91 | 0.38 |
| 2016 | -0.01 | -0.06 | -0.61 | -0.06 | -0.61 | -0.06 | -0.61 |
| 2017 | 0.19 | 2.23 | 1.69 | 2.23 | 1.69 | 2.23 | 1.69 |
| 2018 | 0.46 | 1.66 | 1.14 | 1.66 | 1.14 | 1.66 | 1.14 |
| 2019 | 0.16 | 0.69 | 0.21 | 0.69 | 0.21 | 0.69 | 0.21 |
| 2020 | 0.28 | 0.94 | 0.49 | 0.94 | 0.49 | 0.94 | 0.49 |
| 2021 | 0.04 | -0.49 | -0.89 | -0.49 | -0.89 | -0.49 | -0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.67

- Top 1% of name-days: -83% of the gross P&L (14% of the absolute contributions); top 10 names: -39%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 0.71% against 0.85%).
- Against the market: long side 0.21% a year (Sharpe 0.36), short side 0.56% (Sharpe 0.54; positive = its names lagged the market); long share 27%. Raw: long 8.09%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 103% | 0.87% | 1.11 | 0.34 |
| mid | -3% | -0.02% | -0.03 | 0.33 |
| high | -1% | -0.01% | -0.01 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | -0.047% | -5.6% | 944 |
| BE@2018-07-25 | BE | -0.047% | -5.5% | 547 |
| RCII@2004-01-02 | RCII | -0.043% | -5.0% | 2517 |
| HIBB@2004-01-02 | HIBB | -0.040% | -4.7% | 2517 |
| GME@2004-01-02 | GME | -0.040% | -4.7% | 2285 |
| ADPT@2014-06-25 | ADPT | 0.039% | 4.6% | 442 |
| CSC@2004-01-02 |  | -0.039% | -4.6% | 1340 |
| MU@2004-01-02 | MU | -0.039% | -4.6% | 2517 |
| SXI@2004-01-02 | SXI | -0.038% | -4.5% | 2517 |
| TERP@2014-07-18 |  | -0.036% | -4.3% | 1281 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00230 | 72.5% | -0.1667% | -2.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00058 | 281.1% | 0.1632% | 1.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00054 | 295.4% | 0.1590% | 1.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00112 | 134.8% | -0.1506% | -1.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00160 | -92.8% | 0.1487% | 1.8% | yes |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00223 | 64.9% | -0.1444% | -1.7% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00188 | 76.2% | -0.1433% | -1.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00069 | 199.7% | 0.1387% | 1.6% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00219 | -62.3% | 0.1363% | 1.6% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00177 | -75.9% | 0.1340% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | -0.10 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **62,442**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
