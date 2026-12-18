# r2_ps31_ats_signed_move__1530_top

__1530_reg within the more liquid half.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 98% / 12% / 27% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -1.44 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -1.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.09 |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -1.25% |
| daily turnover | 10.0% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / -0.01% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.57 | 0.65 |
| residual Sharpe after momentum and reversal | 0.68 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.56 |
| rank IC x 100 | -0.07 | -0.08 |
| IC t-stat | -1.44 | -1.47 |
| P&L t-stat, gross, unsmoothed | 1.87 | 2.18 |
| Sharpe, gross, best-net half-life | 0.13 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 | -0.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.40 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.57 | **0.68** | 0.01 | -0.06 | 0.02 |
| unsmoothed (h0) | 0.57 | 0.68 | 0.01 | -0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.04 | 0.42 | -0.03 | -0.08 | 0.21 | 0.44 | -0.03 | 0.14 | 0.08 | -0.24 | -0.15 | -0.29 | -0.18 | 0.25 | 0.40 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.09 | 0.57 | -10.22% | 10.80% | 85.7% |
| 2 | -3.83 | 0.38 | -5.84% | 6.17% | 49.0% |
| 5 | -2.50 | 0.32 | -3.98% | 4.24% | 33.6% |
| 10 | -1.72 | 0.28 | -2.86% | 3.07% | 24.4% |
| 20 | -1.21 | 0.17 | -2.12% | 2.18% | 17.3% |
| 40 | -0.82 | 0.13 | -1.54% | 1.53% | 12.2% |
| 60 | -0.63 | 0.13 | -1.25% | 1.26% | 10.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.08 | -0.15 | -0.01 | -0.06 | -0.04 | -0.01 | -0.05 | -0.02 | -0.03 | 0.01 | 0.00 | 0.09 | 0.06 | -0.07 | -0.06 | 0.02 | -0.00 | 0.00 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | 0.43 | -9.00 | 0.43 | -9.00 | -0.20 | -1.28 |
| 2013 | 0.02 | 1.53 | -7.75 | 1.53 | -7.75 | 0.09 | -1.15 |
| 2014 | -0.23 | -1.12 | -10.16 | -1.12 | -10.16 | -0.82 | -1.78 |
| 2015 | -0.36 | -0.49 | -9.10 | -0.49 | -9.10 | -0.15 | -1.19 |
| 2016 | -0.07 | 0.12 | -8.31 | 0.12 | -8.31 | -0.72 | -1.63 |
| 2017 | -0.03 | 0.53 | -8.50 | 0.53 | -8.50 | 1.84 | 0.91 |
| 2018 | 0.18 | 2.19 | -6.66 | 2.19 | -6.66 | 0.44 | -0.42 |
| 2019 | -0.15 | 0.98 | -7.97 | 0.98 | -7.97 | -0.72 | -1.63 |
| 2020 | 0.17 | -0.16 | -5.53 | -0.16 | -5.53 | 0.66 | 0.23 |
| 2021 | -0.01 | 1.71 | -3.67 | 1.71 | -3.67 | 0.24 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.57

- Top 1% of name-days: 98% of the gross P&L (12% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.67% against 0.83%).
- Against the market: long side 0.09% a year (Sharpe 0.05), short side 0.74% (Sharpe 0.39; positive = its names lagged the market); long share 11%. Raw: long 7.97%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 22% | 0.18% | 0.19 | 0.34 |
| high | 78% | 0.65% | 0.58 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.091% | 11.1% | 2179 |
| RDC@2004-01-02 | RDC | -0.050% | -6.1% | 1785 |
| PBYI@2012-10-19 | PBYI | 0.049% | 5.9% | 1262 |
| PCG@2004-01-02 | PCG | 0.044% | 5.4% | 2517 |
| LCC@2005-09-27 | AAL | 0.044% | 5.4% | 2515 |
| TSRO@2012-06-28 |  | 0.043% | 5.2% | 751 |
| MTDR@2012-02-02 | MTDR | -0.042% | -5.1% | 1341 |
| REGN@2004-01-02 | REGN | 0.041% | 5.0% | 2516 |
| SEAS@2013-04-19 | SEAS | -0.041% | -5.0% | 1292 |
| ARIA@2004-01-02 |  | 0.041% | 4.9% | 1076 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00201 | 108.0% | 0.2176% | 2.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00214 | 99.8% | -0.2131% | -2.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00155 | 134.8% | 0.2087% | 2.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00055 | 295.4% | 0.1612% | 2.0% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | 0.00244 | 65.5% | 0.1596% | 1.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00170 | -92.8% | 0.1581% | 1.9% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00206 | 74.6% | -0.1533% | -1.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00198 | 70.5% | -0.1398% | -1.7% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | -0.00238 | 56.7% | -0.1349% | -1.6% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00182 | 73.9% | 0.1341% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.03 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **29,346**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
