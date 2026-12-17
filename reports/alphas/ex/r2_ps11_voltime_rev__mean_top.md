# r2_ps11_voltime_rev__mean_top

__mean within the more liquid half.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.52 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.64 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.08 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 17.0% |
| cost-model cost a year | 2.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.43% / 1.48% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.72 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.99 | 0.72 |
| residual Sharpe after momentum and reversal | 0.72 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.73 |
| rank IC x 100 | 0.16 | 0.24 |
| IC t-stat | 1.52 | 1.80 |
| P&L t-stat, gross, unsmoothed | 2.64 | 2.06 |
| Sharpe, gross, best-net half-life | 0.77 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.01 |
| best-net half-life | 10 | 10 |
| style R² | 0.52 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.99 | **0.72** | 0.00 | 0.84 | 0.82 |
| unsmoothed (h0) | 0.99 | 0.72 | 0.00 | 0.84 | 0.82 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.34 | 0.05 | -0.13 | 0.08 | 0.23 | -0.30 | -0.56 | -0.12 | -0.25 | 0.15 | 0.26 | 0.19 | 0.07 | -0.07 | 0.52 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | 0.99 | -3.75% | 6.94% | 55.1% |
| 2 | -0.24 | 0.95 | -0.85% | 3.98% | 31.6% |
| 5 | 0.04 | 0.88 | 0.14% | 2.86% | 22.7% |
| 10 | 0.13 | 0.77 | 0.51% | 2.15% | 17.0% |
| 20 | 0.05 | 0.51 | 0.19% | 1.57% | 12.5% |
| 40 | -0.11 | 0.22 | -0.46% | 1.15% | 9.1% |
| 60 | -0.21 | 0.06 | -0.94% | 0.96% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.16 | 0.13 | 0.08 | 0.11 | 0.03 | -0.02 | -0.03 | -0.05 | 0.04 | 0.02 | -0.04 | -0.14 | -0.16 | -0.06 | 0.01 | 0.02 | 0.00 | -0.09 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 1.80 | -2.23 | 1.80 | -2.23 | 1.91 | 0.91 |
| 2013 | 0.50 | 2.52 | -1.95 | 2.52 | -1.95 | 1.41 | 0.30 |
| 2014 | -0.08 | -0.56 | -3.82 | -0.56 | -3.82 | -1.01 | -1.81 |
| 2015 | -0.08 | 0.55 | -2.22 | 0.55 | -2.22 | -0.76 | -1.46 |
| 2016 | 0.12 | 0.98 | -1.87 | 0.98 | -1.87 | 1.80 | 0.90 |
| 2017 | 0.39 | 1.97 | -1.76 | 1.97 | -1.76 | 1.52 | 0.39 |
| 2018 | 0.12 | 0.73 | -2.41 | 0.73 | -2.41 | 0.10 | -0.78 |
| 2019 | -0.22 | 0.08 | -2.53 | 0.08 | -2.53 | 2.20 | 1.35 |
| 2020 | 0.54 | 2.14 | 1.16 | 2.14 | 1.16 | 0.84 | 0.53 |
| 2021 | 0.12 | 0.55 | -0.96 | 0.55 | -0.96 | 1.23 | 0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.99

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 3.44% against 3.44%).
- Against the market: long side 1.73% a year (Sharpe 0.71), short side 1.72% (Sharpe 0.72; positive = its names lagged the market); long share 50%. Raw: long 9.58%, short -6.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 40% | 1.37% | 0.98 | 0.34 |
| high | 60% | 2.07% | 0.83 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.075% | -2.2% | 2248 |
| VRX@2004-01-02 | BHC | 0.055% | 1.6% | 2517 |
| CLF@2004-01-02 | CLF | -0.050% | -1.4% | 2219 |
| TDSC@2004-01-02 | DDD | -0.046% | -1.3% | 1795 |
| SPN@2004-01-02 | SPN | 0.042% | 1.2% | 1581 |
| FLT@2010-12-15 | FLT | 0.041% | 1.2% | 2339 |
| CAKE@2004-01-02 | CAKE | 0.041% | 1.2% | 2444 |
| AVII@2004-01-02 | SRPT | -0.040% | -1.2% | 2220 |
| PBCT@2007-05-14 | PBCT | 0.039% | 1.1% | 2517 |
| SCTY@2012-12-13 |  | -0.038% | -1.1% | 749 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00146 | 199.7% | -0.2919% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00092 | 295.4% | 0.2718% | 0.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00227 | -84.5% | 0.1920% | 0.6% | yes |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00137 | 140.1% | 0.1919% | 0.6% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00293 | -60.0% | 0.1759% | 0.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00179 | 97.6% | 0.1748% | 0.5% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00223 | 77.5% | 0.1731% | 0.5% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00333 | -51.9% | 0.1727% | 0.5% |  |
| 2021-03-08 | GME@2004-01-02 | GME | -0.00405 | 41.2% | -0.1668% | -0.5% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00217 | 73.1% | 0.1583% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.17 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **4,468**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
