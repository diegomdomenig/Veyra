# r2_pa5_two_level_resid__tri_1530

Minus the centred linear 60-session kernel of the specific residual with the partial day t to 15:30 as its newest day.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.29** |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.00 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.35 / 1.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.10 |
| IC t-stat (Newey-West, 10 lags) | 2.89 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 2.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.06 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.58 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 1.23% |
| daily turnover | 10.1% |
| cost-model cost a year | 2.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / 1.43% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.29 | 0.81 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.22 | 0.81 |
| residual Sharpe after momentum and reversal | 1.00 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 1.35 | 0.86 |
| rank IC x 100 | 0.31 | 0.29 |
| IC t-stat | 2.89 | 2.54 |
| P&L t-stat, gross, unsmoothed | 3.06 | 2.32 |
| Sharpe, gross, best-net half-life | 1.29 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 | 0.36 |
| best-net half-life | 5 | 60 |
| style R² | 0.45 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.29 | **1.00** | 0.04 | 0.35 | 0.37 |
| unsmoothed (h0) | 1.22 | 0.90 | 0.07 | 0.54 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.30 | 0.04 | -0.10 | 0.07 | 0.24 | 0.10 | -0.60 | 0.12 | -0.14 | -0.01 | 0.13 | 0.05 | 0.08 | 0.08 | 0.45 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 1.22 | -0.48% | 3.60% | 28.6% |
| 2 | 0.45 | 1.26 | 1.10% | 1.71% | 13.5% |
| 5 | 0.58 | 1.29 | 1.23% | 1.28% | 10.1% |
| 10 | 0.56 | 1.24 | 1.10% | 1.09% | 8.7% |
| 20 | 0.48 | 1.11 | 0.92% | 0.97% | 7.7% |
| 40 | 0.44 | 1.02 | 0.88% | 0.89% | 7.0% |
| 60 | 0.41 | 0.95 | 0.84% | 0.86% | 6.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.21 | 0.19 | 0.23 | 0.23 | 0.21 | 0.20 | 0.19 | 0.18 | 0.17 | 0.16 | 0.16 | 0.12 | 0.12 | 0.09 | 0.07 | 0.10 | 0.08 | 0.05 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 1.49 | 0.13 | 1.26 | -2.11 | 1.49 | 0.13 |
| 2013 | 0.32 | 1.24 | -0.22 | 1.39 | -2.22 | 1.24 | -0.22 |
| 2014 | 0.59 | 0.87 | -0.30 | 1.37 | -1.30 | 0.87 | -0.30 |
| 2015 | 0.34 | 0.19 | -0.96 | 1.50 | -1.45 | 0.19 | -0.96 |
| 2016 | 0.31 | 1.67 | 0.69 | 1.76 | -0.57 | 1.67 | 0.69 |
| 2017 | 0.24 | 1.13 | -0.20 | 1.17 | -2.33 | 1.13 | -0.20 |
| 2018 | 0.37 | 1.79 | 0.62 | 2.60 | -0.21 | 1.79 | 0.62 |
| 2019 | -0.37 | 0.07 | -1.07 | -0.80 | -3.59 | 0.07 | -1.07 |
| 2020 | 0.80 | 2.14 | 1.83 | 2.06 | 1.49 | 2.14 | 1.83 |
| 2021 | 0.34 | 2.85 | 2.05 | 1.95 | 0.43 | 2.85 | 2.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.29

- Top 1% of name-days: 55% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.35 (return a year 2.79% against 2.75%).
- Against the market: long side 1.32% a year (Sharpe 1.18), short side 1.43% (Sharpe 1.25; positive = its names lagged the market); long share 48%. Raw: long 9.19%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.86% | 1.00 | 0.32 |
| mid | 36% | 1.00% | 1.00 | 0.34 |
| high | 32% | 0.89% | 0.92 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.041% | 1.5% | 1925 |
| TGI@2004-01-02 | TGI | 0.037% | 1.3% | 2517 |
| VRX@2004-01-02 | BHC | -0.031% | -1.1% | 2459 |
| LL@2007-11-09 | LL | 0.030% | 1.1% | 2064 |
| GDOT@2010-07-22 | GDOT | 0.029% | 1.1% | 2513 |
| GKOS@2015-06-25 | GKOS | 0.029% | 1.0% | 1232 |
| KMRT@2004-01-02 | SHLD | -0.028% | -1.0% | 1490 |
| GLNG@2004-01-02 | GLNG | 0.028% | 1.0% | 2459 |
| CRR@2004-01-02 | CRR | -0.028% | -1.0% | 1721 |
| PTCT@2013-06-20 | PTCT | 0.027% | 1.0% | 1715 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00110 | 170.8% | 0.1878% | 0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00047 | 295.4% | -0.1376% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00069 | 193.5% | -0.1341% | -0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00109 | 112.2% | -0.1228% | -0.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00117 | 92.6% | -0.1088% | -0.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00144 | 74.6% | 0.1072% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00089 | 119.6% | 0.1068% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00090 | 112.4% | -0.1012% | -0.4% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00109 | 89.7% | -0.0977% | -0.4% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | -0.00184 | 52.8% | -0.0973% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.22

- Top 1% of name-days: 52% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.29 (return a year 3.41% against 3.38%).
- Against the market: long side 1.79% a year (Sharpe 1.24), short side 1.59% (Sharpe 1.11; positive = its names lagged the market); long share 53%. Raw: long 9.68%, short -6.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.10% | 1.10 | 0.32 |
| mid | 34% | 1.15% | 0.89 | 0.34 |
| high | 33% | 1.13% | 1.06 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.041% | 1.2% | 1919 |
| GDOT@2010-07-22 | GDOT | 0.040% | 1.2% | 2513 |
| KMRT@2004-01-02 | SHLD | -0.036% | -1.1% | 1490 |
| GLNG@2004-01-02 | GLNG | 0.033% | 1.0% | 2449 |
| CSTM@2013-05-23 | CSTM | 0.031% | 0.9% | 1430 |
| SEDG@2015-03-26 | SEDG | 0.030% | 0.9% | 1337 |
| MTW@2004-01-02 | MTW | 0.029% | 0.9% | 2252 |
| ASF@2004-01-02 | NSP | -0.028% | -0.8% | 2517 |
| LL@2007-11-09 | LL | 0.028% | 0.8% | 2054 |
| MOV@2004-01-02 | MOV | 0.027% | 0.8% | 2449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00111 | 170.8% | 0.1892% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00075 | 168.1% | -0.1258% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 130.4% | 0.1221% | 0.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00106 | 112.2% | -0.1192% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00099 | 119.6% | 0.1189% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00124 | 95.1% | -0.1179% | -0.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00145 | 74.6% | 0.1081% | 0.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00036 | 295.4% | -0.1051% | -0.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00111 | 89.7% | -0.0997% | -0.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00102 | 96.0% | -0.0975% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.24 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **11,636**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
