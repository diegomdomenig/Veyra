# r2_pm42_signed_volume_co__daily_inv

Daily form with quiet sessions weighted up: weights 1 / dv.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.46 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.56 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -123% / 13% / 3% |
| rank IC (1 session ahead), mean | 0.0096 |
| IC information ratio, annualised | 2.19 |
| IC t-stat (Newey-West, 10 lags) | 7.24 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0096 / 7.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.54 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.93% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 0.84% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.25 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.47 | 0.21 |
| residual Sharpe after momentum and reversal | 0.46 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.30 |
| rank IC x 100 | 0.96 | 1.19 |
| IC t-stat | 7.24 | 6.27 |
| P&L t-stat, gross, unsmoothed | 1.54 | 0.66 |
| Sharpe, gross, best-net half-life | 0.50 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.09 |
| best-net half-life | 10 | 10 |
| style R² | 0.77 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.52 | **0.46** | 0.61 | -0.02 | 0.80 |
| unsmoothed (h0) | 0.47 | 0.32 | 0.62 | -0.01 | 0.80 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.16 | 0.09 | 0.05 | -0.05 | -0.06 | 0.83 | 0.03 | 0.42 | 0.19 | -0.34 | -0.38 | -0.23 | -0.27 | 0.31 | 0.77 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.47 | -0.27% | 1.48% | 11.8% |
| 2 | 0.22 | 0.50 | 0.68% | 0.63% | 5.0% |
| 5 | 0.29 | 0.52 | 0.90% | 0.46% | 3.6% |
| 10 | 0.30 | 0.50 | 0.93% | 0.38% | 3.0% |
| 20 | 0.28 | 0.47 | 0.86% | 0.33% | 2.6% |
| 40 | 0.26 | 0.44 | 0.79% | 0.30% | 2.4% |
| 60 | 0.26 | 0.43 | 0.78% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.96 | 0.96 | 0.96 | 0.96 | 0.97 | 0.97 | 0.98 | 0.99 | 0.99 | 0.98 | 0.98 | 0.98 | 0.98 | 0.97 | 0.97 | 0.97 | 0.96 | 0.95 | 0.95 | 0.95 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.60 | 0.46 | 0.10 | 0.15 | -0.77 | 0.62 | 0.31 |
| 2013 | 0.65 | 0.35 | -0.03 | 0.39 | -0.55 | 0.34 | 0.01 |
| 2014 | 0.60 | -0.66 | -1.10 | -0.48 | -1.58 | -0.69 | -1.09 |
| 2015 | 1.76 | 1.90 | 1.71 | 1.89 | 1.44 | 1.86 | 1.69 |
| 2016 | 0.52 | -0.43 | -0.68 | -0.25 | -0.88 | -0.55 | -0.77 |
| 2017 | 1.12 | 0.58 | 0.27 | 0.64 | -0.16 | 0.57 | 0.29 |
| 2018 | 1.05 | 1.18 | 0.91 | 1.03 | 0.39 | 1.20 | 0.96 |
| 2019 | 0.69 | -0.21 | -0.45 | -0.30 | -0.89 | -0.28 | -0.48 |
| 2020 | 1.48 | 0.75 | 0.61 | 0.66 | 0.35 | 0.72 | 0.59 |
| 2021 | 1.12 | 0.54 | 0.34 | 0.32 | -0.15 | 0.58 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.52

- Top 1% of name-days: -123% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.71% against 1.61%).
- Against the market: long side 0.72% a year (Sharpe 0.44), short side 0.87% (Sharpe 0.54; positive = its names lagged the market); long share 45%. Raw: long 8.59%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.01% | 0.01 | 0.33 |
| mid | 70% | 1.12% | 0.79 | 0.34 |
| high | 30% | 0.48% | 0.36 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.057% | -3.5% | 985 |
| ENPH@2012-03-30 | ENPH | 0.047% | 2.9% | 989 |
| ICPT@2012-10-11 | ICPT | -0.045% | -2.8% | 2014 |
| PCYC@2004-01-02 |  | 0.042% | 2.6% | 857 |
| AMC@2013-12-18 | AMC | -0.038% | -2.4% | 1491 |
| TSLA@2010-06-29 | TSLA | 0.037% | 2.3% | 2517 |
| GME@2004-01-02 | GME | -0.035% | -2.2% | 2285 |
| AVII@2004-01-02 | SRPT | 0.034% | 2.1% | 2328 |
| Z@2011-07-20 | Z | 0.033% | 2.1% | 2391 |
| SCST@2004-01-02 | SAIA | 0.031% | 1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00121 | 281.1% | -0.3411% | -2.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00143 | 121.7% | -0.1742% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00175 | 95.2% | -0.1665% | -1.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00136 | 112.2% | 0.1527% | 0.9% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00177 | 81.1% | -0.1432% | -0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00096 | 146.0% | -0.1396% | -0.9% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00162 | 78.6% | 0.1271% | 0.8% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00160 | 75.0% | -0.1199% | -0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00113 | 95.1% | -0.1076% | -0.7% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00125 | -86.4% | 0.1076% | 0.7% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: -150% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.56% against 1.46%).
- Against the market: long side 0.63% a year (Sharpe 0.38), short side 0.81% (Sharpe 0.50; positive = its names lagged the market); long share 44%. Raw: long 8.50%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.09% | -0.08 | 0.33 |
| mid | 74% | 1.08% | 0.76 | 0.34 |
| high | 32% | 0.46% | 0.34 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.053% | -3.7% | 985 |
| ENPH@2012-03-30 | ENPH | 0.047% | 3.2% | 989 |
| ICPT@2012-10-11 | ICPT | -0.046% | -3.1% | 2014 |
| PCYC@2004-01-02 |  | 0.042% | 2.8% | 857 |
| TSLA@2010-06-29 | TSLA | 0.039% | 2.7% | 2517 |
| AMC@2013-12-18 | AMC | -0.039% | -2.7% | 1491 |
| GME@2004-01-02 | GME | -0.036% | -2.5% | 2285 |
| SCST@2004-01-02 | SAIA | 0.034% | 2.3% | 2517 |
| AVII@2004-01-02 | SRPT | 0.033% | 2.3% | 2328 |
| Z@2011-07-20 | Z | 0.033% | 2.3% | 2391 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00120 | 281.1% | -0.3361% | -2.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00178 | 95.2% | -0.1699% | -1.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00130 | 121.7% | -0.1581% | -1.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00129 | 112.2% | 0.1445% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00097 | 146.0% | -0.1417% | -1.0% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00175 | 78.6% | 0.1377% | 0.9% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00164 | 81.1% | -0.1328% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00073 | 171.6% | -0.1254% | -0.9% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00133 | -86.4% | 0.1152% | 0.8% | yes |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00106 | 108.3% | 0.1146% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.60 | 1.04 | 1.29 |

## Trials

Trials in this window, every evaluation counted: **38,194**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
