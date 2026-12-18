# r2_fq2_cbop_true__fresh

The main score only in the 30 sessions after the filing that revealed it (names outside held at 0).

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.60 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.77 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -106% / 13% / 32% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.88 |
| IC t-stat (Newey-West, 10 lags) | 5.69 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0063 / 5.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.53 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.07 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.55 | -0.03 |
| residual Sharpe after momentum and reversal | 0.60 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.24 |
| rank IC x 100 | 0.36 | 0.41 |
| IC t-stat | 5.69 | 4.28 |
| P&L t-stat, gross, unsmoothed | 1.53 | -0.09 |
| Sharpe, gross, best-net half-life | 0.55 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.60** | 0.06 | -0.06 | 0.03 |
| unsmoothed (h0) | 0.55 | 0.49 | 0.09 | 0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.17 | -0.28 | 0.10 | 0.01 | -0.17 | 0.10 | 0.11 | 0.06 | 0.15 | -0.01 | -0.12 | 0.35 | -0.08 | -0.02 | 0.28 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | 0.55 | -1.34% | 2.54% | 20.1% |
| 2 | -0.32 | 0.42 | -0.79% | 1.58% | 12.5% |
| 5 | -0.15 | 0.43 | -0.34% | 1.05% | 8.3% |
| 10 | 0.02 | 0.46 | 0.03% | 0.65% | 5.2% |
| 20 | 0.10 | 0.44 | 0.19% | 0.43% | 3.4% |
| 40 | 0.19 | 0.49 | 0.37% | 0.33% | 2.6% |
| 60 | 0.26 | 0.55 | 0.50% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.33 | 0.32 | 0.30 | 0.29 | 0.29 | 0.28 | 0.29 | 0.31 | 0.31 | 0.30 | 0.30 | 0.30 | 0.31 | 0.31 | 0.30 | 0.28 | 0.28 | 0.28 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | -1.02 | -1.34 | -0.64 | -1.89 | -1.02 | -1.34 |
| 2013 | -0.04 | -0.82 | -1.17 | -1.43 | -2.85 | -0.82 | -1.17 |
| 2014 | 0.32 | -0.08 | -0.39 | 0.81 | -0.49 | -0.08 | -0.39 |
| 2015 | 0.35 | 2.07 | 1.73 | 1.35 | 0.09 | 2.07 | 1.73 |
| 2016 | 0.11 | 0.13 | -0.22 | -0.53 | -1.80 | 0.13 | -0.22 |
| 2017 | 0.46 | -0.42 | -0.76 | 0.20 | -0.96 | -0.42 | -0.76 |
| 2018 | 0.78 | 2.34 | 2.01 | 2.13 | 0.86 | 2.34 | 2.01 |
| 2019 | 0.28 | -0.93 | -1.28 | 2.10 | 0.82 | -0.93 | -1.28 |
| 2020 | 0.17 | 0.17 | -0.08 | -0.80 | -1.57 | 0.17 | -0.08 |
| 2021 | 0.93 | 2.61 | 2.41 | 2.01 | 1.32 | 2.61 | 2.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: -106% of the gross P&L (13% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.43% against 1.06%).
- Against the market: long side 0.95% a year (Sharpe 0.50), short side 0.09% (Sharpe 0.04; positive = its names lagged the market); long share 91%. Raw: long 8.82%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.38% | 0.37 | 0.32 |
| mid | 25% | 0.27% | 0.24 | 0.34 |
| high | 39% | 0.41% | 0.43 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.081% | -7.7% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.078% | 7.4% | 695 |
| GME@2004-01-02 | GME | -0.075% | -7.0% | 2259 |
| STMP@2004-01-02 |  | 0.073% | 6.9% | 2424 |
| MED@2004-01-02 | MED | 0.065% | 6.2% | 2465 |
| TASR@2004-01-02 | AXON | 0.063% | 5.9% | 2179 |
| ENPH@2012-03-30 | ENPH | 0.060% | 5.7% | 705 |
| UBNT@2011-10-14 | UI | 0.058% | 5.5% | 2300 |
| MANH@2004-01-02 | MANH | 0.051% | 4.8% | 2480 |
| ABMD@2004-01-02 | ABMD | 0.051% | 4.8% | 2410 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00131 | 295.4% | -0.3877% | -3.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00228 | 168.1% | -0.3827% | -3.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00234 | 130.4% | 0.3050% | 2.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00164 | 171.6% | -0.2817% | -2.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00135 | 170.8% | -0.2302% | -2.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00164 | 134.8% | -0.2218% | -2.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00297 | 70.5% | 0.2093% | 2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00140 | 145.0% | -0.2027% | -1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00101 | 193.5% | -0.1953% | -1.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00252 | 68.6% | -0.1727% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: -37% of the gross P&L (18% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.99% against 1.45%).
- Against the market: long side 1.75% a year (Sharpe 0.67), short side -0.33% (Sharpe -0.11; positive = its names lagged the market); long share 123%. Raw: long 9.63%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 0.92% | 0.57 | 0.31 |
| mid | 49% | 0.71% | 0.43 | 0.33 |
| high | -13% | -0.19% | -0.11 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.252% | -17.4% | 930 |
| CVM@2004-01-02 | CVM | -0.183% | -12.7% | 273 |
| BLI@2004-01-02 | BIG | 0.180% | 12.4% | 1237 |
| FIZ@2004-01-02 | FIZZ | 0.159% | 11.0% | 696 |
| HIBB@2004-01-02 | HIBB | 0.157% | 10.8% | 1210 |
| CREE@2004-01-02 | WOLF | -0.138% | -9.5% | 1209 |
| BBBY@2004-01-02 | BBBY | -0.129% | -8.9% | 988 |
| KMX@2004-01-02 | KMX | -0.128% | -8.9% | 1183 |
| DBRN@2004-01-02 | ASNA | -0.117% | -8.1% | 508 |
| JCP@2004-01-02 | JCP | 0.105% | 7.2% | 668 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.02487 | 72.5% | -1.8039% | -12.5% |  |
| 2021-01-27 | FIZ@2004-01-02 | FIZZ | 0.02852 | 40.2% | 1.1458% | 7.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00640 | 168.1% | -1.0751% | -7.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01061 | 92.7% | -0.9836% | -6.8% |  |
| 2021-01-28 | PETS@2004-01-23 | PETS | 0.03407 | -26.4% | -0.8985% | -6.2% |  |
| 2021-01-29 | CVM@2004-01-02 | CVM | -0.03076 | 28.6% | -0.8799% | -6.1% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.01294 | 52.1% | 0.6746% | 4.7% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.01195 | 55.5% | -0.6627% | -4.6% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | -0.01439 | 43.4% | -0.6255% | -4.3% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.01047 | 57.4% | -0.6012% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.30 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **5,098**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
