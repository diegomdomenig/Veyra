# r2_pm7_tug_resid_z__raw

rk(Zi) - rk(Zo) on the raw legs (no industry step), 12-1.

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.75 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.76 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 12% / 11% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.41 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 2.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / 0.76% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.55 | -0.29 |
| residual Sharpe after momentum and reversal | 0.75 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.02 |
| rank IC x 100 | 0.21 | 0.23 |
| IC t-stat | 2.41 | 1.80 |
| P&L t-stat, gross, unsmoothed | 1.56 | -0.82 |
| Sharpe, gross, best-net half-life | 0.80 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.80 | **0.75** | 0.15 | -0.02 | 0.20 |
| unsmoothed (h0) | 0.55 | 0.48 | 0.16 | -0.03 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.05 | -0.10 | 0.01 | -0.03 | -0.21 | 0.42 | 0.08 | 0.13 | 0.14 | -0.17 | -0.18 | -0.06 | -0.12 | -0.01 | 0.28 | 0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.55 | -0.34% | 0.94% | 7.5% |
| 2 | 0.10 | 0.58 | 0.16% | 0.49% | 3.9% |
| 5 | 0.21 | 0.62 | 0.33% | 0.38% | 3.0% |
| 10 | 0.28 | 0.66 | 0.43% | 0.33% | 2.6% |
| 20 | 0.34 | 0.70 | 0.52% | 0.30% | 2.3% |
| 40 | 0.41 | 0.76 | 0.62% | 0.28% | 2.2% |
| 60 | 0.46 | 0.80 | 0.70% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.21 | 0.22 | 0.22 | 0.23 | 0.24 | 0.25 | 0.25 | 0.25 | 0.25 | 0.26 | 0.26 | 0.26 | 0.26 | 0.27 | 0.28 | 0.28 | 0.29 | 0.30 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 1.85 | 1.52 | 1.15 | 0.40 | 1.85 | 1.52 |
| 2013 | 0.23 | 1.93 | 1.52 | 1.32 | 0.30 | 1.93 | 1.52 |
| 2014 | 0.10 | 1.14 | 0.69 | 1.35 | 0.25 | 1.14 | 0.69 |
| 2015 | 0.33 | 0.87 | 0.47 | 1.48 | 0.56 | 0.87 | 0.47 |
| 2016 | 0.18 | 2.40 | 2.04 | 2.33 | 1.54 | 2.40 | 2.04 |
| 2017 | -0.05 | 1.11 | 0.70 | 1.15 | 0.17 | 1.11 | 0.70 |
| 2018 | 1.08 | 2.52 | 2.19 | 2.65 | 1.92 | 2.52 | 2.19 |
| 2019 | 0.30 | -0.61 | -0.89 | 0.02 | -0.68 | -0.61 | -0.89 |
| 2020 | -0.08 | -0.36 | -0.66 | -1.57 | -2.10 | -0.36 | -0.66 |
| 2021 | -0.38 | -1.10 | -1.42 | -1.88 | -2.68 | -1.10 | -1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.80

- Top 1% of name-days: 30% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.13% against 1.22%).
- Against the market: long side 0.44% a year (Sharpe 0.46), short side 0.76% (Sharpe 0.87; positive = its names lagged the market); long share 37%. Raw: long 8.31%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 0.88% | 1.12 | 0.35 |
| mid | 31% | 0.38% | 0.46 | 0.33 |
| high | -4% | -0.04% | -0.06 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGH@2007-10-10 | TGH | 0.043% | 3.6% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.040% | -3.3% | 525 |
| CVNA@2017-04-28 | CVNA | 0.036% | 2.9% | 903 |
| W@2014-10-02 | W | 0.035% | 2.8% | 1574 |
| NVAX@2004-01-02 | NVAX | -0.034% | -2.8% | 985 |
| GME@2004-01-02 | GME | 0.034% | 2.8% | 2285 |
| NVR@2004-01-02 | NVR | 0.033% | 2.7% | 2517 |
| TEAM@2015-12-10 | TEAM | 0.032% | 2.6% | 1279 |
| UNFI@2004-01-02 | UNFI | 0.031% | 2.5% | 2517 |
| MU@2004-01-02 | MU | -0.030% | -2.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00154 | 171.6% | -0.2648% | -2.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00079 | 199.7% | -0.1584% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00103 | 145.0% | 0.1498% | 1.2% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00195 | 74.3% | -0.1449% | -1.2% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00164 | 85.8% | -0.1407% | -1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00050 | 281.1% | 0.1392% | 1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00123 | 110.5% | 0.1364% | 1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00088 | 146.0% | -0.1284% | -1.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00135 | 91.1% | -0.1226% | -1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00098 | 120.1% | 0.1174% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: 30% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.78% against 0.86%).
- Against the market: long side 0.34% a year (Sharpe 0.35), short side 0.49% (Sharpe 0.56; positive = its names lagged the market); long share 41%. Raw: long 8.21%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 0.68% | 0.84 | 0.35 |
| mid | 50% | 0.43% | 0.53 | 0.33 |
| high | -28% | -0.24% | -0.30 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGH@2007-10-10 | TGH | 0.038% | 4.4% | 2517 |
| TDSC@2004-01-02 | DDD | -0.034% | -4.0% | 2434 |
| RUBI@2014-04-02 | MGNI | -0.033% | -3.8% | 944 |
| W@2014-10-02 | W | 0.032% | 3.8% | 1574 |
| CVNA@2017-04-28 | CVNA | 0.032% | 3.7% | 903 |
| UNFI@2004-01-02 | UNFI | 0.032% | 3.7% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.029% | 3.4% | 1826 |
| BE@2018-07-25 | BE | 0.029% | 3.4% | 547 |
| MRNA@2018-12-07 | MRNA | -0.028% | -3.3% | 525 |
| NVAX@2004-01-02 | NVAX | -0.028% | -3.3% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00131 | 171.6% | -0.2244% | -2.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00074 | 199.7% | -0.1486% | -1.7% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00178 | 74.3% | -0.1321% | -1.5% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00138 | 91.1% | -0.1257% | -1.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00044 | 281.1% | 0.1238% | 1.4% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00163 | -74.4% | -0.1210% | -1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00081 | 146.0% | -0.1189% | -1.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00107 | 110.5% | 0.1178% | 1.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00091 | 120.1% | 0.1099% | 1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00037 | 295.4% | 0.1089% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.22 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **18,734**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
