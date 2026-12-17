# r2_pr2_lowrisk_short_leg_kink__smax_k70

Only the SMAX hinge, kink at 0.7.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.79 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.93 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -6% / 12% / -5% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 2.89 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 2.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.95 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 8.9% |
| cost-model cost a year | 2.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / 0.77% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.62 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.75 | 0.57 |
| residual Sharpe after momentum and reversal | 0.79 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.62 |
| rank IC x 100 | 0.27 | 0.20 |
| IC t-stat | 2.89 | 2.08 |
| P&L t-stat, gross, unsmoothed | 1.95 | 1.68 |
| Sharpe, gross, best-net half-life | 0.86 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.10 |
| best-net half-life | 10 | 10 |
| style R² | 0.36 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.92 | **0.79** | -0.11 | 0.23 | 0.26 |
| unsmoothed (h0) | 0.75 | 0.36 | -0.03 | 0.38 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.18 | -0.04 | -0.07 | 0.02 | 0.19 | -0.32 | -0.33 | -0.03 | -0.32 | 0.14 | 0.22 | 0.17 | 0.05 | -0.03 | 0.36 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | 0.75 | -1.58% | 2.93% | 23.3% |
| 2 | -0.10 | 0.86 | -0.21% | 1.75% | 13.9% |
| 5 | 0.10 | 0.92 | 0.21% | 1.35% | 10.7% |
| 10 | 0.16 | 0.86 | 0.32% | 1.13% | 8.9% |
| 20 | 0.09 | 0.65 | 0.18% | 0.93% | 7.4% |
| 40 | -0.08 | 0.35 | -0.19% | 0.77% | 6.1% |
| 60 | -0.18 | 0.19 | -0.45% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.25 | 0.25 | 0.27 | 0.26 | 0.21 | 0.19 | 0.18 | 0.20 | 0.19 | 0.12 | 0.08 | 0.06 | 0.06 | 0.08 | 0.08 | 0.07 | 0.04 | 0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 2.00 | 0.79 | 1.82 | -0.96 | 1.98 | 1.03 |
| 2013 | 0.36 | -0.59 | -1.96 | -1.03 | -4.21 | -0.45 | -1.53 |
| 2014 | 0.15 | 1.18 | -0.14 | 0.55 | -2.15 | 0.98 | -0.05 |
| 2015 | -0.03 | -0.27 | -1.35 | -0.56 | -2.81 | -0.17 | -1.02 |
| 2016 | -0.04 | 2.42 | 1.36 | 1.79 | -0.40 | 2.11 | 1.23 |
| 2017 | 0.58 | -0.00 | -1.10 | 0.20 | -2.21 | -0.08 | -0.96 |
| 2018 | 0.09 | -0.60 | -1.59 | -0.20 | -2.49 | -0.52 | -1.29 |
| 2019 | 0.16 | 1.20 | 0.24 | 0.55 | -1.61 | 0.95 | 0.16 |
| 2020 | 0.96 | 2.13 | 1.73 | 2.15 | 1.49 | 2.09 | 1.72 |
| 2021 | -0.12 | 0.60 | -0.21 | 0.17 | -1.34 | 0.65 | -0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.92

- Top 1% of name-days: -6% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.83% against 1.81%).
- Against the market: long side 0.93% a year (Sharpe 1.21), short side 0.91% (Sharpe 0.54; positive = its names lagged the market); long share 51%. Raw: long 8.75%, short -6.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.68% | 0.73 | 0.33 |
| mid | 37% | 0.67% | 0.76 | 0.33 |
| high | 25% | 0.46% | 0.36 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.049% | -2.7% | 2285 |
| TDSC@2004-01-02 | DDD | -0.047% | -2.6% | 2434 |
| OSTK@2004-01-02 | OSTK | -0.042% | -2.3% | 2181 |
| AVII@2004-01-02 | SRPT | 0.035% | 1.9% | 2328 |
| SRNE@2013-10-25 | SRNE | 0.035% | 1.9% | 839 |
| TGI@2004-01-02 | TGI | 0.030% | 1.7% | 2517 |
| WTW@2004-01-02 | WW | -0.027% | -1.5% | 2411 |
| PTCT@2013-06-20 | PTCT | 0.027% | 1.5% | 1780 |
| LXU@2004-01-02 | LXU | -0.027% | -1.5% | 1571 |
| ARRY@2004-01-02 |  | -0.027% | -1.5% | 1026 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00135 | 193.5% | -0.2617% | -1.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00125 | 134.8% | -0.1689% | -0.9% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00236 | 64.4% | -0.1517% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00047 | 295.4% | 0.1385% | 0.8% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00211 | -62.9% | 0.1326% | 0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00091 | 146.0% | -0.1325% | -0.7% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00183 | 70.0% | -0.1283% | -0.7% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00219 | 55.7% | -0.1219% | -0.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00136 | 87.7% | -0.1192% | -0.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00139 | -84.5% | 0.1177% | 0.7% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.75

- Top 1% of name-days: -52% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.72% against 1.60%).
- Against the market: long side 0.82% a year (Sharpe 1.10), short side 0.81% (Sharpe 0.40; positive = its names lagged the market); long share 50%. Raw: long 8.64%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.45% | 0.51 | 0.33 |
| mid | 53% | 0.85% | 0.88 | 0.33 |
| high | 19% | 0.31% | 0.25 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.045% | -2.8% | 2434 |
| OSTK@2004-01-02 | OSTK | -0.036% | -2.3% | 2181 |
| GME@2004-01-02 | GME | -0.034% | -2.1% | 2285 |
| PCR@2004-01-02 | TPC | 0.033% | 2.1% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.032% | 2.0% | 1780 |
| CARA@2014-01-31 | CARA | 0.030% | 1.9% | 1336 |
| GBX@2004-01-02 | GBX | 0.029% | 1.8% | 2517 |
| ARRY@2004-01-02 |  | -0.029% | -1.8% | 1026 |
| ANGI@2011-11-17 | ANGI | -0.028% | -1.8% | 1948 |
| THC@2004-01-02 | THC | 0.028% | 1.7% | 2472 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00133 | 193.5% | -0.2568% | -1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00087 | 230.9% | -0.2013% | -1.3% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00080 | 229.0% | -0.1822% | -1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00108 | 134.8% | -0.1455% | -0.9% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00227 | 55.7% | -0.1262% | -0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00111 | 112.4% | -0.1252% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00131 | 95.2% | -0.1245% | -0.8% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00191 | 64.4% | -0.1230% | -0.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00136 | 87.7% | -0.1193% | -0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00124 | 95.1% | -0.1183% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.34 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **2,186**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
