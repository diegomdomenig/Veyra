# r2_ow73_activist_track_record__small_drift_h63

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; less liquid half, drift record, DECAY 63.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.30 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.31 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 232% / 55% / 71% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.57 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 1.47% |
| daily turnover | 3.7% |
| cost-model cost a year | 2.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.85% / -0.63% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.42 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.12 | 0.18 |
| residual Sharpe after momentum and reversal | 0.30 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.41 |
| rank IC x 100 | -0.13 | -0.28 |
| IC t-stat | -0.57 | -1.87 |
| P&L t-stat, gross, unsmoothed | 0.38 | 0.57 |
| Sharpe, gross, best-net half-life | 0.33 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **0.30** | 0.06 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.12 | 0.08 | 0.09 | 0.08 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.02 | 0.02 | -0.01 | 0.02 | -0.00 | 0.06 | -0.03 | -0.00 | 0.03 | -0.01 | -0.01 | -0.02 | 0.03 | -0.02 | 0.01 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.12 | -0.09% | 0.99% | 7.9% |
| 2 | -0.02 | 0.10 | -0.16% | 0.84% | 6.7% |
| 5 | -0.01 | 0.10 | -0.07% | 0.75% | 6.0% |
| 10 | 0.06 | 0.17 | 0.55% | 0.67% | 5.3% |
| 20 | 0.15 | 0.25 | 1.25% | 0.57% | 4.6% |
| 40 | 0.20 | 0.30 | 1.48% | 0.50% | 4.0% |
| 60 | 0.22 | 0.33 | 1.47% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.15 | -0.16 | -0.21 | -0.19 | -0.17 | -0.17 | -0.13 | -0.15 | -0.16 | -0.25 | -0.30 | -0.21 | -0.22 | -0.20 | -0.30 | -0.39 | -0.42 | -0.44 | -0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | -0.35 | -0.44 | -1.60 | -1.72 | -0.35 | -0.44 |
| 2013 | -0.85 | -0.58 | -0.67 | 0.84 | 0.74 | -0.58 | -0.67 |
| 2014 | -0.18 | -0.29 | -0.41 | -1.01 | -1.17 | -0.29 | -0.41 |
| 2015 | 0.65 | 0.53 | 0.42 | 1.45 | 1.29 | 0.53 | 0.42 |
| 2016 | 0.12 | 1.32 | 1.19 | 0.23 | 0.13 | 1.32 | 1.19 |
| 2017 | -0.56 | 0.81 | 0.73 | 0.94 | 0.81 | 0.81 | 0.73 |
| 2018 | -0.31 | 0.11 | -0.03 | -0.40 | -0.58 | 0.11 | -0.03 |
| 2019 | 0.78 | 0.70 | 0.57 | -0.87 | -1.05 | 0.70 | 0.57 |
| 2020 | -1.19 | 0.53 | 0.42 | -0.05 | -0.16 | 0.53 | 0.42 |
| 2021 | 0.63 | 0.77 | 0.63 | 1.77 | 1.61 | 0.77 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: 232% of the gross P&L (55% of the absolute contributions); top 10 names: 71%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.96% against 2.19%).
- Against the market: long side 2.85% a year (Sharpe 0.52), short side -0.63% (Sharpe -0.14; positive = its names lagged the market); long share 128%. Raw: long 10.60%, short -8.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.07% | 0.01 | 0.44 |
| mid | 106% | 2.33% | 0.51 | 0.36 |
| high | -10% | -0.21% | -0.20 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REZI@2018-10-29 | REZI | 0.770% | 35.2% | 103 |
| BETR@2015-08-05 |  | 0.678% | 30.9% | 356 |
| BLOX@2012-04-20 |  | 0.613% | 28.0% | 905 |
| EVH@2015-06-05 | EVH | 0.572% | 26.1% | 1300 |
| FMI@2013-09-25 |  | -0.572% | -26.1% | 862 |
| DGIT@2004-01-02 |  | -0.568% | -25.9% | 543 |
| TQNT@2004-01-02 |  | 0.530% | 24.2% | 670 |
| GMS@2016-05-26 | GMS | -0.490% | -22.3% | 1090 |
| SWIR@2004-01-02 | SWIR | 0.471% | 21.5% | 1887 |
| GBX@2004-01-02 | GBX | -0.451% | -20.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.09323 | 71.6% | 6.6728% | 30.5% |  |
| 2012-06-06 | DGIT@2004-01-02 | DGIT | -0.15084 | 26.5% | -3.9951% | -18.3% |  |
| 2013-07-25 | TQNT@2004-01-02 | TQNT | 0.15698 | 17.5% | 2.7512% | 12.6% |  |
| 2013-02-19 | DGIT@2004-01-02 | DGIT | -0.09430 | -28.2% | 2.6568% | 12.1% |  |
| 2012-05-10 | DGIT@2004-01-02 | DGIT | -0.13602 | -19.1% | 2.5992% | 11.9% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.10545 | 24.4% | 2.5691% | 11.7% |  |
| 2015-11-02 | MDAS@2007-12-13 | MDAS | 0.08140 | 30.9% | 2.5164% | 11.5% |  |
| 2012-07-17 | DGIT@2004-01-02 | DGIT | -0.09031 | 22.8% | -2.0581% | -9.4% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | 0.05444 | -37.6% | -2.0469% | -9.4% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.04233 | -45.5% | -1.9256% | -8.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: 300% of the gross P&L (55% of the absolute contributions); top 10 names: 231%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 1.49% against 1.15%).
- Against the market: long side 1.18% a year (Sharpe 0.16), short side 0.14% (Sharpe 0.02; positive = its names lagged the market); long share 89%. Raw: long 8.62%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.17% | 0.02 | 0.39 |
| mid | 100% | 1.15% | 0.17 | 0.36 |
| high | -15% | -0.18% | -0.11 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TQNT@2004-01-02 |  | 0.858% | 74.8% | 654 |
| SUP@2004-01-02 | SUP | 0.815% | 71.1% | 1701 |
| GCP@2016-02-04 | GCP | -0.812% | -70.8% | 1204 |
| NSI@2004-05-11 |  | 0.663% | 57.8% | 1762 |
| FMI@2013-09-25 |  | -0.625% | -54.5% | 818 |
| REZI@2018-10-29 | REZI | 0.615% | 53.6% | 103 |
| AMHC@2004-01-02 | TVTY | -0.595% | -51.9% | 2429 |
| BLOX@2012-04-20 |  | 0.588% | 51.2% | 854 |
| TSAI@2004-01-02 | ACIW | 0.578% | 50.4% | 2429 |
| MDAS@2007-12-13 |  | 0.563% | 49.1% | 1010 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.33425 | 24.4% | 8.1434% | 71.1% |  |
| 2013-10-29 | NSI@2004-05-11 | NTRI | 0.29055 | 20.7% | 6.0160% | 52.5% |  |
| 2013-02-19 | DGIT@2004-01-02 | DGIT | -0.16651 | -28.2% | 4.6912% | 40.9% |  |
| 2015-11-02 | MDAS@2007-12-13 | MDAS | 0.14730 | 30.9% | 4.5534% | 39.7% |  |
| 2012-05-10 | DGIT@2004-01-02 | DGIT | -0.20040 | -19.1% | 3.8295% | 33.4% |  |
| 2012-06-06 | DGIT@2004-01-02 | DGIT | -0.14158 | 26.5% | -3.7500% | -32.7% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.07600 | -45.5% | -3.4569% | -30.2% |  |
| 2013-07-25 | TQNT@2004-01-02 | TQNT | 0.18474 | 17.5% | 3.2377% | 28.3% |  |
| 2020-05-12 | CVLT@2006-09-22 | CVLT | 0.17674 | -17.7% | -3.1270% | -27.3% |  |
| 2012-12-20 | GBX@2004-01-02 | GBX | -0.25471 | -11.9% | 3.0279% | 26.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.21 | -0.46 |

## Trials

Trials in this window, every evaluation counted: **66,103**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
