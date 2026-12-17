# r2_pr3_ivol_term_structure__up

Minus max(R(21, 252), 0): only a volatility rise is penalised.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.10 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.14 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 13% / 34% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.15 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 69% |
| event IC (scored names only), mean / t-stat | -0.0043 / -2.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.18 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / -0.01% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.54.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.32 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.06 | 0.05 |
| residual Sharpe after momentum and reversal | 0.10 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.31 |
| rank IC x 100 | 0.02 | 0.16 |
| IC t-stat | 0.15 | 1.68 |
| P&L t-stat, gross, unsmoothed | 0.18 | 0.16 |
| Sharpe, gross, best-net half-life | 0.18 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.14 |
| best-net half-life | 40 | 40 |
| style R² | 0.51 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.23 | **0.10** | 0.16 | -0.00 | 0.13 |
| unsmoothed (h0) | 0.06 | -0.08 | 0.09 | 0.02 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | 0.45 | -0.10 | 0.01 | 0.35 | 0.42 | -0.00 | 0.26 | -0.26 | -0.28 | -0.31 | -0.44 | -0.21 | 0.32 | 0.51 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.45 | 0.06 | -2.40% | 2.25% | 17.8% |
| 2 | -1.06 | -0.05 | -1.78% | 1.45% | 11.5% |
| 5 | -0.74 | 0.07 | -1.28% | 1.16% | 9.2% |
| 10 | -0.45 | 0.20 | -0.83% | 0.96% | 7.6% |
| 20 | -0.27 | 0.23 | -0.54% | 0.75% | 6.0% |
| 40 | -0.20 | 0.18 | -0.44% | 0.59% | 4.7% |
| 60 | -0.20 | 0.13 | -0.47% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.05 | -0.08 | -0.05 | -0.04 | -0.10 | -0.04 | -0.07 | -0.07 | -0.08 | -0.09 | -0.11 | -0.09 | -0.09 | -0.11 | -0.10 | -0.12 | -0.15 | -0.16 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.77 | 0.31 | -0.40 | 0.10 | -1.90 | -0.05 | -0.61 |
| 2013 | 0.18 | 1.14 | 0.29 | 0.45 | -1.94 | 1.29 | 0.64 |
| 2014 | -0.12 | 0.79 | 0.03 | 0.19 | -1.89 | 0.78 | 0.18 |
| 2015 | 0.07 | 0.19 | -0.32 | -0.62 | -2.44 | 0.31 | -0.06 |
| 2016 | 0.45 | -1.73 | -2.27 | -0.89 | -2.61 | -1.97 | -2.36 |
| 2017 | 0.24 | 0.39 | -0.30 | 0.56 | -1.55 | 0.37 | -0.18 |
| 2018 | -0.05 | 0.19 | -0.43 | -0.94 | -3.06 | 0.32 | -0.14 |
| 2019 | -0.04 | -0.70 | -1.47 | -1.03 | -2.97 | -0.65 | -1.25 |
| 2020 | 0.58 | 1.73 | 1.46 | 1.97 | 1.06 | 1.60 | 1.38 |
| 2021 | -0.38 | -0.73 | -1.11 | -0.71 | -1.73 | -0.81 | -1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.23

- Top 1% of name-days: 18% of the gross P&L (13% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.27% against 0.47%).
- Against the market: long side 0.47% a year (Sharpe 0.36), short side 0.03% (Sharpe 0.02; positive = its names lagged the market); long share 95%. Raw: long 8.29%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -146% | -0.69% | -0.71 | 0.31 |
| mid | 103% | 0.48% | 0.49 | 0.33 |
| high | 143% | 0.67% | 0.65 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.083% | 17.7% | 985 |
| AVII@2004-01-02 | SRPT | 0.076% | 16.3% | 2328 |
| MSTR@2004-01-02 | MSTR | -0.052% | -11.2% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.050% | 10.8% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.040% | 8.5% | 790 |
| SM@2004-01-02 | SM | -0.038% | -8.1% | 2307 |
| RUBI@2014-04-02 | MGNI | -0.037% | -7.8% | 620 |
| APPY@2007-08-28 | RIOT | -0.036% | -7.8% | 251 |
| MRNA@2018-12-07 | MRNA | 0.036% | 7.6% | 326 |
| AMC@2013-12-18 | AMC | 0.036% | 7.6% | 1292 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00176 | 199.7% | 0.3516% | 7.5% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00115 | 229.0% | 0.2629% | 5.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00147 | 145.0% | 0.2131% | 4.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00128 | 151.2% | 0.1935% | 4.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00195 | 83.0% | -0.1618% | -3.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00134 | 119.6% | -0.1605% | -3.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00095 | 168.1% | 0.1597% | 3.4% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.00273 | -57.8% | -0.1579% | -3.4% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00242 | 64.9% | 0.1570% | 3.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00124 | 121.7% | -0.1503% | -3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: -1534% of the gross P&L (13% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.09% against 0.09%).
- Against the market: long side 0.32% a year (Sharpe 0.30), short side -0.22% (Sharpe -0.16; positive = its names lagged the market); long share 306%. Raw: long 8.16%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -484% | -0.46% | -0.51 | 0.31 |
| mid | 441% | 0.42% | 0.48 | 0.33 |
| high | 142% | 0.14% | 0.14 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.096% | -101.6% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.060% | 63.2% | 985 |
| CARA@2014-01-31 | CARA | 0.046% | 48.7% | 1279 |
| FEYE@2013-09-20 | MNDT | -0.043% | -45.0% | 1627 |
| CCXI@2012-02-08 | CCXI | 0.039% | 41.5% | 284 |
| SOLR@2008-07-24 |  | 0.036% | 38.1% | 501 |
| EPZM@2013-05-31 | EPZM | -0.036% | -37.5% | 1606 |
| NVDA@2004-01-02 | NVDA | 0.035% | 37.1% | 2517 |
| AVII@2004-01-02 | SRPT | 0.035% | 36.9% | 2328 |
| APA@2004-01-02 | APA | -0.035% | -36.8% | 2496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00227 | 134.8% | -0.3061% | -32.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00152 | 193.5% | -0.2948% | -31.1% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00326 | -84.5% | 0.2754% | 29.1% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00117 | 230.9% | -0.2697% | -28.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00235 | 92.7% | -0.2177% | -23.0% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00259 | -75.9% | 0.1963% | 20.7% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | -0.00429 | -45.4% | 0.1950% | 20.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00111 | 170.8% | -0.1895% | -20.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00192 | -92.8% | 0.1778% | 18.8% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00146 | 119.6% | -0.1748% | -18.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.18 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **604**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
