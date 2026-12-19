# r2_sh76_constraint_x_disagreement__min

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); the minimum of the two hinges in place of the product (catalogue variant).

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.13** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.26 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.14 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -277% / 13% / -30% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.17 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 67% |
| event IC (scored names only), mean / t-stat | -0.0105 / -5.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / -0.27% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.03 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.11 | -0.11 |
| residual Sharpe after momentum and reversal | 0.26 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.13 |
| rank IC x 100 | -0.02 | 0.33 |
| IC t-stat | -0.17 | 2.73 |
| P&L t-stat, gross, unsmoothed | -0.33 | -0.32 |
| Sharpe, gross, best-net half-life | 0.13 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.13 | **0.26** | -0.06 | -0.06 | 0.03 |
| unsmoothed (h0) | -0.11 | -0.03 | -0.05 | -0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.05 | -0.32 | -0.10 | 0.18 | -0.75 | -0.10 | 0.06 | -0.07 | 0.07 | 0.18 | 0.16 | 0.21 | 0.11 | -0.24 | 0.65 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | -0.11 | -1.64% | 1.20% | 9.5% |
| 2 | -0.62 | -0.10 | -1.18% | 0.75% | 5.9% |
| 5 | -0.48 | -0.05 | -0.93% | 0.59% | 4.7% |
| 10 | -0.39 | -0.02 | -0.79% | 0.50% | 4.0% |
| 20 | -0.31 | 0.02 | -0.64% | 0.42% | 3.4% |
| 40 | -0.20 | 0.08 | -0.44% | 0.37% | 2.9% |
| 60 | -0.15 | 0.13 | -0.32% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.02 | -0.01 | -0.01 | -0.00 | 0.01 | 0.01 | 0.01 | -0.01 | 0.01 | 0.01 | 0.01 | -0.01 | 0.00 | 0.01 | 0.01 | -0.01 | 0.00 | 0.01 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.50 | 0.19 | 1.54 | 0.63 | 0.50 | 0.19 |
| 2013 | 0.19 | 0.06 | -0.27 | 0.30 | -0.71 | 0.06 | -0.27 |
| 2014 | -0.39 | 0.91 | 0.61 | 0.73 | -0.22 | 0.91 | 0.61 |
| 2015 | -0.06 | 2.33 | 1.99 | 0.88 | -0.14 | 2.33 | 1.99 |
| 2016 | 0.29 | 1.62 | 1.28 | 0.95 | -0.02 | 1.62 | 1.28 |
| 2017 | -0.05 | -0.12 | -0.45 | -0.22 | -1.08 | -0.12 | -0.45 |
| 2018 | -0.19 | -1.03 | -1.36 | -0.59 | -1.55 | -1.03 | -1.36 |
| 2019 | 0.10 | 0.71 | 0.35 | 0.04 | -0.96 | 0.71 | 0.35 |
| 2020 | -0.55 | -2.34 | -2.52 | -2.45 | -2.95 | -2.34 | -2.52 |
| 2021 | 0.34 | 1.14 | 0.91 | 0.11 | -0.50 | 1.14 | 0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.13

- Top 1% of name-days: -277% of the gross P&L (13% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.29% against 0.27%).
- Against the market: long side 0.51% a year (Sharpe 0.43), short side -0.27% (Sharpe -0.16; positive = its names lagged the market); long share 215%. Raw: long 8.38%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1163% | 3.19% | 0.85 | 0.35 |
| mid | -622% | -1.71% | -0.66 | 0.35 |
| high | -440% | -1.21% | -0.95 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.054% | 19.8% | 2014 |
| SEDG@2015-03-26 | SEDG | -0.048% | -17.6% | 1449 |
| SZI@2004-05-12 | XPO | -0.045% | -16.4% | 2370 |
| SYNA@2004-01-02 | SYNA | -0.044% | -16.1% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.042% | 15.4% | 1911 |
| TTWO@2004-01-02 | TTWO | -0.042% | -15.4% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.042% | 15.3% | 2517 |
| CDIS@2004-01-02 | HLX | -0.042% | -15.3% | 1968 |
| CTRN@2005-05-18 | CTRN | 0.041% | 15.1% | 2517 |
| ETSY@2015-04-16 | ETSY | -0.041% | -15.0% | 1449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00171 | 281.1% | 0.4803% | 17.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00149 | 171.6% | -0.2557% | -9.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00052 | 295.4% | 0.1548% | 5.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00085 | 170.8% | -0.1447% | -5.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00127 | 112.4% | -0.1431% | -5.2% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00189 | 74.3% | 0.1406% | 5.1% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00157 | 86.9% | 0.1360% | 5.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00113 | 120.1% | -0.1359% | -5.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00103 | 130.4% | 0.1341% | 4.9% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00194 | 68.7% | 0.1331% | 4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: 504% of the gross P&L (12% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.11% against -0.19%).
- Against the market: long side 0.22% a year (Sharpe 0.20), short side -0.46% (Sharpe -0.29; positive = its names lagged the market); long share -86%. Raw: long 8.09%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1254% | 2.44% | 0.80 | 0.34 |
| mid | 760% | -1.48% | -0.78 | 0.36 |
| high | 595% | -1.16% | -1.01 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HA@2004-01-02 | HA | -0.038% | 19.7% | 2370 |
| TTWO@2004-01-02 | TTWO | -0.036% | 18.3% | 2517 |
| CDIS@2004-01-02 | HLX | -0.036% | 18.3% | 1968 |
| PRTA@2012-12-21 | PRTA | 0.034% | -17.5% | 1911 |
| TSLA@2010-06-29 | TSLA | -0.034% | 17.4% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.034% | -17.2% | 1742 |
| SPWRA@2008-09-30 | SPWR | -0.032% | 16.5% | 2331 |
| TWP@2004-01-02 | TREX | -0.032% | 16.4% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.032% | -16.4% | 2014 |
| ESPR@2013-06-26 | ESPR | 0.032% | -16.3% | 1762 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00112 | 281.1% | 0.3143% | -16.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00123 | 171.6% | -0.2106% | 10.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00106 | 193.5% | 0.2045% | -10.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 230.9% | 0.2019% | -10.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00122 | 121.7% | 0.1489% | -7.7% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00123 | 108.3% | -0.1333% | 6.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00095 | 130.0% | -0.1235% | 6.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00094 | 120.1% | -0.1132% | 5.8% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00148 | -74.4% | -0.1102% | 5.7% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00145 | 74.3% | 0.1075% | -5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.12 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **78,983**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
