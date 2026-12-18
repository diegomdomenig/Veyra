# r2_fc10_cash_vs_accrual_growth__ttm_h5_n50

__ttm held 5 sessions from the 10-Q, on sessions where at least 50 names have one.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.10** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.05 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.24 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 24% / 11% |
| rank IC (1 session ahead), mean | 0.0153 |
| IC information ratio, annualised | 2.60 |
| IC t-stat (Newey-West, 10 lags) | 5.96 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0152 / 5.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / -0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 7% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 1.00 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.71 | 0.93 |
| residual Sharpe after momentum and reversal | 1.05 | 0.95 |
| Sharpe, gross, returns clipped at ±30% | 1.24 | 1.11 |
| rank IC x 100 | 1.53 | 1.79 |
| IC t-stat | 5.96 | 6.75 |
| P&L t-stat, gross, unsmoothed | 2.57 | 3.25 |
| Sharpe, gross, best-net half-life | 0.52 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.10 | **1.05** | 0.12 | -0.00 | 0.04 |
| unsmoothed (h0) | 0.71 | 0.66 | 0.08 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | 0.01 | 0.05 | -0.05 | -0.04 | 0.25 | -0.00 | 0.16 | 0.04 | -0.18 | -0.12 | 0.07 | -0.08 | 0.16 | 0.12 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 0.71 | -2.39% | 4.78% | 37.9% |
| 2 | -0.55 | 0.73 | -1.77% | 3.98% | 31.6% |
| 5 | -0.29 | 1.00 | -0.84% | 3.55% | 28.2% |
| 10 | -0.12 | 1.10 | -0.31% | 2.99% | 23.7% |
| 20 | -0.76 | 0.34 | -1.49% | 1.91% | 15.2% |
| 40 | 0.13 | 0.48 | 0.24% | 0.40% | 3.1% |
| 60 | 0.19 | 0.52 | 0.36% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.53 | 1.09 | 0.98 | 0.60 | 0.95 | 0.50 | 0.69 | 0.67 | 0.68 | 0.79 | 0.87 | 0.93 | 0.81 | 0.75 | 0.79 | 0.51 | 0.47 | 0.27 | 0.31 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.04 | 1.98 | 0.88 | 1.33 | -0.43 | 0.34 | -0.16 |
| 2013 | 1.84 | 1.47 | -0.29 | 2.42 | -0.38 | -0.18 | -0.61 |
| 2014 | 1.98 | 0.59 | -0.85 | 1.46 | -0.66 | -0.64 | -1.00 |
| 2015 | 1.44 | -0.09 | -1.49 | -0.11 | -2.22 | 0.81 | 0.45 |
| 2016 | 2.60 | -0.65 | -2.01 | 2.80 | 0.81 | -0.25 | -0.58 |
| 2017 | 2.17 | 2.27 | 0.78 | 0.38 | -1.75 | 0.69 | 0.38 |
| 2018 | 1.37 | 1.30 | 0.16 | 1.26 | -0.20 | 1.91 | 1.63 |
| 2019 | 0.57 | 1.00 | -0.41 | -0.58 | -2.64 | -1.45 | -1.77 |
| 2020 | -0.52 | 0.49 | -0.38 | 0.12 | -0.62 | 1.39 | 1.08 |
| 2021 | 1.75 | 2.73 | 1.69 | 0.45 | -0.43 | 1.63 | 1.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.10

