# r2_nw19_news_day_momentum__flip

Catalogue score reversed: z(QMOM) - z(NMOM) within size half (the no-news part of the past year's return continues, the news-day part does not).

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -133% / 16% / -16% |
| rank IC (1 session ahead), mean | 0.0069 |
| IC information ratio, annualised | 2.21 |
| IC t-stat (Newey-West, 10 lags) | 7.40 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0069 / 7.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | 0.00 |
| annual return, net of 5 bps | 0.74% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / 0.71% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.57 | 0.62 |
| residual Sharpe after momentum and reversal | 0.45 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.72 |
| rank IC x 100 | 0.69 | 0.81 |
| IC t-stat | 7.40 | 7.39 |
| P&L t-stat, gross, unsmoothed | 1.74 | 1.86 |
| Sharpe, gross, best-net half-life | 0.52 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.34 |
| best-net half-life | 20 | 20 |
| style R² | 0.38 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.57 | **0.45** | 0.34 | -0.01 | 0.33 |
| unsmoothed (h0) | 0.57 | 0.45 | 0.34 | -0.01 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.07 | -0.08 | 0.02 | 0.01 | -0.23 | 0.52 | 0.02 | 0.21 | 0.19 | -0.19 | -0.19 | -0.07 | -0.11 | 0.11 | 0.38 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.57 | 0.08% | 1.24% | 9.8% |
| 2 | 0.20 | 0.54 | 0.54% | 0.67% | 5.3% |
| 5 | 0.20 | 0.48 | 0.54% | 0.52% | 4.1% |
| 10 | 0.18 | 0.44 | 0.50% | 0.45% | 3.5% |
| 20 | 0.28 | 0.52 | 0.74% | 0.40% | 3.1% |
| 40 | 0.24 | 0.48 | 0.65% | 0.36% | 2.9% |
| 60 | 0.22 | 0.45 | 0.58% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.69 | 0.67 | 0.66 | 0.67 | 0.65 | 0.65 | 0.65 | 0.66 | 0.66 | 0.66 | 0.66 | 0.63 | 0.65 | 0.66 | 0.65 | 0.65 | 0.64 | 0.65 | 0.63 | 0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 1.14 | 0.36 | 1.14 | 0.36 | 1.36 | 1.01 |
| 2013 | 0.48 | 0.24 | -0.60 | 0.24 | -0.60 | 0.03 | -0.32 |
| 2014 | 0.48 | 0.03 | -0.83 | 0.03 | -0.83 | -0.52 | -0.88 |
| 2015 | 1.12 | 2.89 | 2.37 | 2.89 | 2.37 | 2.81 | 2.59 |
| 2016 | 0.73 | 0.90 | 0.36 | 0.90 | 0.36 | 0.55 | 0.30 |
| 2017 | 0.65 | 0.93 | 0.23 | 0.93 | 0.23 | 0.48 | 0.17 |
| 2018 | 0.98 | 1.06 | 0.49 | 1.06 | 0.49 | 1.15 | 0.88 |
| 2019 | 0.54 | 0.40 | -0.08 | 0.40 | -0.08 | 0.13 | -0.08 |
| 2020 | 0.50 | -1.17 | -1.60 | -1.17 | -1.60 | -0.68 | -0.88 |
| 2021 | 0.83 | 0.24 | -0.15 | 0.24 | -0.15 | 0.30 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.57

- Top 1% of name-days: -133% of the gross P&L (16% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.70% against 1.57%).
- Against the market: long side 0.57% a year (Sharpe 0.21), short side 0.92% (Sharpe 0.32; positive = its names lagged the market); long share 38%. Raw: long 8.44%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.59% | 0.56 | 0.15 |
| mid | 46% | 0.71% | 0.48 | 0.33 |
| high | 17% | 0.26% | 0.15 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.154% | -9.8% | 2285 |
| NVAX@2004-01-02 | NVAX | -0.127% | -8.1% | 985 |
| PTCT@2013-06-20 | PTCT | 0.110% | 7.0% | 1820 |
| MRNA@2018-12-07 | MRNA | -0.101% | -6.5% | 525 |
| SHOP@2015-05-21 | SHOP | 0.098% | 6.2% | 1407 |
| CLVS@2011-11-16 | CLVS | 0.080% | 5.1% | 1896 |
| NTNX@2016-09-30 | NTNX | -0.079% | -5.0% | 1070 |
| DXCM@2005-04-14 | DXCM | 0.079% | 5.0% | 1876 |
| MNK@2013-07-01 | MNK | -0.078% | -5.0% | 1302 |
| VRX@2004-01-02 | BHC | -0.074% | -4.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00319 | 134.8% | -0.4303% | -2.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00188 | 199.7% | -0.3754% | -2.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00420 | 87.3% | -0.3663% | -2.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00216 | 168.1% | -0.3631% | -2.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00346 | 98.0% | -0.3395% | -2.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00275 | 120.1% | 0.3299% | 2.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00462 | 68.6% | 0.3171% | 2.0% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00419 | 74.6% | 0.3127% | 2.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00288 | 103.9% | -0.2995% | -1.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00308 | 95.9% | -0.2957% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.73 | 0.72 | 0.68 |

## Trials

Trials in this window, every evaluation counted: **70,954**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
