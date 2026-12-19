# r2_fq88_qmj_legs__safe_xmains

Doubt test: SAFE at equal FQ2 and FQ86 mains ((CFO + R&D) / A_lag and the F-score level quantities), rank residual.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.12 / 0.00 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.00 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 486% / 11% / 243% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.93 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / -0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | -0.29 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.10 | -0.31 |
| residual Sharpe after momentum and reversal | 0.12 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.00 | -0.22 |
| rank IC x 100 | 0.15 | 0.26 |
| IC t-stat | 1.93 | 2.51 |
| P&L t-stat, gross, unsmoothed | -0.26 | -0.84 |
| Sharpe, gross, best-net half-life | -0.03 | -0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.48 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.03 | **0.12** | -0.01 | -0.07 | 0.03 |
| unsmoothed (h0) | -0.10 | 0.00 | 0.00 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.11 | -0.01 | -0.04 | 0.14 | -0.29 | -0.00 | 0.18 | 0.12 | -0.00 | -0.00 | -0.09 | 0.00 | -0.54 | -0.10 | 0.48 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | -0.10 | -0.74% | 0.35% | 2.8% |
| 2 | -0.45 | -0.09 | -0.67% | 0.29% | 2.3% |
| 5 | -0.45 | -0.10 | -0.67% | 0.27% | 2.2% |
| 10 | -0.44 | -0.10 | -0.67% | 0.27% | 2.1% |
| 20 | -0.41 | -0.08 | -0.62% | 0.26% | 2.1% |
| 40 | -0.37 | -0.04 | -0.57% | 0.25% | 2.0% |
| 60 | -0.36 | -0.03 | -0.55% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.15 | 0.14 | 0.14 | 0.15 | 0.14 | 0.14 | 0.15 | 0.14 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.14 | 0.14 | 0.14 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | -2.36 | -2.75 | -2.37 | -2.85 | -2.36 | -2.75 |
| 2013 | -0.49 | -2.93 | -3.33 | -2.76 | -3.22 | -2.93 | -3.33 |
| 2014 | 0.24 | 1.24 | 0.87 | 1.23 | 0.77 | 1.24 | 0.87 |
| 2015 | 0.30 | 1.04 | 0.68 | 1.21 | 0.78 | 1.04 | 0.68 |
| 2016 | 0.22 | 0.52 | 0.19 | 0.68 | 0.29 | 0.52 | 0.19 |
| 2017 | -0.11 | -0.86 | -1.25 | -0.94 | -1.40 | -0.86 | -1.25 |
| 2018 | 0.62 | 1.79 | 1.42 | 1.77 | 1.32 | 1.79 | 1.42 |
| 2019 | 0.02 | -0.37 | -0.74 | -0.64 | -1.08 | -0.37 | -0.74 |
| 2020 | 0.30 | 0.39 | 0.16 | 0.19 | -0.11 | 0.39 | 0.16 |
| 2021 | 0.34 | 0.23 | -0.09 | 0.07 | -0.30 | 0.23 | -0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.03

- Top 1% of name-days: 486% of the gross P&L (11% of the absolute contributions); top 10 names: 243%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.00% against -0.05%).
- Against the market: long side 0.32% a year (Sharpe 0.28), short side -0.37% (Sharpe -0.32; positive = its names lagged the market); long share -614%. Raw: long 8.19%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2053% | 1.00% | 0.99 | 0.32 |
| mid | 926% | -0.45% | -0.42 | 0.33 |
| high | 1227% | -0.60% | -0.89 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DPZ@2004-07-13 | DPZ | -0.053% | 109.4% | 2477 |
| PODD@2007-05-15 | PODD | -0.051% | 104.1% | 2477 |
| RGEN@2004-01-02 | RGEN | 0.049% | -100.1% | 1911 |
| STX@2004-01-02 | STX | -0.048% | 99.2% | 2517 |
| MCO@2004-01-02 | MCO | -0.048% | 97.4% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.047% | 95.6% | 2478 |
| UBNT@2011-10-14 | UI | -0.045% | 92.2% | 2307 |
| MPWR@2004-11-19 | MPWR | 0.044% | -90.4% | 2468 |
| TTD@2016-09-21 | TTD | 0.042% | -85.0% | 1039 |
| HEES@2006-01-31 | HEES | 0.039% | -79.7% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00125 | 199.7% | -0.2497% | 51.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00066 | 281.1% | 0.1853% | -38.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00065 | 230.9% | -0.1509% | 30.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00116 | 121.7% | 0.1412% | -28.9% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00145 | 86.9% | 0.1261% | -25.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00084 | 146.0% | -0.1234% | 25.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00072 | 168.1% | -0.1202% | 24.6% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00143 | 81.4% | -0.1165% | 23.9% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00166 | 68.7% | 0.1142% | -23.4% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00152 | 71.9% | 0.1093% | -22.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.10

- Top 1% of name-days: 246% of the gross P&L (11% of the absolute contributions); top 10 names: 72%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.07% against -0.15%).
- Against the market: long side 0.20% a year (Sharpe 0.17), short side -0.35% (Sharpe -0.30; positive = its names lagged the market); long share -130%. Raw: long 8.07%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -664% | 0.98% | 0.92 | 0.32 |
| mid | 297% | -0.44% | -0.40 | 0.33 |
| high | 466% | -0.69% | -1.02 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DPZ@2004-07-13 | DPZ | -0.052% | 35.2% | 2477 |
| RGEN@2004-01-02 | RGEN | 0.048% | -32.8% | 1911 |
| UBNT@2011-10-14 | UI | -0.048% | 32.7% | 2307 |
| STX@2004-01-02 | STX | -0.047% | 31.8% | 2517 |
| PODD@2007-05-15 | PODD | -0.046% | 31.2% | 2414 |
| MCO@2004-01-02 | MCO | -0.045% | 30.7% | 2517 |
| TTD@2016-09-21 | TTD | 0.043% | -29.0% | 1039 |
| TSLA@2010-06-29 | TSLA | -0.042% | 28.5% | 2420 |
| MPWR@2004-11-19 | MPWR | 0.042% | -28.4% | 2391 |
| HEES@2006-01-31 | HEES | 0.041% | -27.6% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00117 | 199.7% | -0.2338% | 15.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00183 | 121.7% | 0.2226% | -15.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00061 | 281.1% | 0.1720% | -11.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00070 | 230.9% | -0.1612% | 11.0% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00156 | 87.0% | 0.1357% | -9.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00081 | 168.1% | -0.1354% | 9.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00108 | 114.4% | -0.1237% | 8.4% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00145 | 81.4% | -0.1179% | 8.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00078 | 146.0% | -0.1136% | 7.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00061 | 171.6% | -0.1055% | 7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.20 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **85,864**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
