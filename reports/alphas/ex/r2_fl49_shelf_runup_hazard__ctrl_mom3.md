# r2_fl49_shelf_runup_hazard__ctrl_mom3

FL49 control: 3-month industry-adjusted momentum, U (z of the industry-adjusted log return over the 63 sessions to t-1), every name.

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.22** |
| Sharpe, gross, unsmoothed | -0.47 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.17 / -0.40 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.22 / -0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -189% / 14% / 35% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.34 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.35% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / -0.11% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.10 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.47 | -0.43 |
| residual Sharpe after momentum and reversal | -0.17 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.12 |
| rank IC x 100 | 0.24 | 0.24 |
| IC t-stat | 1.34 | 1.11 |
| P&L t-stat, gross, unsmoothed | -1.36 | -1.36 |
| Sharpe, gross, best-net half-life | 0.22 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.84 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.22 | **-0.17** | 0.95 | -0.11 | 0.87 |
| unsmoothed (h0) | -0.47 | -0.40 | 0.48 | -0.57 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.22 | 0.09 | 0.06 | -0.04 | -0.09 | 0.85 | 0.07 | 0.31 | 0.30 | -0.34 | -0.36 | -0.26 | -0.26 | 0.24 | 0.84 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | -0.47 | -4.11% | 1.96% | 15.6% |
| 2 | -0.67 | -0.36 | -2.58% | 0.93% | 7.4% |
| 5 | -0.49 | -0.25 | -1.88% | 0.68% | 5.4% |
| 10 | -0.34 | -0.13 | -1.34% | 0.57% | 4.5% |
| 20 | -0.18 | 0.00 | -0.73% | 0.49% | 3.9% |
| 40 | -0.01 | 0.14 | -0.06% | 0.44% | 3.5% |
| 60 | 0.08 | 0.22 | 0.35% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.25 | 0.24 | 0.29 | 0.30 | 0.30 | 0.33 | 0.33 | 0.36 | 0.38 | 0.39 | 0.41 | 0.44 | 0.47 | 0.45 | 0.42 | 0.41 | 0.43 | 0.47 | 0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | -0.59 | -0.78 | -1.80 | -2.66 | -0.59 | -0.78 |
| 2013 | 0.16 | 0.74 | 0.50 | 0.48 | -0.64 | 0.74 | 0.50 |
| 2014 | 0.27 | -0.05 | -0.26 | 0.56 | -0.23 | -0.05 | -0.26 |
| 2015 | 1.30 | 1.14 | 1.01 | 0.86 | 0.26 | 1.14 | 1.01 |
| 2016 | -0.32 | -1.63 | -1.82 | -1.21 | -1.97 | -1.63 | -1.82 |
| 2017 | 0.33 | 0.58 | 0.41 | 0.12 | -0.71 | 0.58 | 0.41 |
| 2018 | 0.68 | 1.26 | 1.10 | 0.55 | -0.25 | 1.26 | 1.10 |
| 2019 | -0.33 | -0.84 | -0.99 | -1.36 | -2.10 | -0.84 | -0.99 |
| 2020 | 0.08 | 0.06 | -0.03 | -1.35 | -1.63 | 0.06 | -0.03 |
| 2021 | 0.57 | 1.44 | 1.30 | -0.40 | -0.98 | 1.44 | 1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.22

- Top 1% of name-days: -189% of the gross P&L (14% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 1.02% against 1.01%).
- Against the market: long side 1.15% a year (Sharpe 0.44), short side -0.11% (Sharpe -0.05; positive = its names lagged the market); long share 111%. Raw: long 8.99%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.13% | -0.09 | 0.33 |
| mid | 75% | 0.75% | 0.39 | 0.34 |
| high | 38% | 0.39% | 0.19 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.128% | 12.8% | 2285 |
| PBYI@2012-10-19 | PBYI | -0.058% | -5.8% | 1909 |
| ENPH@2012-03-30 | ENPH | 0.056% | 5.6% | 947 |
| IMMU@2004-01-02 |  | 0.054% | 5.4% | 884 |
| MRTX@2013-07-15 | MRTX | 0.045% | 4.5% | 1070 |
| STRP@2013-08-01 |  | 0.045% | 4.5% | 523 |
| SEDG@2015-03-26 | SEDG | 0.044% | 4.4% | 1407 |
| MGNX@2013-10-10 | MGNX | -0.043% | -4.3% | 1700 |
| NVDA@2004-01-02 | NVDA | 0.042% | 4.2% | 2517 |
| AEGR@2010-10-22 | AEGR | 0.041% | 4.1% | 775 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00179 | 295.4% | -0.5293% | -5.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00242 | 134.8% | 0.3270% | 3.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00227 | 103.9% | 0.2361% | 2.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00239 | 95.2% | 0.2275% | 2.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00240 | 92.7% | 0.2227% | 2.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00162 | 130.0% | -0.2105% | -2.1% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00303 | 59.9% | -0.1812% | -1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00097 | 171.6% | -0.1667% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00072 | 230.9% | -0.1660% | -1.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00244 | 67.9% | 0.1654% | 1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.47

- Top 1% of name-days: 118% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe -0.48 (return a year -1.88% against -1.90%).
- Against the market: long side -0.63% a year (Sharpe -0.31), short side -1.28% (Sharpe -0.55; positive = its names lagged the market); long share 33%. Raw: long 7.24%, short -9.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | -0.54% | -0.39 | 0.34 |
| mid | 38% | -0.73% | -0.46 | 0.34 |
| high | 33% | -0.63% | -0.35 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.091% | -4.8% | 2285 |
| AMC@2013-12-18 | AMC | 0.055% | -2.9% | 1449 |
| DXPE@2004-01-02 | DXPE | -0.042% | 2.2% | 2161 |
| SGMS@2004-01-02 | SGMS | 0.041% | -2.2% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.038% | 2.0% | 1532 |
| APA@2004-01-02 | APA | -0.036% | 1.9% | 2496 |
| AVII@2004-01-02 | SRPT | -0.036% | 1.9% | 2286 |
| ASPS@2009-08-10 | ASPS | -0.035% | 1.8% | 2181 |
| MGNX@2013-10-10 | MGNX | -0.034% | 1.8% | 1700 |
| WLL@2004-01-02 | WLL | 0.033% | -1.8% | 2077 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00109 | 295.4% | -0.3217% | 1.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00251 | 95.2% | 0.2388% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00120 | 193.5% | 0.2316% | -1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00159 | 134.8% | 0.2147% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00102 | 171.6% | -0.1745% | 0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00120 | 130.0% | -0.1555% | 0.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00160 | 92.7% | 0.1480% | -0.8% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00128 | 108.3% | 0.1388% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00102 | 130.4% | -0.1331% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00111 | 119.6% | -0.1324% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.26 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **49,954**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
