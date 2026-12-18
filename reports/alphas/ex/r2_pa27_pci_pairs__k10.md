# r2_pa27_pci_pairs__k10

PA27 with each stock's 10 best pairs.

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.10 / 1.10 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.82 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 11% / 9% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.43 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -1.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.63 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.29% / -0.47% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.84 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.84 | 0.84 |
| residual Sharpe after momentum and reversal | 1.10 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.81 |
| rank IC x 100 | -0.18 | -0.22 |
| IC t-stat | -1.43 | -1.54 |
| P&L t-stat, gross, unsmoothed | 2.32 | 2.42 |
| Sharpe, gross, best-net half-life | 0.30 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.22 |
| best-net half-life | 40 | 40 |
| style R² | 0.73 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **1.10** | -0.32 | 0.31 | 0.60 |
| unsmoothed (h0) | 0.84 | 1.10 | -0.32 | 0.31 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.19 | -0.15 | -0.03 | 0.04 | 0.05 | -0.80 | -0.01 | -0.34 | -0.25 | 0.33 | 0.34 | 0.24 | 0.26 | -0.29 | 0.73 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | 0.84 | -1.52% | 3.29% | 26.1% |
| 2 | -0.08 | 0.67 | -0.20% | 1.57% | 12.5% |
| 5 | -0.08 | 0.49 | -0.18% | 1.12% | 8.9% |
| 10 | -0.05 | 0.41 | -0.11% | 0.88% | 7.0% |
| 20 | 0.00 | 0.34 | 0.00% | 0.66% | 5.2% |
| 40 | 0.03 | 0.30 | 0.09% | 0.50% | 4.0% |
| 60 | 0.01 | 0.25 | 0.04% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.19 | -0.21 | -0.25 | -0.24 | -0.22 | -0.22 | -0.24 | -0.27 | -0.25 | -0.24 | -0.29 | -0.29 | -0.32 | -0.32 | -0.30 | -0.32 | -0.30 | -0.34 | -0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 2.05 | 0.44 | 2.05 | 0.44 | 1.04 | 0.79 |
| 2013 | -0.12 | 1.02 | -2.20 | 1.02 | -2.20 | 0.61 | 0.09 |
| 2014 | -0.22 | 0.20 | -2.69 | 0.20 | -2.69 | 0.81 | 0.32 |
| 2015 | -0.92 | -1.21 | -3.25 | -1.21 | -3.25 | -1.45 | -1.80 |
| 2016 | 0.16 | 1.55 | -0.44 | 1.55 | -0.44 | 1.18 | 0.84 |
| 2017 | 0.18 | 2.16 | -0.50 | 2.16 | -0.50 | 0.52 | 0.08 |
| 2018 | -0.89 | -1.56 | -4.05 | -1.56 | -4.05 | -1.07 | -1.51 |
| 2019 | -0.08 | 0.66 | -0.98 | 0.66 | -0.98 | 1.17 | 0.88 |
| 2020 | 0.14 | 1.86 | 1.16 | 1.86 | 1.16 | 0.46 | 0.31 |
| 2021 | -0.24 | 0.84 | -0.74 | 0.84 | -0.74 | -0.13 | -0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: 78% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 1.95% against 2.02%).
- Against the market: long side 1.42% a year (Sharpe 0.85), short side 0.60% (Sharpe 0.38; positive = its names lagged the market); long share 71%. Raw: long 9.31%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.87% | 0.95 | 0.29 |
| mid | 23% | 0.47% | 0.45 | 0.33 |
| high | 34% | 0.68% | 0.56 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.067% | 3.3% | 1260 |
| SAH@2004-01-02 | SAH | 0.039% | 2.0% | 2310 |
| X@2004-01-02 | X | -0.038% | -1.9% | 2461 |
| ADNT@2016-10-31 | ADNT | -0.037% | -1.8% | 730 |
| CNO@2004-01-02 | CNO | 0.037% | 1.8% | 2475 |
| CENX@2004-01-02 | CENX | 0.037% | 1.8% | 1254 |
| PBYI@2012-10-19 | PBYI | 0.036% | 1.8% | 927 |
| RRR@2016-04-27 | RRR | -0.036% | -1.8% | 960 |
| TGI@2004-01-02 | TGI | 0.036% | 1.8% | 1345 |
| MUR@2004-01-02 | MUR | 0.035% | 1.7% | 2294 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00131 | 295.4% | 0.3864% | 1.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00223 | 119.6% | 0.2667% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00073 | 230.9% | 0.1682% | 0.8% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00194 | -82.8% | 0.1603% | 0.8% | yes |
| 2020-04-06 | ERI@2014-09-22 | ERI | -0.00400 | 38.1% | -0.1524% | -0.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00158 | 92.6% | -0.1468% | -0.7% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00172 | 83.0% | 0.1428% | 0.7% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.00195 | 72.0% | 0.1403% | 0.7% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | -0.00209 | 66.3% | -0.1386% | -0.7% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | -0.00204 | 66.0% | -0.1349% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.13 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **67,573**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
