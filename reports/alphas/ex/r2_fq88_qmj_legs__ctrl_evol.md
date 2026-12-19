# r2_fq88_qmj_legs__ctrl_evol

Control (SAFE component, FQ24b minimal): -std of seasonal changes in quarterly net income over average assets, 12 changes (release-dated).

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.03** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.11 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.09 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1193% / 12% / 178% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 3.28 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 3.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.09 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / -0.42% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | -0.00 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.03 | -0.02 |
| residual Sharpe after momentum and reversal | 0.11 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | 0.10 |
| rank IC x 100 | 0.29 | 0.66 |
| IC t-stat | 3.28 | 4.02 |
| P&L t-stat, gross, unsmoothed | 0.09 | -0.05 |
| Sharpe, gross, best-net half-life | 0.02 | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.14 |
| best-net half-life | 5 | 60 |
| style R² | 0.43 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.03 | **0.11** | -0.12 | 0.03 | 0.10 |
| unsmoothed (h0) | 0.03 | 0.11 | -0.12 | 0.03 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.04 | -0.40 | 0.03 | 0.01 | -0.34 | -0.29 | -0.03 | -0.14 | 0.15 | 0.25 | 0.29 | 0.45 | 0.31 | -0.30 | 0.43 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.03 | -0.57% | 0.37% | 2.9% |
| 2 | -0.29 | 0.02 | -0.51% | 0.30% | 2.3% |
| 5 | -0.28 | 0.02 | -0.50% | 0.28% | 2.2% |
| 10 | -0.28 | 0.01 | -0.50% | 0.26% | 2.1% |
| 20 | -0.30 | 0.00 | -0.51% | 0.26% | 2.1% |
| 40 | -0.33 | -0.02 | -0.54% | 0.26% | 2.1% |
| 60 | -0.34 | -0.03 | -0.56% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.29 | 0.29 | 0.30 | 0.29 | 0.30 | 0.29 | 0.29 | 0.28 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 | 0.30 | 0.29 | 0.28 | 0.28 | 0.29 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.81 | 0.72 | 0.24 | 0.72 | 0.24 | 0.67 | 0.25 |
| 2013 | 0.11 | -1.71 | -2.24 | -1.71 | -2.24 | -1.84 | -2.28 |
| 2014 | 0.25 | -0.01 | -0.44 | -0.01 | -0.44 | 0.12 | -0.24 |
| 2015 | 0.06 | -0.31 | -0.63 | -0.31 | -0.63 | -0.28 | -0.55 |
| 2016 | 0.64 | 2.42 | 2.11 | 2.42 | 2.11 | 2.36 | 2.09 |
| 2017 | -0.04 | -0.24 | -0.61 | -0.24 | -0.61 | -0.24 | -0.56 |
| 2018 | 0.00 | -0.75 | -1.19 | -0.75 | -1.19 | -0.84 | -1.21 |
| 2019 | 0.59 | 1.72 | 1.28 | 1.72 | 1.28 | 1.72 | 1.34 |
| 2020 | -0.28 | -2.01 | -2.25 | -2.01 | -2.25 | -2.05 | -2.27 |
| 2021 | 0.79 | 1.34 | 1.02 | 1.34 | 1.02 | 1.35 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.03

- Top 1% of name-days: -1193% of the gross P&L (12% of the absolute contributions); top 10 names: 178%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.16% against 0.05%).
- Against the market: long side 0.46% a year (Sharpe 0.40), short side -0.43% (Sharpe -0.31; positive = its names lagged the market); long share 1414%. Raw: long 8.33%, short -8.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 986% | 0.53% | 0.59 | 0.31 |
| mid | 182% | 0.10% | 0.11 | 0.32 |
| high | -1068% | -0.57% | -0.72 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TTD@2016-09-21 | TTD | 0.054% | 100.1% | 971 |
| BOOT@2014-10-30 | BOOT | 0.049% | 91.2% | 1471 |
| BRKS@2004-01-02 | AZTA | -0.043% | -80.3% | 2301 |
| PENN@2004-01-02 | PENN | -0.041% | -76.9% | 2517 |
| IDXX@2004-01-02 | IDXX | 0.041% | 75.9% | 2517 |
| TTWO@2004-01-02 | TTWO | -0.041% | -75.9% | 2418 |
| NTLA@2016-05-06 | NTLA | 0.040% | 75.0% | 1048 |
| RCII@2004-01-02 | RCII | -0.039% | -73.3% | 2517 |
| PAYC@2014-04-15 | PAYC | 0.039% | 72.6% | 1614 |
| RGEN@2004-01-02 | RGEN | 0.037% | 69.5% | 1911 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00220 | 121.7% | 0.2677% | 49.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00073 | 230.9% | -0.1678% | -31.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00098 | 168.1% | -0.1647% | -30.7% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | 0.00240 | 60.5% | 0.1454% | 27.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00093 | 151.2% | -0.1402% | -26.1% |  |
| 2021-07-02 | ALEC@2019-02-07 | ALEC | 0.00217 | 57.1% | 0.1241% | 23.1% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00145 | 76.6% | 0.1114% | 20.8% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | 0.00156 | -69.3% | -0.1081% | -20.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00110 | 98.0% | -0.1074% | -20.0% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | -0.00163 | 65.4% | -0.1065% | -19.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.34 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **86,375**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
