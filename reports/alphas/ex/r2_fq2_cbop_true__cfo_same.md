# r2_fq2_cbop_true__cfo_same

Control: (CFO + R&D) / assets a year earlier, only where the main score exists (is CFO's lead the measure or the larger sample?).

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.38** |
| Sharpe, gross, unsmoothed | 1.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.43 / 1.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.57 / 1.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -21% / 13% / 7% |
| rank IC (1 session ahead), mean | 0.0096 |
| IC information ratio, annualised | 2.76 |
| IC t-stat (Newey-West, 10 lags) | 8.31 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0096 / 8.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.06 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.12 |
| Sharpe, net, traded one session later | 1.04 |
| Sharpe, net of the cost model ($100M) | 0.78 |
| annual return, net of 5 bps | 2.57% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.94% / 1.22% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.38 | 0.67 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.38 | 0.67 |
| residual Sharpe after momentum and reversal | 1.43 | 0.95 |
| Sharpe, gross, returns clipped at ±30% | 1.57 | 0.80 |
| rank IC x 100 | 0.96 | 1.07 |
| IC t-stat | 8.31 | 6.97 |
| P&L t-stat, gross, unsmoothed | 4.06 | 2.00 |
| Sharpe, gross, best-net half-life | 1.38 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.12 | 0.50 |
| best-net half-life | 0 | 0 |
| style R² | 0.41 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.38 | **1.43** | 0.24 | -0.04 | 0.24 |
| unsmoothed (h0) | 1.38 | 1.43 | 0.24 | -0.04 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.19 | -0.04 | 0.08 | -0.00 | -0.06 | 0.40 | 0.06 | 0.28 | 0.14 | -0.27 | -0.35 | 0.08 | -0.32 | 0.27 | 0.41 | 1.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.12 | 1.38 | 2.57% | 0.36% | 2.8% |
| 2 | 1.04 | 1.29 | 2.39% | 0.32% | 2.5% |
| 5 | 1.00 | 1.24 | 2.29% | 0.30% | 2.4% |
| 10 | 0.98 | 1.22 | 2.24% | 0.29% | 2.3% |
| 20 | 0.97 | 1.20 | 2.19% | 0.28% | 2.3% |
| 40 | 0.96 | 1.20 | 2.17% | 0.28% | 2.2% |
| 60 | 0.96 | 1.19 | 2.15% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.96 | 0.93 | 0.91 | 0.90 | 0.88 | 0.88 | 0.87 | 0.87 | 0.87 | 0.85 | 0.85 | 0.84 | 0.84 | 0.84 | 0.83 | 0.84 | 0.84 | 0.83 | 0.82 | 0.82 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | -0.41 | -0.75 | -0.41 | -0.75 | -0.41 | -0.75 |
| 2013 | 0.10 | 0.05 | -0.36 | 0.05 | -0.36 | 0.05 | -0.36 |
| 2014 | 1.06 | 0.88 | 0.56 | 0.88 | 0.56 | 0.88 | 0.56 |
| 2015 | 1.11 | 2.53 | 2.22 | 2.53 | 2.22 | 2.53 | 2.22 |
| 2016 | 0.41 | 0.50 | 0.19 | 0.50 | 0.19 | 0.50 | 0.19 |
| 2017 | 1.32 | 1.15 | 0.86 | 1.15 | 0.86 | 1.15 | 0.86 |
| 2018 | 2.12 | 3.74 | 3.49 | 3.74 | 3.49 | 3.74 | 3.49 |
| 2019 | 0.19 | -1.24 | -1.53 | -1.24 | -1.53 | -1.24 | -1.53 |
| 2020 | 1.03 | 1.83 | 1.62 | 1.83 | 1.62 | 1.83 | 1.62 |
| 2021 | 2.08 | 3.15 | 2.94 | 3.15 | 2.94 | 3.15 | 2.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.38

- Top 1% of name-days: -21% of the gross P&L (13% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.57 (return a year 3.47% against 3.18%).
- Against the market: long side 1.94% a year (Sharpe 0.85), short side 1.22% (Sharpe 0.63; positive = its names lagged the market); long share 61%. Raw: long 9.81%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.15% | 1.07 | 0.33 |
| mid | 32% | 1.02% | 0.97 | 0.34 |
| high | 32% | 1.01% | 0.81 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.069% | 2.2% | 2424 |
| MED@2004-01-02 | MED | 0.067% | 2.1% | 2465 |
| GME@2004-01-02 | GME | -0.063% | -2.0% | 2285 |
| DPZ@2004-07-13 | DPZ | 0.055% | 1.7% | 2477 |
| ALNY@2004-05-28 | ALNY | -0.055% | -1.7% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.054% | -1.7% | 2469 |
| TASR@2004-01-02 | AXON | 0.053% | 1.7% | 2266 |
| FLGT@2016-09-29 | FLGT | 0.053% | 1.7% | 442 |
| TWP@2004-01-02 | TREX | 0.051% | 1.6% | 2372 |
| NTLA@2016-05-06 | NTLA | 0.050% | 1.6% | 1048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00148 | 295.4% | -0.4371% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00145 | 230.9% | 0.3343% | 1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00196 | 168.1% | -0.3300% | -1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00201 | 130.4% | 0.2628% | 0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00165 | 146.0% | 0.2414% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00132 | 170.8% | -0.2246% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00130 | 171.6% | -0.2236% | -0.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00214 | -92.8% | 0.1983% | 0.6% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00098 | 199.7% | 0.1965% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00102 | 193.5% | -0.1965% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.99 | 0.80 | 1.11 |

## Trials

Trials in this window, every evaluation counted: **53,580**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
