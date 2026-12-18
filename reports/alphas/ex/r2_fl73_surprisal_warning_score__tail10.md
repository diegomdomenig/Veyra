# r2_fl73_surprisal_warning_score__tail10

FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A; late 8-Ks; 5.02 bursts; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 126 sessions; kept only for the top 10% of members by the weighted sum (others 0).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.50 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -192% / 18% / -47% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.64 |
| IC t-stat (Newey-West, 10 lags) | -2.20 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | -0.0038 / -2.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / 0.73% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.44 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.56 | 0.38 |
| residual Sharpe after momentum and reversal | 0.50 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.41 |
| rank IC x 100 | -0.24 | -0.04 |
| IC t-stat | -2.20 | -0.50 |
| P&L t-stat, gross, unsmoothed | 1.69 | 1.17 |
| Sharpe, gross, best-net half-life | 0.58 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.58 | **0.50** | 0.10 | -0.01 | 0.10 |
| unsmoothed (h0) | 0.56 | 0.49 | 0.09 | -0.00 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | 0.08 | 0.09 | -0.06 | -0.09 | 0.29 | 0.02 | 0.24 | 0.04 | -0.18 | -0.26 | -0.22 | -0.26 | 0.13 | 0.19 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.56 | 0.08% | 0.54% | 4.3% |
| 2 | 0.05 | 0.49 | 0.07% | 0.43% | 3.4% |
| 5 | 0.07 | 0.48 | 0.10% | 0.39% | 3.1% |
| 10 | 0.11 | 0.51 | 0.17% | 0.36% | 2.8% |
| 20 | 0.17 | 0.55 | 0.26% | 0.32% | 2.5% |
| 40 | 0.20 | 0.56 | 0.29% | 0.29% | 2.3% |
| 60 | 0.22 | 0.58 | 0.32% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.24 | -0.23 | -0.25 | -0.28 | -0.26 | -0.26 | -0.23 | -0.22 | -0.20 | -0.20 | -0.20 | -0.20 | -0.18 | -0.18 | -0.14 | -0.15 | -0.16 | -0.16 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.55 | -0.65 | -1.10 | -0.87 | -1.51 | -0.65 | -1.10 |
| 2013 | 0.01 | 1.92 | 1.45 | 1.15 | 0.48 | 1.92 | 1.45 |
| 2014 | -0.56 | 0.58 | 0.21 | 1.00 | 0.45 | 0.58 | 0.21 |
| 2015 | -0.24 | 1.10 | 0.73 | 0.16 | -0.44 | 1.10 | 0.73 |
| 2016 | 0.31 | -0.28 | -0.67 | -0.03 | -0.55 | -0.28 | -0.67 |
| 2017 | -0.58 | 1.48 | 1.10 | 2.50 | 1.93 | 1.48 | 1.10 |
| 2018 | 0.48 | 1.85 | 1.50 | 0.97 | 0.46 | 1.85 | 1.50 |
| 2019 | -0.14 | -0.03 | -0.40 | 1.03 | 0.52 | -0.03 | -0.40 |
| 2020 | -0.20 | 0.71 | 0.39 | 1.09 | 0.65 | 0.71 | 0.39 |
| 2021 | -0.90 | -0.38 | -0.66 | -0.82 | -1.20 | -0.38 | -0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.58

- Top 1% of name-days: -192% of the gross P&L (18% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.71% against 0.85%).
- Against the market: long side 0.11% a year (Sharpe 0.17), short side 0.73% (Sharpe 0.51; positive = its names lagged the market); long share 13%. Raw: long 7.98%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 0.66% | 0.66 | 0.35 |
| mid | -8% | -0.07% | -0.07 | 0.32 |
| high | 31% | 0.27% | 0.31 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.114% | -13.3% | 2285 |
| RCII@2004-01-02 | RCII | -0.067% | -7.8% | 2517 |
| SOLR@2008-07-24 |  | 0.062% | 7.2% | 506 |
| SXI@2004-01-02 | SXI | -0.061% | -7.2% | 2517 |
| CSC@2004-01-02 |  | -0.060% | -7.0% | 1340 |
| BE@2018-07-25 | BE | -0.055% | -6.5% | 547 |
| RUBI@2014-04-02 | MGNI | -0.053% | -6.3% | 944 |
| HIBB@2004-01-02 | HIBB | -0.051% | -6.0% | 2517 |
| ADPT@2014-06-25 | ADPT | 0.049% | 5.8% | 442 |
| CWH@2016-10-07 | CWH | -0.048% | -5.7% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00260 | 134.8% | -0.3507% | -4.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00264 | 103.9% | -0.2748% | -3.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00278 | -92.8% | 0.2581% | 3.0% | yes |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00261 | 92.7% | -0.2420% | -2.8% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00260 | 83.9% | -0.2184% | -2.6% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00325 | -62.3% | 0.2024% | 2.4% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00278 | 72.5% | -0.2019% | -2.4% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | -0.00324 | 59.0% | -0.1914% | -2.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00260 | 67.9% | -0.1761% | -2.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00172 | 98.0% | -0.1687% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: -202% of the gross P&L (19% of the absolute contributions); top 10 names: -43%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.75% against 0.87%).
- Against the market: long side 0.07% a year (Sharpe 0.10), short side 0.71% (Sharpe 0.44; positive = its names lagged the market); long share 9%. Raw: long 7.95%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 0.74% | 0.75 | 0.35 |
| mid | 3% | 0.03% | 0.03 | 0.32 |
| high | 12% | 0.10% | 0.11 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.104% | -12.0% | 2285 |
| SXI@2004-01-02 | SXI | -0.062% | -7.1% | 2517 |
| ADPT@2014-06-25 | ADPT | 0.060% | 6.9% | 442 |
| HIBB@2004-01-02 | HIBB | -0.058% | -6.7% | 2517 |
| BE@2018-07-25 | BE | -0.057% | -6.5% | 547 |
| RUBI@2014-04-02 | MGNI | -0.056% | -6.4% | 944 |
| SM@2004-01-02 | SM | 0.053% | 6.1% | 2307 |
| LCC@2005-09-27 | AAL | -0.052% | -6.0% | 2516 |
| RRGB@2004-01-02 | RRGB | -0.050% | -5.8% | 2517 |
| CSC@2004-01-02 |  | -0.050% | -5.8% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00246 | 134.8% | -0.3319% | -3.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00261 | 103.9% | -0.2713% | -3.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00242 | 103.9% | -0.2520% | -2.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00254 | -92.8% | 0.2357% | 2.7% | yes |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00248 | 92.7% | -0.2300% | -2.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00242 | 87.0% | -0.2107% | -2.4% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00287 | 72.5% | -0.2082% | -2.4% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00189 | 108.3% | -0.2052% | -2.4% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00268 | -75.9% | 0.2036% | 2.3% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00236 | 83.9% | -0.1981% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.41 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **63,212**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
