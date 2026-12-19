# r2_in80_dual_insider_relative__diff

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 63; the other companies in another 2-digit SIC only (variant c); score = sum of rel over owners (0 for names without one).

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.04** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.11 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.11 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1809% / 18% / -130% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 77% |
| event IC (scored names only), mean / t-stat | -0.0021 / -2.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.12 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.83 |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / -0.52% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.04 | 0.22 |
| residual Sharpe after momentum and reversal | 0.11 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.24 |
| rank IC x 100 | 0.18 | 0.06 |
| IC t-stat | 1.84 | 0.75 |
| P&L t-stat, gross, unsmoothed | 0.12 | 0.69 |
| Sharpe, gross, best-net half-life | -0.14 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 | -0.27 |
| best-net half-life | 40 | 60 |
| style R² | 0.24 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.04 | **0.11** | -0.10 | 0.03 | 0.14 |
| unsmoothed (h0) | 0.04 | 0.11 | -0.10 | 0.03 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.10 | -0.15 | -0.05 | 0.07 | -0.02 | -0.44 | -0.05 | -0.22 | -0.09 | 0.23 | 0.24 | 0.18 | 0.21 | -0.19 | 0.24 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | 0.04 | -1.04% | 0.84% | 6.7% |
| 2 | -0.77 | -0.07 | -0.97% | 0.63% | 5.0% |
| 5 | -0.78 | -0.16 | -0.99% | 0.55% | 4.3% |
| 10 | -0.76 | -0.18 | -0.96% | 0.48% | 3.8% |
| 20 | -0.69 | -0.15 | -0.86% | 0.42% | 3.3% |
| 40 | -0.63 | -0.14 | -0.77% | 0.35% | 2.8% |
| 60 | -0.65 | -0.18 | -0.80% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.17 | 0.17 | 0.16 | 0.17 | 0.15 | 0.16 | 0.16 | 0.15 | 0.14 | 0.17 | 0.19 | 0.20 | 0.17 | 0.17 | 0.18 | 0.18 | 0.19 | 0.21 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 0.29 | -0.73 | 0.29 | -0.73 | -0.11 | -0.70 |
| 2013 | 0.17 | 0.22 | -0.91 | 0.22 | -0.91 | -1.53 | -2.14 |
| 2014 | 0.05 | 1.17 | 0.12 | 1.17 | 0.12 | -0.42 | -1.04 |
| 2015 | 0.36 | -0.05 | -1.03 | -0.05 | -1.03 | -0.45 | -0.97 |
| 2016 | -0.20 | -0.87 | -1.81 | -0.87 | -1.81 | 0.04 | -0.49 |
| 2017 | 0.32 | 0.90 | -0.09 | 0.90 | -0.09 | 0.71 | 0.16 |
| 2018 | 0.04 | 0.78 | -0.13 | 0.78 | -0.13 | 0.38 | -0.22 |
| 2019 | 0.49 | -0.45 | -1.21 | -0.45 | -1.21 | 0.44 | 0.01 |
| 2020 | 0.24 | 0.02 | -0.60 | 0.02 | -0.60 | -0.26 | -0.64 |
| 2021 | 0.13 | -1.00 | -1.78 | -1.00 | -1.78 | -0.35 | -0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.04

- Top 1% of name-days: 1809% of the gross P&L (18% of the absolute contributions); top 10 names: -130%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.14% against 0.05%).
- Against the market: long side 0.44% a year (Sharpe 0.36), short side -0.39% (Sharpe -0.36; positive = its names lagged the market); long share 894%. Raw: long 8.32%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -253% | -0.12% | -0.15 | 0.24 |
| mid | 272% | 0.13% | 0.15 | 0.31 |
| high | 81% | 0.04% | 0.04 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.107% | -222.6% | 2285 |
| BE@2018-07-25 | BE | 0.046% | 96.5% | 547 |
| OIS@2004-01-02 | OIS | 0.046% | 96.5% | 2075 |
| BYD@2004-01-02 | BYD | -0.046% | -95.5% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.046% | -95.0% | 2517 |
| AXK@2004-01-02 | AXDX | 0.044% | 91.6% | 1302 |
| ROKU@2017-09-28 | ROKU | -0.040% | -83.3% | 819 |
| TDCw@2007-09-12 | TDC | 0.039% | 81.3% | 2517 |
| OMI@2004-01-02 | OMI | 0.039% | 80.3% | 2367 |
| IRTC@2016-10-20 | IRTC | -0.038% | -79.9% | 1048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00273 | 134.8% | -0.3677% | -76.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00273 | 92.7% | -0.2532% | -52.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00240 | 103.9% | -0.2498% | -52.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00210 | 88.3% | 0.1853% | 38.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00248 | 67.9% | -0.1682% | -35.1% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00199 | -81.4% | -0.1617% | -33.7% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00202 | 74.6% | -0.1506% | -31.4% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00240 | -60.0% | 0.1440% | 30.0% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00277 | 51.1% | -0.1417% | -29.5% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00172 | 81.4% | 0.1402% | 29.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.15 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **88,853**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
