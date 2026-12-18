# r2_ps11_voltime_rev__mean_top

__mean within the more liquid half.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.62 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.63 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.08 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 17.0% |
| cost-model cost a year | 2.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.40% / 1.57% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.72 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.99 | 0.72 |
| residual Sharpe after momentum and reversal | 0.66 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.73 |
| rank IC x 100 | 0.17 | 0.25 |
| IC t-stat | 1.62 | 1.81 |
| P&L t-stat, gross, unsmoothed | 2.63 | 2.07 |
| Sharpe, gross, best-net half-life | 0.79 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.01 |
| best-net half-life | 10 | 10 |
| style R² | 0.52 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.99 | **0.66** | -0.00 | 0.84 | 0.82 |
| unsmoothed (h0) | 0.99 | 0.66 | -0.00 | 0.84 | 0.82 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.34 | 0.04 | -0.13 | 0.09 | 0.26 | -0.30 | -0.55 | -0.11 | -0.27 | 0.18 | 0.26 | 0.19 | 0.18 | -0.05 | 0.52 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | 0.99 | -3.76% | 6.94% | 55.1% |
| 2 | -0.22 | 0.96 | -0.79% | 3.98% | 31.6% |
| 5 | 0.06 | 0.90 | 0.21% | 2.86% | 22.7% |
| 10 | 0.15 | 0.79 | 0.58% | 2.15% | 17.0% |
| 20 | 0.06 | 0.53 | 0.25% | 1.57% | 12.5% |
| 40 | -0.10 | 0.23 | -0.41% | 1.15% | 9.1% |
| 60 | -0.21 | 0.07 | -0.92% | 0.96% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.17 | 0.14 | 0.09 | 0.11 | 0.03 | -0.01 | -0.02 | -0.04 | 0.04 | 0.01 | -0.04 | -0.13 | -0.16 | -0.07 | -0.00 | 0.01 | 0.00 | -0.09 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 1.73 | -2.30 | 1.73 | -2.30 | 1.90 | 0.91 |
| 2013 | 0.54 | 2.74 | -1.74 | 2.74 | -1.74 | 1.45 | 0.34 |
| 2014 | -0.04 | -0.56 | -3.84 | -0.56 | -3.84 | -1.02 | -1.83 |
| 2015 | -0.07 | 0.54 | -2.25 | 0.54 | -2.25 | -0.74 | -1.43 |
| 2016 | 0.14 | 0.87 | -1.97 | 0.87 | -1.97 | 1.74 | 0.84 |
| 2017 | 0.39 | 2.07 | -1.66 | 2.07 | -1.66 | 1.51 | 0.40 |
| 2018 | 0.10 | 0.77 | -2.35 | 0.77 | -2.35 | 0.18 | -0.70 |
| 2019 | -0.21 | 0.06 | -2.57 | 0.06 | -2.57 | 2.25 | 1.40 |
| 2020 | 0.54 | 2.14 | 1.16 | 2.14 | 1.16 | 0.87 | 0.56 |
| 2021 | 0.11 | 0.49 | -1.03 | 0.49 | -1.03 | 1.24 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.99

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 3.44% against 3.43%).
- Against the market: long side 1.66% a year (Sharpe 0.67), short side 1.77% (Sharpe 0.74; positive = its names lagged the market); long share 48%. Raw: long 9.54%, short -6.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 39% | 1.33% | 0.96 | 0.34 |
| high | 61% | 2.10% | 0.84 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.077% | -2.2% | 2249 |
| VRX@2004-01-02 | BHC | 0.054% | 1.6% | 2517 |
| CLF@2004-01-02 | CLF | -0.049% | -1.4% | 2219 |
| TDSC@2004-01-02 | DDD | -0.046% | -1.3% | 1798 |
| SPN@2004-01-02 | SPN | 0.042% | 1.2% | 1581 |
| FLT@2010-12-15 | FLT | 0.040% | 1.2% | 2341 |
| CAKE@2004-01-02 | CAKE | 0.040% | 1.2% | 2445 |
| PBCT@2007-05-14 | PBCT | 0.039% | 1.1% | 2517 |
| AVII@2004-01-02 | SRPT | -0.038% | -1.1% | 2224 |
| SCTY@2012-12-13 |  | -0.038% | -1.1% | 749 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00146 | 199.7% | -0.2921% | -0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00091 | 295.4% | 0.2701% | 0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00249 | 108.0% | -0.2693% | -0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00140 | 140.1% | 0.1964% | 0.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00228 | -84.5% | 0.1924% | 0.6% | yes |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00226 | 77.5% | 0.1754% | 0.5% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00292 | -60.0% | 0.1751% | 0.5% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00332 | -51.9% | 0.1719% | 0.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00175 | 97.6% | 0.1712% | 0.5% |  |
| 2021-03-08 | GME@2004-01-02 | GME | -0.00403 | 41.2% | -0.1659% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.16 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **9,368**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
