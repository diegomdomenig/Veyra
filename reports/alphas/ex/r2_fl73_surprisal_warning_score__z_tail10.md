# r2_fl73_surprisal_warning_score__z_tail10

FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A; late 8-Ks; 5.02 bursts; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 126 sessions; kept only for the top 10% of members by the weighted sum (others 0); z transform (the weights size the bets).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -190% / 20% / -44% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.57 |
| IC t-stat (Newey-West, 10 lags) | -1.95 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / 0.80% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.47 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.60 | 0.42 |
| residual Sharpe after momentum and reversal | 0.52 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.44 |
| rank IC x 100 | -0.21 | 0.00 |
| IC t-stat | -1.95 | 0.01 |
| P&L t-stat, gross, unsmoothed | 1.82 | 1.28 |
| Sharpe, gross, best-net half-life | 0.60 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.60 | **0.52** | 0.09 | -0.00 | 0.07 |
| unsmoothed (h0) | 0.60 | 0.52 | 0.09 | -0.00 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | 0.08 | 0.09 | -0.06 | -0.08 | 0.29 | 0.02 | 0.25 | 0.04 | -0.19 | -0.26 | -0.21 | -0.26 | 0.14 | 0.19 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.60 | 0.20% | 0.52% | 4.2% |
| 2 | 0.12 | 0.54 | 0.19% | 0.42% | 3.3% |
| 5 | 0.14 | 0.53 | 0.22% | 0.38% | 3.0% |
| 10 | 0.17 | 0.55 | 0.27% | 0.35% | 2.8% |
| 20 | 0.22 | 0.58 | 0.36% | 0.32% | 2.5% |
| 40 | 0.24 | 0.59 | 0.38% | 0.29% | 2.3% |
| 60 | 0.26 | 0.60 | 0.40% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.22 | -0.21 | -0.23 | -0.25 | -0.23 | -0.23 | -0.21 | -0.20 | -0.19 | -0.18 | -0.18 | -0.18 | -0.16 | -0.16 | -0.13 | -0.13 | -0.15 | -0.14 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.52 | -0.87 | -1.49 | -0.87 | -1.49 | -0.74 | -1.17 |
| 2013 | -0.01 | 1.19 | 0.56 | 1.19 | 0.56 | 1.98 | 1.52 |
| 2014 | -0.49 | 1.35 | 0.82 | 1.35 | 0.82 | 0.74 | 0.40 |
| 2015 | -0.21 | 0.38 | -0.16 | 0.38 | -0.16 | 1.12 | 0.77 |
| 2016 | 0.35 | -0.07 | -0.56 | -0.07 | -0.56 | -0.17 | -0.54 |
| 2017 | -0.52 | 2.65 | 2.12 | 2.65 | 2.12 | 1.62 | 1.26 |
| 2018 | 0.52 | 1.02 | 0.54 | 1.02 | 0.54 | 1.89 | 1.55 |
| 2019 | -0.12 | 0.89 | 0.41 | 0.89 | 0.41 | -0.08 | -0.43 |
| 2020 | -0.18 | 1.26 | 0.83 | 1.26 | 0.83 | 0.83 | 0.52 |
| 2021 | -0.95 | -1.00 | -1.35 | -1.00 | -1.35 | -0.58 | -0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.60

- Top 1% of name-days: -190% of the gross P&L (20% of the absolute contributions); top 10 names: -44%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 0.85% against 0.97%).
- Against the market: long side 0.06% a year (Sharpe 0.09), short side 0.81% (Sharpe 0.48; positive = its names lagged the market); long share 7%. Raw: long 7.94%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 0.74% | 0.72 | 0.35 |
| mid | 9% | 0.08% | 0.09 | 0.32 |
| high | 15% | 0.14% | 0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.118% | -12.1% | 2285 |
| BE@2018-07-25 | BE | -0.070% | -7.2% | 547 |
| SXI@2004-01-02 | SXI | -0.066% | -6.8% | 2517 |
| SM@2004-01-02 | SM | 0.060% | 6.2% | 2307 |
| RUBI@2014-04-02 | MGNI | -0.060% | -6.2% | 944 |
| HIBB@2004-01-02 | HIBB | -0.060% | -6.1% | 2517 |
| LCC@2005-09-27 | AAL | -0.058% | -6.0% | 2516 |
| CSC@2004-01-02 |  | -0.058% | -6.0% | 1340 |
| ADPT@2014-06-25 | ADPT | 0.053% | 5.4% | 442 |
| RCII@2004-01-02 | RCII | -0.052% | -5.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00280 | 134.8% | -0.3773% | -3.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00272 | 103.9% | -0.2821% | -2.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00260 | 103.9% | -0.2707% | -2.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00282 | 92.7% | -0.2617% | -2.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00267 | -92.8% | 0.2477% | 2.6% | yes |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00322 | 72.5% | -0.2337% | -2.4% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00304 | -75.9% | 0.2308% | 2.4% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00276 | 76.2% | -0.2100% | -2.2% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00336 | -62.3% | 0.2096% | 2.2% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00321 | 64.9% | -0.2085% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | -0.39 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **63,226**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
