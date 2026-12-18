# r2_pm7_tug_resid_z__id

Intraday leg alone: rk(Zi), 12-1 (contrast to __on).

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.47 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.54 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -39% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0069 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 4.45 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0069 / 4.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 1.17% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 0.83% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.15 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.45 | 0.02 |
| residual Sharpe after momentum and reversal | 0.47 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.18 |
| rank IC x 100 | 0.69 | 0.82 |
| IC t-stat | 4.45 | 3.69 |
| P&L t-stat, gross, unsmoothed | 1.48 | 0.08 |
| Sharpe, gross, best-net half-life | 0.54 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.81 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.54 | **0.47** | 0.63 | -0.00 | 0.81 |
| unsmoothed (h0) | 0.45 | 0.32 | 0.68 | -0.01 | 0.89 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.13 | 0.08 | 0.03 | -0.04 | -0.10 | 0.86 | 0.00 | 0.42 | 0.15 | -0.35 | -0.37 | -0.22 | -0.28 | 0.25 | 0.81 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.45 | 0.08% | 1.15% | 9.1% |
| 2 | 0.20 | 0.45 | 0.67% | 0.56% | 4.5% |
| 5 | 0.25 | 0.46 | 0.82% | 0.42% | 3.4% |
| 10 | 0.28 | 0.47 | 0.90% | 0.36% | 2.8% |
| 20 | 0.30 | 0.47 | 0.94% | 0.32% | 2.5% |
| 40 | 0.33 | 0.50 | 1.05% | 0.29% | 2.3% |
| 60 | 0.37 | 0.54 | 1.17% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.69 | 0.68 | 0.69 | 0.69 | 0.69 | 0.69 | 0.70 | 0.71 | 0.70 | 0.69 | 0.70 | 0.69 | 0.67 | 0.67 | 0.68 | 0.69 | 0.69 | 0.69 | 0.69 | 0.68 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.63 | 1.28 | 1.05 | 0.91 | 0.35 | 1.28 | 1.05 |
| 2013 | 0.53 | 1.40 | 1.14 | 1.14 | 0.44 | 1.40 | 1.14 |
| 2014 | 0.50 | 0.62 | 0.33 | 0.99 | 0.25 | 0.62 | 0.33 |
| 2015 | 1.65 | 1.50 | 1.34 | 1.56 | 1.18 | 1.50 | 1.34 |
| 2016 | 0.05 | -0.40 | -0.58 | -0.19 | -0.75 | -0.40 | -0.58 |
| 2017 | 0.62 | 1.05 | 0.83 | 0.99 | 0.43 | 1.05 | 0.83 |
| 2018 | 1.45 | 1.29 | 1.10 | 1.58 | 1.13 | 1.29 | 1.10 |
| 2019 | 0.24 | -0.58 | -0.72 | -0.44 | -0.85 | -0.58 | -0.72 |
| 2020 | 0.55 | 0.21 | 0.08 | -0.49 | -0.74 | 0.21 | 0.08 |
| 2021 | 0.70 | 0.38 | 0.23 | 0.25 | -0.19 | 0.38 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.54

- Top 1% of name-days: -39% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.70% against 1.70%).
- Against the market: long side 0.86% a year (Sharpe 0.48), short side 0.83% (Sharpe 0.55; positive = its names lagged the market); long share 51%. Raw: long 8.73%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.69% | 0.64 | 0.33 |
| mid | 49% | 0.83% | 0.58 | 0.34 |
| high | 11% | 0.18% | 0.13 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.049% | -2.9% | 525 |
| CVNA@2017-04-28 | CVNA | 0.039% | 2.3% | 903 |
| ENPH@2012-03-30 | ENPH | 0.038% | 2.3% | 989 |
| NVAX@2004-01-02 | NVAX | -0.036% | -2.1% | 985 |
| IMMU@2004-01-02 |  | 0.033% | 1.9% | 926 |
| TGH@2007-10-10 | TGH | 0.032% | 1.9% | 2517 |
| EHTH@2006-10-13 | EHTH | 0.032% | 1.9% | 1824 |
| ARWR@2004-09-03 | ARWR | 0.030% | 1.8% | 1429 |
| AMC@2013-12-18 | AMC | -0.030% | -1.8% | 1491 |
| OCN@2004-01-02 | OCN | 0.029% | 1.7% | 1125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00097 | 230.9% | -0.2239% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00116 | 171.6% | -0.1984% | -1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00131 | 145.0% | 0.1897% | 1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00125 | 140.1% | 0.1753% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00110 | 146.0% | -0.1611% | -0.9% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00212 | 74.3% | -0.1573% | -0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00152 | 95.2% | -0.1448% | -0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00074 | 170.8% | -0.1262% | -0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00042 | 281.1% | 0.1193% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00057 | 193.5% | -0.1098% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: -43% of the gross P&L (12% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.45% against 1.48%).
- Against the market: long side 0.80% a year (Sharpe 0.45), short side 0.66% (Sharpe 0.42; positive = its names lagged the market); long share 55%. Raw: long 8.67%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.47% | 0.43 | 0.33 |
| mid | 59% | 0.88% | 0.63 | 0.34 |
| high | 9% | 0.13% | 0.09 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.037% | -2.5% | 525 |
| ENPH@2012-03-30 | ENPH | 0.036% | 2.4% | 989 |
| CVNA@2017-04-28 | CVNA | 0.033% | 2.2% | 903 |
| SCST@2004-01-02 | SAIA | 0.030% | 2.1% | 2517 |
| ARIA@2004-01-02 |  | 0.028% | 1.9% | 1257 |
| LL@2007-11-09 | LL | 0.027% | 1.8% | 2075 |
| SAM@2004-01-02 | SAM | 0.027% | 1.8% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.027% | -1.8% | 985 |
| CONN@2004-01-02 | CONN | 0.027% | 1.8% | 1970 |
| CDLX@2018-02-09 | CDLX | 0.026% | 1.8% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00105 | 171.6% | -0.1797% | -1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00100 | 145.0% | 0.1453% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00096 | 146.0% | -0.1408% | -1.0% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00179 | 74.3% | -0.1333% | -0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00088 | 140.1% | 0.1239% | 0.8% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00151 | 69.2% | 0.1042% | 0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00062 | 168.1% | -0.1035% | -0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00037 | 281.1% | 0.1026% | 0.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00107 | -87.3% | -0.0935% | -0.6% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00048 | 193.5% | -0.0935% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.60 | 0.74 | 0.81 |

## Trials

Trials in this window, every evaluation counted: **17,656**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