- Top 1% of name-days: 43% of the gross P&L (24% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.24 (return a year 3.20% against 2.90%).
- Against the market: long side 1.52% a year (Sharpe 0.54), short side 1.38% (Sharpe 0.50; positive = its names lagged the market); long share 53%. Raw: long 8.48%, short -5.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.94% | 0.57 | 0.28 |
| mid | 38% | 1.11% | 0.68 | 0.29 |
| high | 29% | 0.85% | 0.50 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| JCP@2004-01-02 | JCP | 0.269% | 9.3% | 479 |
| NAV@2004-01-02 |  | 0.217% | 7.5% | 703 |
| SPLK@2012-04-19 | SPLK | -0.179% | -6.2% | 790 |
| DOMO@2018-06-29 | DOMO | 0.175% | 6.0% | 170 |
| OXM@2004-01-02 | OXM | 0.136% | 4.7% | 833 |
| GCO@2004-01-02 | GCO | -0.114% | -3.9% | 807 |
| CRWD@2019-06-12 | CRWD | 0.104% | 3.6% | 157 |
| NMBL@2013-12-13 |  | -0.104% | -3.6% | 207 |
| INVN@2011-11-16 | INVN | -0.098% | -3.4% | 340 |
| TLYS@2012-05-04 | TLYS | -0.096% | -3.3% | 117 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-12 | DDS@2004-01-02 | DDS | -0.03155 | 27.0% | -0.8525% | -2.9% |  |
| 2021-01-14 | AVAV@2007-01-23 | AVAV | 0.02762 | 30.3% | 0.8363% | 2.9% |  |
| 2021-04-23 | ENRJ@2014-06-17 | UAVS | 0.04472 | 18.4% | 0.8215% | 2.8% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.01423 | 57.4% | -0.8170% | -2.8% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00951 | 81.1% | -0.7708% | -2.7% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04385 | -15.2% | 0.6656% | 2.3% |  |
| 2020-04-22 | LTD@2004-01-02 | LB | 0.04275 | -15.5% | -0.6629% | -2.3% |  |
| 2021-01-14 | GME@2004-01-02 | GME | -0.02269 | 27.1% | -0.6148% | -2.1% |  |
| 2020-01-13 | TLYS@2012-05-04 | TLYS | 0.02671 | -22.3% | -0.5946% | -2.1% |  |
| 2015-07-14 | VNCE@2013-11-22 | VNCE | 0.03000 | -18.7% | -0.5620% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.71

- Top 1% of name-days: -9% of the gross P&L (24% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.86% against 2.51%).
- Against the market: long side 2.18% a year (Sharpe 0.78), short side 0.32% (Sharpe 0.11; positive = its names lagged the market); long share 87%. Raw: long 4.27%, short -1.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.94% | 0.40 | 0.16 |
| mid | 49% | 1.23% | 0.57 | 0.16 |
| high | 13% | 0.33% | 0.17 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYTK@2004-04-29 | CYTK | -0.197% | -7.9% | 90 |
| PETS@2004-01-23 | PETS | -0.189% | -7.5% | 152 |
| LORL@2005-12-08 | LORL | 0.175% | 7.0% | 176 |
| KPTI@2013-11-06 | KPTI | -0.169% | -6.7% | 128 |
| BLNK@2018-02-14 | BLNK | 0.157% | 6.3% | 20 |
| CONN@2004-01-02 | CONN | 0.153% | 6.1% | 92 |
| CNST@2018-07-19 | CNST | 0.147% | 5.9% | 30 |
| ZIXI@2004-01-02 | ZIXI | -0.146% | -5.8% | 10 |
| HIBB@2004-01-02 | HIBB | 0.140% | 5.6% | 136 |
| ARNA@2004-01-02 | ARNA | 0.140% | 5.6% | 120 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.05786 | 58.4% | -3.3785% | -13.5% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.03377 | 46.8% | -1.5815% | -6.3% |  |
| 2021-06-03 | PETS@2004-01-23 | PETS | -0.05018 | -28.3% | 1.4218% | 5.7% |  |
| 2020-03-16 | AXSM@2015-11-19 | AXSM | 0.04704 | -29.9% | -1.4058% | -5.6% |  |
| 2020-03-18 | LORL@2005-12-08 | LORL | -0.05246 | -26.2% | 1.3744% | 5.5% |  |
| 2020-04-06 | DOCU@2018-04-27 | DOCU | -0.08802 | 14.1% | -1.2423% | -5.0% |  |
| 2020-03-16 | REGI@2012-01-19 | REGI | -0.04577 | -26.6% | 1.2174% | 4.9% |  |
| 2020-03-20 | AXSM@2015-11-19 | AXSM | 0.07112 | 17.1% | 1.2137% | 4.8% |  |
| 2018-03-20 | ARNA@2004-01-02 | ARNA | 0.03935 | 28.7% | 1.1288% | 4.5% |  |
| 2020-03-19 | AKBA@2014-03-20 | AKBA | -0.02942 | 34.9% | -1.0260% | -4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.92 | 2.07 | 1.47 |

## Trials

Trials in this window, every evaluation counted: **49,464**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
