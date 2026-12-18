# r2_sh3_svr_band_decomposition__slow_vw_large

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; volume-weighted slow band, more liquid half only.

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.12** |
| Sharpe, gross, unsmoothed | 1.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.93 / 0.93 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.19 / 1.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 11% / 7% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.47 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 2.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.62 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.34 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 4.4% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 0.95% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.12 | 1.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.12 | 1.05 |
| residual Sharpe after momentum and reversal | 0.93 | 0.96 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 1.09 |
| rank IC x 100 | 0.13 | 0.13 |
| IC t-stat | 2.47 | 2.05 |
| P&L t-stat, gross, unsmoothed | 3.62 | 3.41 |
| Sharpe, gross, best-net half-life | 1.03 | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.49 |
| best-net half-life | 2 | 2 |
| style R² | 0.14 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.12 | **0.93** | 0.05 | 0.08 | 0.07 |
| unsmoothed (h0) | 1.12 | 0.93 | 0.05 | 0.08 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.11 | -0.05 | -0.05 | 0.04 | 0.05 | 0.10 | -0.24 | -0.01 | 0.13 | -0.05 | 0.03 | -0.00 | 0.06 | 0.05 | 0.14 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.39 | 1.12 | 0.57% | 0.82% | 6.5% |
| 2 | 0.47 | 1.03 | 0.68% | 0.55% | 4.4% |
| 5 | 0.46 | 0.96 | 0.66% | 0.45% | 3.6% |
| 10 | 0.43 | 0.88 | 0.60% | 0.39% | 3.1% |
| 20 | 0.40 | 0.83 | 0.56% | 0.34% | 2.7% |
| 40 | 0.38 | 0.78 | 0.53% | 0.31% | 2.4% |
| 60 | 0.35 | 0.74 | 0.48% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.11 | 0.10 | 0.09 | 0.10 | 0.09 | 0.10 | 0.09 | 0.08 | 0.05 | 0.06 | 0.04 | 0.04 | 0.04 | 0.04 | 0.05 | 0.04 | 0.03 | 0.02 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 3.15 | 2.13 | 3.15 | 2.13 | 2.96 | 2.22 |
| 2013 | 0.34 | 1.49 | 0.48 | 1.49 | 0.48 | 1.30 | 0.57 |
| 2014 | 0.50 | 2.50 | 1.52 | 2.50 | 1.52 | 2.13 | 1.42 |
| 2015 | 0.16 | 0.40 | -0.55 | 0.40 | -0.55 | 0.10 | -0.60 |
| 2016 | 0.18 | 1.41 | 0.65 | 1.41 | 0.65 | 1.39 | 0.81 |
| 2017 | 0.15 | 2.93 | 2.04 | 2.93 | 2.04 | 2.74 | 2.07 |
| 2018 | -0.15 | 0.86 | -0.00 | 0.86 | -0.00 | 0.91 | 0.24 |
| 2019 | -0.14 | 0.09 | -0.67 | 0.09 | -0.67 | 0.15 | -0.44 |
| 2020 | -0.06 | -0.54 | -0.95 | -0.54 | -0.95 | -0.63 | -0.97 |
| 2021 | -0.02 | 1.71 | 1.09 | 1.71 | 1.09 | 1.80 | 1.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.12

- Top 1% of name-days: 21% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 1.69% against 1.63%).
- Against the market: long side 0.68% a year (Sharpe 0.37), short side 1.00% (Sharpe 0.55; positive = its names lagged the market); long share 40%. Raw: long 8.51%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.07 | 0.00 |
| mid | 23% | 0.38% | 0.39 | 0.35 |
| high | 77% | 1.25% | 1.12 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.089% | -5.5% | 2517 |
| IMMU@2004-01-02 |  | 0.051% | 3.1% | 749 |
| MRO@2004-01-02 | MRO | 0.047% | 2.9% | 2452 |
| TCK@2006-06-29 | TECK | 0.040% | 2.4% | 2432 |
| X@2004-01-02 | X | 0.038% | 2.4% | 2517 |
| CPE@2004-01-02 | CPE | 0.034% | 2.1% | 1056 |
| OAS@2010-06-17 | OAS | 0.032% | 1.9% | 1907 |
| FOSL@2004-01-02 | FOSL | 0.031% | 1.9% | 1612 |
| IPOA@2017-09-29 | SPCE | -0.031% | -1.9% | 518 |
| NUS@2004-01-02 | NUS | -0.031% | -1.9% | 1767 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00097 | 295.4% | -0.2857% | -1.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00178 | 98.0% | 0.1741% | 1.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00155 | 108.0% | 0.1672% | 1.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00222 | 74.6% | -0.1653% | -1.0% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00187 | 87.0% | 0.1627% | 1.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00172 | -92.8% | -0.1593% | -1.0% | yes |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00195 | 71.9% | -0.1404% | -0.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00127 | 99.8% | 0.1267% | 0.8% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.00215 | 56.9% | 0.1226% | 0.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00142 | -84.5% | 0.1204% | 0.7% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | 0.07 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **26,126**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
