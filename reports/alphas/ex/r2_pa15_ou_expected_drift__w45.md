# r2_pa15_ou_expected_drift__w45

PA15 with a 45-session fit (window plateau).

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.18** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.99 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.26 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 2.12 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 2.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.66% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.18 | 1.08 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 0.85 | 0.67 |
| residual Sharpe after momentum and reversal | 0.99 | 0.95 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 1.15 |
| rank IC x 100 | 0.15 | 0.15 |
| IC t-stat | 2.12 | 2.00 |
| P&L t-stat, gross, unsmoothed | 2.05 | 1.73 |
| Sharpe, gross, best-net half-life | 1.07 | 1.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.41 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.18 | **0.99** | 0.01 | 0.10 | 0.08 |
| unsmoothed (h0) | 0.85 | 0.36 | 0.06 | 0.28 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.16 | 0.08 | -0.03 | -0.01 | 0.21 | -0.01 | -0.15 | 0.12 | -0.22 | 0.01 | 0.01 | -0.04 | -0.03 | 0.01 | 0.11 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.73 | 0.85 | -4.23% | 5.29% | 42.0% |
| 2 | -1.11 | 0.78 | -1.53% | 2.35% | 18.6% |
| 5 | -0.50 | 0.91 | -0.67% | 1.62% | 12.9% |
| 10 | -0.04 | 1.13 | -0.05% | 1.27% | 10.0% |
| 20 | 0.22 | 1.18 | 0.28% | 1.00% | 7.9% |
| 40 | 0.34 | 1.14 | 0.45% | 0.79% | 6.3% |
| 60 | 0.36 | 1.07 | 0.48% | 0.70% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.14 | 0.14 | 0.14 | 0.15 | 0.15 | 0.13 | 0.13 | 0.14 | 0.13 | 0.13 | 0.07 | 0.09 | 0.09 | 0.08 | 0.10 | 0.10 | 0.05 | 0.07 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 3.21 | 1.82 | 3.12 | -3.37 | 2.48 | 1.52 |
| 2013 | -0.08 | 0.21 | -1.17 | 0.10 | -6.21 | 0.25 | -0.68 |
| 2014 | 0.17 | 3.61 | 2.32 | 0.64 | -4.51 | 3.36 | 2.46 |
| 2015 | 0.25 | 0.85 | -0.28 | 0.90 | -4.17 | 0.99 | 0.18 |
| 2016 | 0.03 | 0.70 | -0.46 | -0.85 | -6.11 | 0.69 | -0.18 |
| 2017 | 0.17 | -0.36 | -1.54 | -0.04 | -5.13 | 0.10 | -0.77 |
| 2018 | 0.11 | 0.18 | -1.05 | 1.05 | -4.12 | 0.06 | -0.82 |
| 2019 | -0.04 | -0.01 | -1.04 | -0.26 | -4.59 | 0.19 | -0.57 |
| 2020 | 0.21 | 1.71 | 1.20 | 1.75 | 0.06 | 1.46 | 1.04 |
| 2021 | 0.38 | 2.13 | 1.20 | 1.57 | -1.53 | 1.50 | 0.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.18

- Top 1% of name-days: 43% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 1.59% against 1.52%).
- Against the market: long side 0.78% a year (Sharpe 1.09), short side 0.74% (Sharpe 0.99; positive = its names lagged the market); long share 51%. Raw: long 8.65%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.35% | 0.47 | 0.34 |
| mid | 45% | 0.69% | 0.97 | 0.33 |
| high | 32% | 0.48% | 0.72 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ABFS@2004-01-02 | ARCB | -0.034% | -2.3% | 2517 |
| CDIS@2004-01-02 | HLX | 0.032% | 2.1% | 1882 |
| HP@2004-01-02 | HP | 0.031% | 2.1% | 2517 |
| ACAD@2004-05-27 | ACAD | -0.028% | -1.9% | 2204 |
| INGN@2014-02-14 | INGN | -0.028% | -1.9% | 1574 |
| ASPS@2009-08-10 | ASPS | 0.027% | 1.8% | 2163 |
| VNDA@2006-04-12 | VNDA | -0.026% | -1.7% | 2053 |
| SRNE@2013-10-25 | SRNE | 0.025% | 1.6% | 755 |
| NVAX@2004-01-02 | NVAX | 0.025% | 1.6% | 813 |
| LL@2007-11-09 | LL | 0.024% | 1.6% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00273 | 95.9% | -0.2615% | -1.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00181 | 109.7% | -0.1989% | -1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00150 | 130.4% | 0.1955% | 1.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00120 | 121.7% | 0.1454% | 1.0% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00218 | 64.4% | -0.1402% | -0.9% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00236 | -57.8% | 0.1363% | 0.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00111 | 120.1% | -0.1332% | -0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00098 | 130.0% | 0.1274% | 0.8% |  |
| 2015-08-17 | ZU@2013-11-15 | ZU | -0.00248 | 49.1% | -0.1217% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00070 | 171.6% | 0.1204% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.85

- Top 1% of name-days: 23% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 1.41% against 1.32%).
- Against the market: long side 0.51% a year (Sharpe 0.62), short side 0.81% (Sharpe 0.93; positive = its names lagged the market); long share 39%. Raw: long 8.39%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.44% | 0.57 | 0.33 |
| mid | 35% | 0.46% | 0.54 | 0.33 |
| high | 32% | 0.42% | 0.57 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.036% | -2.8% | 2151 |
| GEB@2004-01-02 | INO | -0.033% | -2.5% | 1166 |
| CAKE@2004-01-02 | CAKE | 0.029% | 2.2% | 2475 |
| AXSM@2015-11-19 | AXSM | 0.027% | 2.0% | 606 |
| ASPS@2009-08-10 | ASPS | -0.026% | -2.0% | 2002 |
| TSAI@2004-01-02 | ACIW | 0.025% | 1.9% | 2428 |
| KOP@2006-02-01 | KOP | 0.024% | 1.8% | 2429 |
| VECO@2004-01-02 | VECO | 0.024% | 1.8% | 2385 |
| EXAS@2004-01-02 | EXAS | -0.023% | -1.7% | 2389 |
| SPWRA@2008-09-30 | SPWR | 0.022% | 1.7% | 2145 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00106 | 145.0% | 0.1534% | 1.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00095 | 121.7% | 0.1154% | 0.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00116 | 99.8% | 0.1154% | 0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00038 | 295.4% | -0.1136% | -0.9% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00171 | 66.2% | -0.1133% | -0.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00097 | 109.7% | -0.1060% | -0.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00111 | 95.1% | -0.1051% | -0.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00120 | 85.3% | -0.1024% | -0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00084 | 120.1% | -0.1006% | -0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00042 | 230.9% | -0.0971% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.23 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **29,374**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
