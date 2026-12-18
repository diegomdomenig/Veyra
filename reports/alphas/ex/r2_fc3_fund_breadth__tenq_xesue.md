# r2_fc3_fund_breadth__tenq_xesue

__tenq minus its cross-sectional fit on the rank of EPS SUE.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -47% / 11% / -2% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 2.20 |
| IC t-stat (Newey-West, 10 lags) | 6.31 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 6.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.19% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.66 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.72 | 0.65 |
| residual Sharpe after momentum and reversal | 0.60 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.65 |
| rank IC x 100 | 0.46 | 0.47 |
| IC t-stat | 6.31 | 6.14 |
| P&L t-stat, gross, unsmoothed | 2.21 | 1.95 |
| Sharpe, gross, best-net half-life | 0.69 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.60** | 0.15 | 0.01 | 0.25 |
| unsmoothed (h0) | 0.72 | 0.60 | 0.15 | 0.01 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.12 | 0.04 | 0.01 | -0.01 | -0.05 | 0.44 | -0.09 | 0.13 | 0.13 | -0.23 | -0.20 | -0.09 | -0.09 | 0.38 | 0.34 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 0.72 | 0.15% | 0.60% | 4.7% |
| 2 | 0.00 | 0.53 | 0.00% | 0.49% | 3.9% |
| 5 | -0.02 | 0.47 | -0.03% | 0.45% | 3.6% |
| 10 | 0.03 | 0.50 | 0.05% | 0.42% | 3.3% |
| 20 | 0.15 | 0.59 | 0.22% | 0.38% | 3.0% |
| 40 | 0.27 | 0.67 | 0.40% | 0.34% | 2.7% |
| 60 | 0.31 | 0.69 | 0.46% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.40 | 0.38 | 0.37 | 0.37 | 0.35 | 0.35 | 0.35 | 0.35 | 0.34 | 0.34 | 0.34 | 0.35 | 0.35 | 0.34 | 0.33 | 0.33 | 0.34 | 0.32 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.69 | 2.62 | 1.89 | 2.62 | 1.89 | 2.75 | 2.26 |
| 2013 | 0.22 | 0.96 | 0.08 | 0.96 | 0.08 | 0.52 | 0.02 |
| 2014 | 0.54 | 1.42 | 0.61 | 1.42 | 0.61 | 1.43 | 0.91 |
| 2015 | 0.55 | 0.78 | 0.10 | 0.78 | 0.10 | 1.12 | 0.68 |
| 2016 | 0.35 | -1.12 | -1.79 | -1.12 | -1.79 | -0.81 | -1.20 |
| 2017 | 1.03 | 3.14 | 2.51 | 3.14 | 2.51 | 2.34 | 2.00 |
| 2018 | 0.64 | 1.84 | 1.15 | 1.84 | 1.15 | 1.27 | 0.86 |
| 2019 | 0.01 | 0.33 | -0.39 | 0.33 | -0.39 | -1.29 | -1.75 |
| 2020 | -0.07 | -1.67 | -2.08 | -1.67 | -2.08 | -1.20 | -1.49 |
| 2021 | 0.60 | 1.45 | 0.92 | 1.45 | 0.92 | 2.10 | 1.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: -47% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.05% against 1.00%).
- Against the market: long side 0.90% a year (Sharpe 0.93), short side 0.09% (Sharpe 0.11; positive = its names lagged the market); long share 91%. Raw: long 8.77%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.31% | 0.41 | 0.32 |
| mid | 44% | 0.44% | 0.57 | 0.33 |
| high | 25% | 0.25% | 0.36 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.058% | -5.9% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.054% | 5.4% | 985 |
| NFLX@2004-01-02 | NFLX | -0.038% | -3.8% | 2517 |
| ADPT@2014-06-25 | ADPT | 0.029% | 3.0% | 442 |
| SM@2004-01-02 | SM | -0.029% | -3.0% | 2307 |
| REGN@2004-01-02 | REGN | -0.029% | -2.9% | 2517 |
| TWOU@2014-03-28 | TWOU | 0.028% | 2.8% | 1595 |
| EBIX@2004-01-02 | EBIX | -0.027% | -2.7% | 2465 |
| MED@2004-01-02 | MED | 0.027% | 2.7% | 2465 |
| IMGN@2004-01-02 | IMGN | 0.026% | 2.6% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00133 | 172.2% | 0.2290% | 2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00121 | 134.8% | -0.1631% | -1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00138 | 103.9% | -0.1438% | -1.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00119 | 120.1% | 0.1434% | 1.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00086 | 130.4% | -0.1122% | -1.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00120 | 92.7% | -0.1115% | -1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00073 | 151.2% | 0.1103% | 1.1% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00115 | 92.8% | -0.1064% | -1.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00111 | -92.8% | 0.1027% | 1.0% | yes |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.00135 | -73.5% | -0.0994% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.50 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **22,598**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
