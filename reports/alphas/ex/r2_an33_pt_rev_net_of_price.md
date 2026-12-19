# r2_an33_pt_rev_net_of_price

Target change beyond the price move (Benzinga analyst items, route (c): old target = the same broker's previous valid target within 400 days): e = ln(T / T0) - ln(P[k-1] / P[k0-1]), the change in the broker's stated upside; mean of e over the company's items known in the last 42 sessions, latest per broker; no position without one; gated z.

Family AN, catalogue idea AN33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.83 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 23% / 14% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.29 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.53 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 1.77% |
| daily turnover | 5.1% |
| cost-model cost a year | 2.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / 1.51% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.94 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | 0.83 | 0.90 |
| residual Sharpe after momentum and reversal | 0.81 | 1.02 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.99 |
| rank IC x 100 | 0.06 | 0.12 |
| IC t-stat | 1.29 | 2.21 |
| P&L t-stat, gross, unsmoothed | 2.53 | 2.90 |
| Sharpe, gross, best-net half-life | 0.77 | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.74 |
| best-net half-life | 20 | 20 |
| style R² | 0.05 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.83 | **0.81** | -0.10 | 0.09 | 0.02 |
| unsmoothed (h0) | 0.83 | 0.81 | -0.10 | 0.09 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.13 | 0.01 | -0.00 | 0.02 | 0.01 | -0.16 | -0.06 | -0.08 | -0.12 | 0.03 | 0.11 | 0.07 | 0.07 | -0.03 | 0.05 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.37 | 0.83 | 1.59% | 1.70% | 13.5% |
| 2 | 0.40 | 0.74 | 1.67% | 1.18% | 9.4% |
| 5 | 0.43 | 0.74 | 1.68% | 0.95% | 7.6% |
| 10 | 0.47 | 0.76 | 1.73% | 0.79% | 6.3% |
| 20 | 0.51 | 0.77 | 1.77% | 0.64% | 5.1% |
| 40 | 0.40 | 0.66 | 1.18% | 0.51% | 4.1% |
| 60 | 0.33 | 0.59 | 0.92% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.05 | 0.08 | 0.07 | 0.04 | 0.07 | 0.06 | 0.04 | 0.04 | 0.02 | 0.02 | 0.03 | 0.03 | 0.02 | 0.04 | 0.04 | 0.05 | 0.05 | 0.03 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.62 | 0.12 | 0.62 | 0.12 | 0.51 | 0.21 |
| 2013 | 0.23 | -0.02 | -0.86 | -0.02 | -0.86 | -0.71 | -1.18 |
| 2014 | 0.02 | 1.68 | 1.24 | 1.68 | 1.24 | 0.90 | 0.65 |
| 2015 | 0.21 | 1.65 | 1.21 | 1.65 | 1.21 | 0.37 | 0.10 |
| 2016 | -0.06 | -0.14 | -0.53 | -0.14 | -0.53 | -0.42 | -0.66 |
| 2017 | 0.09 | 0.82 | 0.54 | 0.82 | 0.54 | 1.96 | 1.79 |
| 2018 | -0.06 | 0.54 | 0.03 | 0.54 | 0.03 | 2.57 | 2.36 |
| 2019 | 0.24 | 0.60 | -0.05 | 0.60 | -0.05 | 0.26 | -0.10 |
| 2020 | -0.06 | 2.11 | 1.49 | 2.11 | 1.49 | -0.27 | -0.61 |
| 2021 | -0.04 | 0.87 | 0.25 | 0.87 | 0.25 | 0.57 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.83

- Top 1% of name-days: 81% of the gross P&L (23% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 3.41% against 3.53%).
- Against the market: long side 2.37% a year (Sharpe 0.62), short side 1.15% (Sharpe 0.31; positive = its names lagged the market); long share 67%. Raw: long 10.04%, short -6.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.47% | 0.20 | 0.15 |
| mid | 25% | 0.88% | 0.29 | 0.30 |
| high | 62% | 2.18% | 0.80 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMER@2009-10-08 | OMER | -0.410% | -11.6% | 222 |
| NKTR@2004-01-02 | NKTR | 0.373% | 10.5% | 687 |
| SOLR@2008-07-24 |  | 0.291% | 8.2% | 155 |
| NCMI@2007-02-08 | NCMI | 0.290% | 8.2% | 305 |
| ATW@2004-01-02 | ATW | -0.228% | -6.5% | 402 |
| AERI@2013-10-25 | AERI | -0.222% | -6.3% | 425 |
| FOSL@2004-01-02 | FOSL | 0.210% | 6.0% | 316 |
| ZONA@2004-01-02 | RPRX | 0.206% | 5.8% | 104 |
| BKHM@2004-09-20 | OCLR | -0.202% | -5.7% | 42 |
| CLVS@2011-11-16 | CLVS | 0.190% | 5.4% | 349 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-02 | BKHM@2004-09-20 | OCLR | 0.10811 | -25.7% | -2.7770% | -7.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01946 | -92.8% | 1.8055% | 5.1% | yes |
| 2017-06-13 | OMER@2009-10-08 | OMER | -0.12327 | 14.5% | -1.7877% | -5.1% |  |
| 2017-05-05 | NCMI@2007-02-08 | NCMI | -0.06805 | -26.1% | 1.7739% | 5.0% |  |
| 2017-11-10 | FOSL@2004-01-02 | FOSL | 0.09668 | 16.2% | 1.5660% | 4.4% |  |
| 2017-06-14 | OMER@2009-10-08 | OMER | -0.12487 | 12.2% | -1.5242% | -4.3% |  |
| 2017-06-27 | OMER@2009-10-08 | OMER | -0.15566 | -9.4% | 1.4568% | 4.1% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | -0.02619 | 55.4% | -1.4500% | -4.1% |  |
| 2017-06-12 | OMER@2009-10-08 | OMER | -0.11995 | 11.8% | -1.4200% | -4.0% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.01627 | 87.0% | 1.4151% | 4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.08 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **91,667**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
