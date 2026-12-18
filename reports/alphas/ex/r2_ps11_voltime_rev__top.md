# r2_ps11_voltime_rev__top

PS11 main within the more liquid half.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.66 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.01 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.70 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.56 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 18.2% |
| cost-model cost a year | 3.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.42% / 1.59% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.71 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.95 | 0.71 |
| residual Sharpe after momentum and reversal | 0.66 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.73 |
| rank IC x 100 | 0.18 | 0.26 |
| IC t-stat | 1.70 | 1.92 |
| P&L t-stat, gross, unsmoothed | 2.56 | 2.10 |
| Sharpe, gross, best-net half-life | 0.80 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.00 |
| best-net half-life | 10 | 10 |
| style R² | 0.53 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.98 | **0.66** | -0.04 | 0.83 | 0.76 |
| unsmoothed (h0) | 0.95 | 0.57 | -0.00 | 0.82 | 0.81 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.34 | 0.04 | -0.12 | 0.09 | 0.26 | -0.29 | -0.57 | -0.10 | -0.26 | 0.18 | 0.26 | 0.19 | 0.18 | -0.05 | 0.53 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.29 | 0.95 | -4.43% | 7.45% | 59.1% |
| 2 | -0.30 | 0.98 | -1.05% | 4.30% | 34.1% |
| 5 | 0.01 | 0.92 | 0.04% | 3.07% | 24.4% |
| 10 | 0.12 | 0.80 | 0.46% | 2.30% | 18.2% |
| 20 | 0.05 | 0.54 | 0.20% | 1.68% | 13.3% |
| 40 | -0.10 | 0.25 | -0.41% | 1.22% | 9.6% |
| 60 | -0.20 | 0.08 | -0.90% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.17 | 0.15 | 0.10 | 0.10 | 0.04 | -0.02 | -0.03 | -0.02 | 0.06 | 0.04 | -0.06 | -0.10 | -0.15 | -0.06 | -0.01 | -0.02 | 0.02 | -0.07 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 1.32 | -1.04 | 1.78 | -2.60 | 1.80 | 0.74 |
| 2013 | 0.58 | 2.64 | -0.00 | 2.83 | -2.05 | 1.48 | 0.29 |
| 2014 | -0.02 | -0.01 | -1.84 | -0.58 | -4.37 | -0.87 | -1.74 |
| 2015 | 0.13 | 0.22 | -1.35 | 0.80 | -2.26 | -0.63 | -1.37 |
| 2016 | 0.03 | 0.96 | -0.84 | 0.66 | -2.36 | 1.81 | 0.84 |
| 2017 | 0.31 | 1.99 | -0.33 | 1.58 | -2.48 | 1.50 | 0.31 |
| 2018 | 0.12 | 0.81 | -1.14 | 0.63 | -2.74 | 0.24 | -0.71 |
| 2019 | -0.20 | 0.98 | -0.65 | -0.07 | -2.96 | 2.20 | 1.29 |
| 2020 | 0.59 | 1.53 | 0.92 | 2.10 | 1.05 | 0.88 | 0.55 |
| 2021 | 0.09 | 0.95 | 0.01 | 0.53 | -1.11 | 1.18 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.98

- Top 1% of name-days: 56% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 3.52% against 3.50%).
- Against the market: long side 1.71% a year (Sharpe 0.67), short side 1.78% (Sharpe 0.75; positive = its names lagged the market); long share 49%. Raw: long 9.59%, short -6.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.21 | 0.00 |
| mid | 40% | 1.39% | 1.01 | 0.34 |
| high | 60% | 2.10% | 0.80 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPN@2004-01-02 | SPN | 0.049% | 1.4% | 1761 |
| TDSC@2004-01-02 | DDD | -0.049% | -1.4% | 2273 |
| CLF@2004-01-02 | CLF | -0.040% | -1.1% | 2219 |
| X@2004-01-02 | X | -0.039% | -1.1% | 2517 |
| PCG@2004-01-02 | PCG | 0.039% | 1.1% | 2517 |
| HOC@2004-01-02 | HFC | -0.039% | -1.1% | 2517 |
| DXC@2017-04-03 | DXC | -0.039% | -1.1% | 945 |
| VRX@2004-01-02 | BHC | 0.037% | 1.1% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.037% | -1.1% | 2305 |
| LBTYK@2005-09-07 | LBTYK | 0.037% | 1.0% | 1822 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00248 | 108.0% | -0.2673% | -0.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00251 | -84.5% | 0.2124% | 0.6% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00103 | 199.7% | -0.2066% | -0.6% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00272 | 65.5% | -0.1783% | -0.5% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00242 | 73.1% | 0.1767% | 0.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00172 | 97.6% | 0.1683% | 0.5% |  |
| 2021-03-08 | GME@2004-01-02 | GME | -0.00382 | 41.2% | -0.1576% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00117 | 134.8% | -0.1572% | -0.5% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00299 | -51.9% | 0.1552% | 0.4% |  |
| 2016-10-06 | ALNY@2004-05-28 | ALNY | 0.00313 | -48.5% | -0.1520% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.95

- Top 1% of name-days: 47% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 3.31% against 3.27%).
- Against the market: long side 1.67% a year (Sharpe 0.68), short side 1.60% (Sharpe 0.67; positive = its names lagged the market); long share 51%. Raw: long 9.55%, short -6.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 35% | 1.14% | 0.84 | 0.34 |
| high | 65% | 2.13% | 0.86 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.092% | -2.8% | 2249 |
| VRX@2004-01-02 | BHC | 0.067% | 2.1% | 2517 |
| CAKE@2004-01-02 | CAKE | 0.047% | 1.4% | 2445 |
| PBCT@2007-05-14 | PBCT | 0.046% | 1.4% | 2517 |
| FLT@2010-12-15 | FLT | 0.046% | 1.4% | 2341 |
| SPN@2004-01-02 | SPN | 0.043% | 1.3% | 1581 |
| CLF@2004-01-02 | CLF | -0.042% | -1.3% | 2219 |
| CRZO@2004-01-02 |  | 0.040% | 1.2% | 2007 |
| SCTY@2012-12-13 |  | -0.038% | -1.2% | 749 |
| PCG@2004-01-02 | PCG | 0.038% | 1.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00244 | 108.0% | -0.2631% | -0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00117 | 199.7% | -0.2328% | -0.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00198 | 103.9% | -0.2056% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00062 | 295.4% | 0.1840% | 0.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00216 | -84.5% | 0.1828% | 0.6% | yes |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00179 | 97.6% | 0.1747% | 0.5% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00329 | -51.9% | 0.1707% | 0.5% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00201 | 77.5% | 0.1561% | 0.5% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00213 | 73.1% | 0.1557% | 0.5% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00245 | 62.1% | -0.1523% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.17 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **9,634**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
