# r2_pr2_lowrisk_short_leg_kink__smax_xlin

SMAX hinge after removing the linear SMAX percentile: convexity only.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.24** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.22 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.21 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -56% / 14% / 9% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 2.16 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 2.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / -0.03% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.38.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.37 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.04 | 0.12 |
| residual Sharpe after momentum and reversal | 0.22 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.47 |
| rank IC x 100 | 0.13 | 0.29 |
| IC t-stat | 2.16 | 4.52 |
| P&L t-stat, gross, unsmoothed | -0.11 | 0.40 |
| Sharpe, gross, best-net half-life | 0.24 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.24 | **0.22** | 0.08 | -0.03 | 0.05 |
| unsmoothed (h0) | -0.04 | 0.19 | -0.00 | -0.10 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.26 | 0.19 | -0.01 | -0.04 | -0.01 | 0.28 | 0.03 | 0.13 | -0.17 | -0.13 | -0.09 | -0.21 | -0.08 | 0.11 | 0.27 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.43 | -0.04 | -4.58% | 4.28% | 34.0% |
| 2 | -1.81 | 0.06 | -2.48% | 2.32% | 18.4% |
| 5 | -1.26 | 0.07 | -1.80% | 1.65% | 13.1% |
| 10 | -0.95 | 0.07 | -1.40% | 1.25% | 9.9% |
| 20 | -0.67 | 0.12 | -1.01% | 0.94% | 7.5% |
| 40 | -0.43 | 0.19 | -0.67% | 0.72% | 5.7% |
| 60 | -0.32 | 0.24 | -0.50% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.12 | 0.13 | 0.12 | 0.11 | 0.09 | 0.11 | 0.10 | 0.08 | 0.07 | 0.05 | 0.11 | 0.10 | 0.12 | 0.10 | 0.10 | 0.08 | 0.11 | 0.11 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | -1.28 | -2.00 | -0.03 | -4.35 | -1.28 | -2.00 |
| 2013 | -0.02 | 1.71 | 0.96 | 0.46 | -4.44 | 1.71 | 0.96 |
| 2014 | -0.15 | -0.42 | -1.07 | -1.17 | -5.94 | -0.42 | -1.07 |
| 2015 | 0.07 | -0.92 | -1.50 | -1.37 | -5.49 | -0.92 | -1.50 |
| 2016 | -0.07 | -0.04 | -0.68 | -0.68 | -4.36 | -0.04 | -0.68 |
| 2017 | 0.10 | 0.98 | 0.29 | -0.33 | -4.60 | 0.98 | 0.29 |
| 2018 | 0.51 | -0.33 | -0.85 | 0.77 | -3.04 | -0.33 | -0.85 |
| 2019 | 0.37 | 1.29 | 0.64 | 1.35 | -2.28 | 1.29 | 0.64 |
| 2020 | 0.27 | 0.44 | 0.04 | -0.05 | -1.99 | 0.44 | 0.04 |
| 2021 | 0.16 | 1.00 | 0.54 | 0.34 | -2.81 | 1.00 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.24

- Top 1% of name-days: -56% of the gross P&L (14% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.32% against 0.38%).
- Against the market: long side 0.37% a year (Sharpe 0.34), short side -0.03% (Sharpe -0.04; positive = its names lagged the market); long share 109%. Raw: long 8.25%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.05% | 0.06 | 0.33 |
| mid | 40% | 0.15% | 0.17 | 0.33 |
| high | 46% | 0.18% | 0.24 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.060% | 15.7% | 985 |
| MRNA@2018-12-07 | MRNA | 0.036% | 9.3% | 479 |
| DVAX@2004-02-19 | DVAX | -0.035% | -9.1% | 1009 |
| ROKU@2017-09-28 | ROKU | -0.034% | -8.9% | 773 |
| APPN@2017-05-25 | APPN | 0.034% | 8.9% | 815 |
| ARCT@2017-11-16 | ARCT | 0.033% | 8.6% | 311 |
| AR@2013-10-10 | AR | -0.032% | -8.3% | 1421 |
| CCw@2015-06-19 | CC | 0.031% | 8.1% | 1339 |
| ARWR@2004-09-03 | ARWR | -0.030% | -7.9% | 1383 |
| ARNA@2004-01-02 | ARNA | -0.030% | -7.8% | 1614 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00157 | 230.9% | 0.3636% | 9.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00152 | 145.0% | 0.2207% | 5.8% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00264 | 64.4% | -0.1702% | -4.4% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.00360 | 45.9% | 0.1652% | 4.3% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00202 | 78.6% | -0.1591% | -4.2% |  |
| 2020-11-09 | ARCT@2017-11-16 | ARCT | 0.00348 | -45.4% | -0.1581% | -4.1% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00228 | 62.5% | 0.1427% | 3.7% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00221 | -62.9% | 0.1391% | 3.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00110 | 124.5% | -0.1367% | -3.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00088 | 151.2% | -0.1338% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: -314% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.04% against -0.05%).
- Against the market: long side 0.02% a year (Sharpe 0.02), short side -0.10% (Sharpe -0.12; positive = its names lagged the market); long share -22%. Raw: long 7.90%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -424% | 0.21% | 0.25 | 0.33 |
| mid | 228% | -0.11% | -0.15 | 0.33 |
| high | 296% | -0.15% | -0.22 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HA@2004-01-02 | HA | -0.031% | 63.8% | 2370 |
| ARCT@2017-11-16 | ARCT | 0.028% | -57.3% | 311 |
| ZGNX@2010-11-23 | ZGNX | -0.027% | 55.4% | 1528 |
| KPTI@2013-11-06 | KPTI | 0.027% | -54.8% | 1653 |
| EXPE@2005-08-09 | EXPE | -0.026% | 53.0% | 2470 |
| TTMI@2004-01-02 | TTMI | 0.026% | -52.5% | 2517 |
| MRNA@2018-12-07 | MRNA | 0.026% | -52.3% | 479 |
| GME@2004-01-02 | GME | -0.026% | 52.2% | 2285 |
| CARA@2014-01-31 | CARA | 0.025% | -51.3% | 1336 |
| ESPR@2013-06-26 | ESPR | -0.024% | 49.2% | 1716 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00107 | 230.9% | 0.2467% | -50.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00091 | 193.5% | -0.1762% | 35.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00090 | 172.2% | -0.1553% | 31.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00089 | 134.8% | -0.1197% | 24.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00113 | 103.9% | 0.1178% | -24.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00121 | 96.0% | 0.1164% | -23.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00129 | 85.3% | -0.1101% | 22.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00102 | 108.0% | 0.1098% | -22.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00089 | 120.1% | 0.1075% | -21.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00094 | 112.4% | -0.1057% | 21.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.18 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **9,088**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
