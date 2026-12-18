# r2_pm7_tug_resid_z__half

rk(Zi) - 0.5 rk(Zo), 12-1 (catalogue e).

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.71 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.73 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -10% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.32 |
| IC t-stat (Newey-West, 10 lags) | 4.10 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 4.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.48 |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 1.00% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 0.95% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.19 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.55 | -0.02 |
| residual Sharpe after momentum and reversal | 0.71 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.23 |
| rank IC x 100 | 0.45 | 0.58 |
| IC t-stat | 4.10 | 3.43 |
| P&L t-stat, gross, unsmoothed | 1.71 | -0.05 |
| Sharpe, gross, best-net half-life | 0.73 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.73 | **0.71** | 0.34 | -0.02 | 0.55 |
| unsmoothed (h0) | 0.55 | 0.45 | 0.38 | -0.02 | 0.62 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.10 | -0.04 | 0.03 | -0.04 | -0.20 | 0.71 | 0.04 | 0.29 | 0.18 | -0.26 | -0.29 | -0.12 | -0.20 | 0.12 | 0.61 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.55 | -0.08% | 1.04% | 8.3% |
| 2 | 0.20 | 0.56 | 0.45% | 0.52% | 4.2% |
| 5 | 0.28 | 0.58 | 0.61% | 0.40% | 3.2% |
| 10 | 0.33 | 0.60 | 0.70% | 0.34% | 2.7% |
| 20 | 0.37 | 0.63 | 0.78% | 0.30% | 2.4% |
| 40 | 0.43 | 0.68 | 0.90% | 0.28% | 2.2% |
| 60 | 0.48 | 0.73 | 1.00% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.44 | 0.46 | 0.45 | 0.46 | 0.47 | 0.48 | 0.49 | 0.48 | 0.48 | 0.49 | 0.48 | 0.47 | 0.48 | 0.48 | 0.49 | 0.50 | 0.50 | 0.50 | 0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 1.70 | 1.42 | 1.19 | 0.54 | 1.70 | 1.42 |
| 2013 | 0.37 | 1.76 | 1.42 | 1.38 | 0.52 | 1.76 | 1.42 |
| 2014 | 0.29 | 0.86 | 0.49 | 1.09 | 0.15 | 0.86 | 0.49 |
| 2015 | 0.87 | 1.33 | 1.06 | 1.51 | 0.89 | 1.33 | 1.06 |
| 2016 | 0.12 | 1.03 | 0.74 | 1.11 | 0.36 | 1.03 | 0.74 |
| 2017 | 0.23 | 0.99 | 0.68 | 1.04 | 0.29 | 0.99 | 0.68 |
| 2018 | 1.36 | 2.10 | 1.85 | 2.26 | 1.68 | 2.10 | 1.85 |
| 2019 | 0.32 | -0.61 | -0.82 | -0.19 | -0.73 | -0.61 | -0.82 |
| 2020 | 0.18 | -0.08 | -0.29 | -1.01 | -1.38 | -0.08 | -0.29 |
| 2021 | 0.27 | 0.03 | -0.19 | -0.40 | -0.97 | 0.03 | -0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.73

- Top 1% of name-days: -10% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.51% against 1.53%).
- Against the market: long side 0.57% a year (Sharpe 0.48), short side 0.95% (Sharpe 0.90; positive = its names lagged the market); long share 37%. Raw: long 8.44%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.89% | 0.98 | 0.35 |
| mid | 38% | 0.58% | 0.57 | 0.33 |
| high | 3% | 0.05% | 0.05 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.051% | -3.3% | 525 |
| NVAX@2004-01-02 | NVAX | -0.040% | -2.6% | 985 |
| CVNA@2017-04-28 | CVNA | 0.039% | 2.6% | 903 |
| TGH@2007-10-10 | TGH | 0.038% | 2.5% | 2517 |
| W@2014-10-02 | W | 0.031% | 2.0% | 1574 |
| CGNX@2004-01-02 | CGNX | 0.031% | 2.0% | 2517 |
| MOXC@2016-11-15 | MOXC | -0.030% | -2.0% | 85 |
| TEAM@2015-12-10 | TEAM | 0.029% | 1.9% | 1279 |
| MU@2004-01-02 | MU | -0.028% | -1.8% | 2517 |
| LPSN@2004-01-02 | LPSN | 0.027% | 1.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00145 | 171.6% | -0.2485% | -1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00142 | 146.0% | -0.2074% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00074 | 230.9% | -0.1717% | -1.1% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00208 | 74.3% | -0.1545% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00099 | 145.0% | 0.1437% | 0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00129 | 95.2% | -0.1224% | -0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00059 | 199.7% | -0.1172% | -0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00068 | 170.8% | -0.1169% | -0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00037 | 281.1% | 0.1039% | 0.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00144 | 69.2% | 0.0995% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: -21% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.17% against 1.21%).
- Against the market: long side 0.46% a year (Sharpe 0.38), short side 0.73% (Sharpe 0.66; positive = its names lagged the market); long share 38%. Raw: long 8.33%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.66% | 0.71 | 0.34 |
| mid | 53% | 0.65% | 0.65 | 0.33 |
| high | -8% | -0.10% | -0.10 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.040% | -3.3% | 525 |
| CVNA@2017-04-28 | CVNA | 0.034% | 2.8% | 903 |
| NVAX@2004-01-02 | NVAX | -0.033% | -2.8% | 985 |
| TGH@2007-10-10 | TGH | 0.033% | 2.7% | 2517 |
| TDSC@2004-01-02 | DDD | -0.028% | -2.3% | 2434 |
| CONN@2004-01-02 | CONN | 0.028% | 2.3% | 1970 |
| MGG@2004-01-02 | MGM | -0.027% | -2.2% | 2517 |
| EDIT@2016-02-03 | EDIT | -0.027% | -2.2% | 1219 |
| SAM@2004-01-02 | SAM | 0.027% | 2.2% | 2517 |
| W@2014-10-02 | W | 0.026% | 2.1% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00124 | 171.6% | -0.2131% | -1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00122 | 146.0% | -0.1784% | -1.5% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00189 | 74.3% | -0.1401% | -1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00053 | 199.7% | -0.1068% | -0.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00115 | 91.1% | -0.1050% | -0.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00115 | -87.3% | -0.1004% | -0.8% | yes |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00059 | 168.1% | -0.0984% | -0.8% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00130 | 69.2% | 0.0899% | 0.7% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00120 | -74.4% | -0.0892% | -0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00073 | 120.1% | 0.0881% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.48 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **17,740**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
