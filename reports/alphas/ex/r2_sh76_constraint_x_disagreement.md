# r2_sh76_constraint_x_disagreement

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); the catalogue's product, CI with all six components (fd_42), rank.

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.14** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.26 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.15 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -277% / 13% / -28% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.13 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 67% |
| event IC (scored names only), mean / t-stat | -0.0102 / -4.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / -0.25% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.10 | -0.10 |
| residual Sharpe after momentum and reversal | 0.26 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.13 |
| rank IC x 100 | -0.01 | 0.34 |
| IC t-stat | -0.13 | 2.80 |
| P&L t-stat, gross, unsmoothed | -0.30 | -0.30 |
| Sharpe, gross, best-net half-life | 0.14 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.14 | **0.26** | -0.06 | -0.06 | 0.02 |
| unsmoothed (h0) | -0.10 | -0.03 | -0.05 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.05 | -0.33 | -0.10 | 0.18 | -0.75 | -0.10 | 0.06 | -0.06 | 0.07 | 0.18 | 0.15 | 0.21 | 0.11 | -0.24 | 0.65 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | -0.10 | -1.61% | 1.18% | 9.4% |
| 2 | -0.60 | -0.08 | -1.14% | 0.74% | 5.9% |
| 5 | -0.46 | -0.03 | -0.90% | 0.59% | 4.7% |
| 10 | -0.37 | -0.00 | -0.75% | 0.50% | 3.9% |
| 20 | -0.29 | 0.03 | -0.61% | 0.42% | 3.3% |
| 40 | -0.19 | 0.10 | -0.41% | 0.37% | 2.9% |
| 60 | -0.13 | 0.14 | -0.30% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.01 | -0.01 | 0.00 | 0.01 | 0.01 | 0.01 | -0.00 | 0.02 | 0.02 | 0.01 | -0.00 | 0.01 | 0.02 | 0.01 | -0.01 | 0.01 | 0.02 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.53 | 0.22 | 1.63 | 0.74 | 0.53 | 0.22 |
| 2013 | 0.18 | 0.08 | -0.26 | 0.29 | -0.69 | 0.08 | -0.26 |
| 2014 | -0.38 | 0.95 | 0.66 | 0.81 | -0.13 | 0.95 | 0.66 |
| 2015 | -0.06 | 2.33 | 1.99 | 0.87 | -0.13 | 2.33 | 1.99 |
| 2016 | 0.29 | 1.63 | 1.29 | 1.01 | 0.05 | 1.63 | 1.29 |
| 2017 | -0.05 | -0.13 | -0.46 | -0.21 | -1.05 | -0.13 | -0.46 |
| 2018 | -0.18 | -1.01 | -1.35 | -0.60 | -1.54 | -1.01 | -1.35 |
| 2019 | 0.10 | 0.68 | 0.33 | 0.01 | -0.97 | 0.68 | 0.33 |
| 2020 | -0.57 | -2.33 | -2.52 | -2.48 | -2.98 | -2.33 | -2.52 |
| 2021 | 0.36 | 1.15 | 0.93 | 0.13 | -0.46 | 1.15 | 0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.14

- Top 1% of name-days: -277% of the gross P&L (13% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.32% against 0.30%).
- Against the market: long side 0.51% a year (Sharpe 0.43), short side -0.25% (Sharpe -0.15; positive = its names lagged the market); long share 198%. Raw: long 8.39%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1068% | 3.21% | 0.85 | 0.35 |
| mid | -562% | -1.69% | -0.66 | 0.35 |
| high | -407% | -1.22% | -0.95 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.055% | 18.2% | 2014 |
| SEDG@2015-03-26 | SEDG | -0.048% | -16.0% | 1449 |
| SZI@2004-05-12 | XPO | -0.046% | -15.2% | 2370 |
| SYNA@2004-01-02 | SYNA | -0.044% | -14.8% | 2517 |
| TTWO@2004-01-02 | TTWO | -0.043% | -14.4% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.043% | 14.2% | 1911 |
| CTRN@2005-05-18 | CTRN | 0.042% | 14.1% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.042% | 14.1% | 2517 |
| CDIS@2004-01-02 | HLX | -0.042% | -13.9% | 1968 |
| ETSY@2015-04-16 | ETSY | -0.042% | -13.9% | 1449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00172 | 281.1% | 0.4832% | 16.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00153 | 171.6% | -0.2623% | -8.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00053 | 295.4% | 0.1554% | 5.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00129 | 112.4% | -0.1446% | -4.8% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00192 | 74.3% | 0.1426% | 4.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00083 | 170.8% | -0.1416% | -4.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00117 | 120.1% | -0.1403% | -4.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00106 | 130.0% | -0.1382% | -4.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 130.4% | 0.1357% | 4.5% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00156 | 86.9% | 0.1351% | 4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.10

- Top 1% of name-days: 532% of the gross P&L (12% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.08% against -0.18%).
- Against the market: long side 0.21% a year (Sharpe 0.20), short side -0.45% (Sharpe -0.28; positive = its names lagged the market); long share -91%. Raw: long 8.09%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1375% | 2.44% | 0.80 | 0.34 |
| mid | 814% | -1.44% | -0.76 | 0.36 |
| high | 661% | -1.17% | -1.01 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HA@2004-01-02 | HA | -0.040% | 22.7% | 2370 |
| TTWO@2004-01-02 | TTWO | -0.038% | 21.5% | 2517 |
| CDIS@2004-01-02 | HLX | -0.036% | 20.2% | 1968 |
| TSLA@2010-06-29 | TSLA | -0.036% | 20.0% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.034% | -19.2% | 1911 |
| SPWRA@2008-09-30 | SPWR | -0.033% | 18.5% | 2331 |
| ESPR@2013-06-26 | ESPR | 0.032% | -18.2% | 1762 |
| MGNX@2013-10-10 | MGNX | 0.032% | -18.0% | 1742 |
| TWP@2004-01-02 | TREX | -0.032% | 17.9% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.031% | -17.7% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00112 | 281.1% | 0.3158% | -17.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00122 | 171.6% | -0.2101% | 11.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00106 | 193.5% | 0.2051% | -11.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00088 | 230.9% | 0.2039% | -11.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00123 | 121.7% | 0.1495% | -8.4% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00122 | 108.3% | -0.1320% | 7.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00097 | 130.0% | -0.1260% | 7.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00101 | 120.1% | -0.1217% | 6.9% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00148 | -74.4% | -0.1103% | 6.2% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00145 | 74.3% | 0.1080% | -6.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.13 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **78,787**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
