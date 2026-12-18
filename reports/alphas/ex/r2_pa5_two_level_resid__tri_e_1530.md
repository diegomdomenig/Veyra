# r2_pa5_two_level_resid__tri_e_1530

Control for __tri_1530: the same kernel of the whole PCA residual (no split), names in a cluster.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.30** |
| Sharpe, gross, unsmoothed | 1.21 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.00 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.35 / 1.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.12 |
| IC t-stat (Newey-West, 10 lags) | 2.94 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 2.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.02 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.63 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 1.41% |
| daily turnover | 10.1% |
| cost-model cost a year | 2.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.45% / 1.49% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.30 | 0.80 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.21 | 0.80 |
| residual Sharpe after momentum and reversal | 1.00 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 1.35 | 0.85 |
| rank IC x 100 | 0.33 | 0.32 |
| IC t-stat | 2.94 | 2.64 |
| P&L t-stat, gross, unsmoothed | 3.02 | 2.29 |
| Sharpe, gross, best-net half-life | 1.30 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 | 0.40 |
| best-net half-life | 5 | 60 |
| style R² | 0.44 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.30 | **1.00** | 0.05 | 0.37 | 0.38 |
| unsmoothed (h0) | 1.21 | 0.89 | 0.08 | 0.57 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.31 | 0.03 | -0.09 | 0.07 | 0.23 | 0.11 | -0.59 | 0.12 | -0.14 | -0.02 | 0.13 | 0.04 | 0.09 | 0.08 | 0.44 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 1.21 | -0.33% | 3.60% | 28.6% |
| 2 | 0.50 | 1.27 | 1.26% | 1.71% | 13.6% |
| 5 | 0.63 | 1.30 | 1.41% | 1.28% | 10.1% |
| 10 | 0.63 | 1.26 | 1.32% | 1.09% | 8.7% |
| 20 | 0.56 | 1.14 | 1.18% | 0.97% | 7.7% |
| 40 | 0.51 | 1.03 | 1.11% | 0.90% | 7.1% |
| 60 | 0.50 | 1.00 | 1.13% | 0.87% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.23 | 0.21 | 0.24 | 0.24 | 0.21 | 0.19 | 0.17 | 0.15 | 0.14 | 0.13 | 0.13 | 0.11 | 0.11 | 0.09 | 0.08 | 0.10 | 0.08 | 0.05 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 1.39 | 0.08 | 1.20 | -2.00 | 1.39 | 0.08 |
| 2013 | 0.36 | 1.43 | 0.02 | 1.50 | -1.99 | 1.43 | 0.02 |
| 2014 | 0.48 | 0.56 | -0.52 | 1.00 | -1.48 | 0.56 | -0.52 |
| 2015 | 0.31 | 0.19 | -0.91 | 1.38 | -1.41 | 0.19 | -0.91 |
| 2016 | 0.39 | 1.73 | 0.81 | 1.74 | -0.47 | 1.73 | 0.81 |
| 2017 | 0.30 | 1.30 | 0.07 | 1.16 | -2.05 | 1.30 | 0.07 |
| 2018 | 0.42 | 1.91 | 0.82 | 2.92 | 0.24 | 1.91 | 0.82 |
| 2019 | -0.33 | 0.05 | -1.03 | -0.68 | -3.32 | 0.05 | -1.03 |
| 2020 | 0.82 | 2.20 | 1.90 | 2.06 | 1.51 | 2.20 | 1.90 |
| 2021 | 0.43 | 2.54 | 1.85 | 1.80 | 0.46 | 2.54 | 1.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.30

- Top 1% of name-days: 56% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.35 (return a year 2.97% against 2.94%).
- Against the market: long side 1.45% a year (Sharpe 1.25), short side 1.49% (Sharpe 1.24; positive = its names lagged the market); long share 49%. Raw: long 9.33%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.91% | 1.01 | 0.32 |
| mid | 40% | 1.17% | 1.12 | 0.34 |
| high | 29% | 0.87% | 0.83 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.041% | 1.4% | 1987 |
| TGI@2004-01-02 | TGI | 0.037% | 1.2% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.030% | 1.0% | 2506 |
| GDOT@2010-07-22 | GDOT | 0.029% | 1.0% | 2517 |
| VRX@2004-01-02 | BHC | -0.029% | -1.0% | 2506 |
| LL@2007-11-09 | LL | 0.029% | 1.0% | 2075 |
| MRTX@2013-07-15 | MRTX | -0.028% | -1.0% | 1013 |
| PTCT@2013-06-20 | PTCT | 0.028% | 0.9% | 1777 |
| SEDG@2015-03-26 | SEDG | 0.027% | 0.9% | 1399 |
| VPRT@2005-09-30 | CMPR | 0.026% | 0.9% | 2506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00105 | 170.8% | 0.1789% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00067 | 193.5% | -0.1304% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00042 | 295.4% | -0.1255% | -0.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00111 | 112.2% | -0.1249% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00092 | 119.6% | 0.1104% | 0.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00117 | 92.6% | -0.1084% | -0.4% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | -0.00183 | 52.8% | -0.0965% | -0.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00085 | 112.4% | -0.0958% | -0.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00073 | 130.4% | 0.0956% | 0.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00128 | 74.6% | 0.0954% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.21

- Top 1% of name-days: 50% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.27 (return a year 3.55% against 3.52%).
- Against the market: long side 1.87% a year (Sharpe 1.26), short side 1.65% (Sharpe 1.11; positive = its names lagged the market); long share 53%. Raw: long 9.76%, short -6.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.15% | 1.12 | 0.32 |
| mid | 37% | 1.29% | 0.95 | 0.34 |
| high | 31% | 1.08% | 0.96 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.044% | 1.2% | 1981 |
| GDOT@2010-07-22 | GDOT | 0.041% | 1.2% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.036% | 1.0% | 2496 |
| CSTM@2013-05-23 | CSTM | 0.032% | 0.9% | 1554 |
| KMRT@2004-01-02 | SHLD | -0.031% | -0.9% | 1490 |
| MTW@2004-01-02 | MTW | 0.029% | 0.8% | 2314 |
| ASF@2004-01-02 | NSP | -0.029% | -0.8% | 2517 |
| LL@2007-11-09 | LL | 0.027% | 0.8% | 2075 |
| TEX@2004-01-02 | TEX | 0.027% | 0.8% | 2517 |
| TK@2004-01-02 | TK | -0.026% | -0.7% | 1721 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00105 | 170.8% | 0.1794% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00095 | 130.4% | 0.1245% | 0.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00108 | 112.2% | -0.1210% | -0.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00101 | 119.6% | 0.1204% | 0.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00070 | 168.1% | -0.1177% | -0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00118 | 95.1% | -0.1118% | -0.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00134 | 74.6% | 0.0997% | 0.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00096 | 103.9% | 0.0993% | 0.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00103 | 96.0% | -0.0987% | -0.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00033 | 295.4% | -0.0973% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.27 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **11,734**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
