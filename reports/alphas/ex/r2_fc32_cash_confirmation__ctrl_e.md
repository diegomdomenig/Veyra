# r2_fc32_cash_confirmation__ctrl_e

Control on the main's book: e = clip(eps_sue, +-3) / 3 alone (plain earnings drift), held 60 sessions from the 10-Q.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.05** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.28 / -0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.07 / 0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1309% / 13% / -127% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.88 |
| IC t-stat (Newey-West, 10 lags) | 5.71 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0054 / 5.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / -0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | -0.01 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | -0.01 | -0.05 |
| residual Sharpe after momentum and reversal | -0.28 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.03 |
| rank IC x 100 | 0.44 | 0.52 |
| IC t-stat | 5.71 | 5.58 |
| P&L t-stat, gross, unsmoothed | -0.02 | -0.14 |
| Sharpe, gross, best-net half-life | 0.05 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.26 |
| best-net half-life | 60 | 40 |
| style R² | 0.49 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.05 | **-0.28** | 0.27 | 0.01 | 0.44 |
| unsmoothed (h0) | -0.01 | -0.35 | 0.26 | 0.00 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.19 | -0.04 | 0.03 | -0.01 | -0.05 | 0.58 | -0.03 | 0.20 | 0.20 | -0.22 | -0.25 | 0.03 | -0.12 | 0.31 | 0.49 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | -0.01 | -1.29% | 1.03% | 8.2% |
| 2 | -0.58 | -0.04 | -1.01% | 0.70% | 5.5% |
| 5 | -0.51 | -0.05 | -0.88% | 0.54% | 4.3% |
| 10 | -0.45 | -0.05 | -0.78% | 0.44% | 3.5% |
| 20 | -0.35 | 0.01 | -0.62% | 0.38% | 3.0% |
| 40 | -0.29 | 0.04 | -0.52% | 0.34% | 2.7% |
| 60 | -0.26 | 0.05 | -0.47% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.42 | 0.40 | 0.39 | 0.38 | 0.35 | 0.34 | 0.34 | 0.33 | 0.33 | 0.33 | 0.33 | 0.33 | 0.32 | 0.31 | 0.31 | 0.32 | 0.31 | 0.32 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 1.33 | 0.99 | 0.70 | -0.11 | 1.33 | 0.99 |
| 2013 | 0.25 | -1.16 | -1.63 | -1.67 | -2.91 | -1.16 | -1.63 |
| 2014 | 0.58 | 0.87 | 0.33 | 0.15 | -1.12 | 0.87 | 0.33 |
| 2015 | 1.14 | 1.29 | 0.98 | 1.40 | 0.61 | 1.29 | 0.98 |
| 2016 | 0.41 | -1.21 | -1.53 | -0.49 | -1.36 | -1.21 | -1.53 |
| 2017 | 0.94 | -0.05 | -0.41 | 1.21 | 0.25 | -0.05 | -0.41 |
| 2018 | 0.02 | -0.37 | -0.75 | -1.21 | -2.17 | -0.37 | -0.75 |
| 2019 | -0.25 | -1.94 | -2.33 | -1.78 | -2.70 | -1.94 | -2.33 |
| 2020 | 0.10 | -0.40 | -0.61 | -0.81 | -1.22 | -0.40 | -0.61 |
| 2021 | 0.72 | 1.85 | 1.57 | 2.11 | 1.42 | 1.85 | 1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.05

- Top 1% of name-days: -1309% of the gross P&L (13% of the absolute contributions); top 10 names: -127%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.12% against 0.10%).
- Against the market: long side 0.19% a year (Sharpe 0.15), short side -0.09% (Sharpe -0.08; positive = its names lagged the market); long share 196%. Raw: long 8.06%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.01% | 0.01 | 0.29 |
| mid | 98% | 0.10% | 0.11 | 0.32 |
| high | -8% | -0.01% | -0.01 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMZN@2004-01-02 | AMZN | -0.058% | -59.3% | 2517 |
| CRM@2004-06-23 | CRM | -0.053% | -54.0% | 2517 |
| GPS@2004-01-02 | GPS | -0.046% | -46.7% | 2517 |
| W@2014-10-02 | W | -0.041% | -42.2% | 1294 |
| NFLX@2004-01-02 | NFLX | 0.040% | 41.1% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.038% | -38.5% | 973 |
| NIHD@2004-01-02 | NIHD | 0.037% | 37.7% | 420 |
| EDMC@2009-10-02 | EDMC | 0.036% | 36.2% | 109 |
| STRP@2013-08-01 |  | -0.035% | -35.4% | 565 |
| HD@2004-01-02 | HD | 0.033% | 33.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00158 | 171.6% | -0.2704% | -27.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00137 | 121.7% | -0.1665% | -17.0% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00328 | -48.4% | -0.1588% | -16.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00119 | 130.0% | 0.1541% | 15.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00100 | 151.2% | -0.1517% | -15.5% |  |
| 2012-04-27 | AMZN@2004-01-02 | AMZN | -0.00958 | 15.7% | -0.1508% | -15.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00152 | 95.9% | 0.1455% | 14.9% |  |
| 2012-01-31 | RSH@2004-01-02 | RSH | -0.00465 | -29.8% | 0.1387% | 14.2% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00233 | 58.7% | 0.1365% | 13.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00148 | 91.1% | 0.1351% | 13.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: 11899% of the gross P&L (12% of the absolute contributions); top 10 names: -353%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.00% against -0.01%).
- Against the market: long side 0.38% a year (Sharpe 0.30), short side -0.40% (Sharpe -0.35; positive = its names lagged the market); long share -2169%. Raw: long 8.25%, short -8.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -703% | 0.07% | 0.09 | 0.29 |
| mid | 2069% | -0.21% | -0.25 | 0.32 |
| high | -1267% | 0.13% | 0.13 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.064% | 633.3% | 878 |
| DDS@2004-01-02 | DDS | 0.060% | -587.5% | 2284 |
| FSLR@2006-11-17 | FSLR | 0.052% | -507.1% | 2270 |
| NFLX@2004-01-02 | NFLX | 0.045% | -445.5% | 2321 |
| EDMC@2009-10-02 | EDMC | 0.042% | -409.0% | 106 |
| CRM@2004-06-23 | CRM | -0.039% | 387.8% | 2348 |
| UNFI@2004-01-02 | UNFI | 0.039% | -379.2% | 956 |
| W@2014-10-02 | W | -0.035% | 347.3% | 1175 |
| CSC@2004-01-02 |  | -0.031% | 305.7% | 994 |
| ASPS@2009-08-10 | ASPS | -0.031% | 301.3% | 1601 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.01315 | 18.5% | -0.2438% | 240.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00100 | 193.5% | 0.1942% | -191.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00055 | 295.4% | -0.1639% | 161.4% |  |
| 2012-02-23 | DDS@2004-01-02 | DDS | 0.01513 | 10.8% | 0.1632% | -160.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00153 | 92.5% | 0.1415% | -139.4% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00750 | 18.8% | -0.1410% | 138.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00091 | 151.2% | -0.1379% | 135.8% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.00258 | 51.7% | -0.1332% | 131.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00115 | 112.2% | -0.1290% | 127.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00133 | 95.2% | 0.1266% | -124.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.38 | 0.62 |

## Trials

Trials in this window, every evaluation counted: **78,087**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
