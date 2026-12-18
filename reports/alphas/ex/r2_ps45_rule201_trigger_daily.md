# r2_ps45_rule201_trigger_daily

Close panel (d = t-1): +1 if day t-1's regular-session low was 10% or more below the close of t-2 (Rule 201 triggered), -1 for near misses (7-10% below), 0 for other names, held 1 session; the restricted day has passed: the catalogue's no-give-back test.

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.01** |
| Sharpe, gross, unsmoothed | -1.55 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.01 / -1.54 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.15 / -1.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -908% / 25% / 44% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.82 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0343 / -6.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -4.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -2.00 |
| annual return, net of 5 bps | -1.37% |
| daily turnover | 9.4% |
| cost-model cost a year | 7.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / -0.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | 0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -1.55 | -1.53 |
| residual Sharpe after momentum and reversal | 0.01 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.15 |
| rank IC x 100 | 0.18 | -0.05 |
| IC t-stat | 0.82 | -0.31 |
| P&L t-stat, gross, unsmoothed | -4.65 | -4.69 |
| Sharpe, gross, best-net half-life | 0.01 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.01 | **0.01** | 0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | -1.55 | -1.54 | -0.03 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.14 | -0.23 | -0.01 | 0.05 | -0.09 | -0.01 | -0.00 | -0.05 | 0.14 | 0.06 | 0.02 | 0.16 | 0.09 | -0.08 | 0.10 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.03 | -1.55 | -34.39% | 20.95% | 166.3% |
| 2 | -3.09 | -1.48 | -13.80% | 6.96% | 55.3% |
| 5 | -2.02 | -0.93 | -7.27% | 3.68% | 29.2% |
| 10 | -1.30 | -0.53 | -4.34% | 2.34% | 18.6% |
| 20 | -0.77 | -0.20 | -2.54% | 1.63% | 12.9% |
| 40 | -0.48 | -0.04 | -1.67% | 1.28% | 10.2% |
| 60 | -0.38 | 0.01 | -1.37% | 1.18% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.28 | -0.03 | -0.01 | -0.37 | -0.36 | -0.47 | -0.26 | -0.17 | -0.11 | -0.38 | -0.18 | -0.28 | -0.20 | -0.57 | -0.25 | -0.52 | 0.00 | -0.17 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | -0.25 | -0.70 | -1.13 | -3.74 | -0.25 | -0.70 |
| 2013 | -0.25 | -0.39 | -0.83 | -0.68 | -3.09 | -0.39 | -0.83 |
| 2014 | 0.39 | 0.86 | 0.47 | 0.39 | -2.42 | 0.86 | 0.47 |
| 2015 | -0.46 | -0.54 | -0.94 | -3.67 | -6.30 | -0.54 | -0.94 |
| 2016 | 0.73 | 1.34 | 0.85 | -0.87 | -3.29 | 1.34 | 0.85 |
| 2017 | -0.24 | -1.37 | -1.80 | -3.02 | -5.56 | -1.37 | -1.80 |
| 2018 | 0.10 | -0.40 | -0.88 | -3.86 | -6.84 | -0.40 | -0.88 |
| 2019 | 0.36 | -1.21 | -1.49 | -1.17 | -3.11 | -1.21 | -1.49 |
| 2020 | 0.73 | 0.12 | -0.41 | -0.39 | -3.42 | 0.12 | -0.41 |
| 2021 | 0.22 | 1.38 | 1.08 | -1.43 | -3.63 | 1.38 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.01

- Top 1% of name-days: -908% of the gross P&L (25% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.51% against 0.05%).
- Against the market: long side 0.22% a year (Sharpe 0.07), short side -0.17% (Sharpe -0.04; positive = its names lagged the market); long share 417%. Raw: long 8.10%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1437% | -0.78% | -0.37 | 0.37 |
| mid | 709% | 0.38% | 0.18 | 0.35 |
| high | 828% | 0.45% | 0.22 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALLK@2018-07-19 | ALLK | -0.386% | -715.6% | 610 |
| MARA@2014-07-28 | MARA | 0.385% | 713.4% | 251 |
| MOXC@2016-11-15 | MOXC | 0.200% | 370.5% | 85 |
| AVII@2004-01-02 | SRPT | -0.168% | -311.1% | 2327 |
| PBYI@2012-10-19 | PBYI | -0.166% | -307.5% | 1951 |
| CWEI@2004-01-02 |  | 0.158% | 292.0% | 1340 |
| ZAGG@2009-11-10 | ZAGG | -0.157% | -291.6% | 1087 |
| CCw@2015-06-19 | CC | 0.153% | 283.7% | 1385 |
| FCEL@2004-01-02 | FCEL | 0.151% | 280.0% | 273 |
| FUV@2017-09-21 | FUV | -0.145% | -269.5% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.02967 | 110.5% | -3.2786% | -608.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00519 | 295.4% | -1.5323% | -284.3% |  |
| 2017-11-02 | ZAGG@2009-11-10 | ZAGG | -0.07391 | 20.1% | -1.4828% | -275.2% |  |
| 2021-01-05 | MARA@2014-07-28 | MARA | 0.05313 | 23.4% | 1.2451% | 231.0% |  |
| 2021-08-03 | MOXC@2016-11-15 | MOXC | -0.04549 | -24.7% | 1.1248% | 208.7% |  |
| 2021-09-07 | XSPL@2018-05-03 | BBIG | 0.04731 | 21.1% | 0.9960% | 184.8% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | -0.02628 | -35.6% | 0.9367% | 173.8% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.01915 | 47.2% | 0.9027% | 167.5% |  |
| 2021-07-02 | ATOS@2012-11-08 | ATOS | 0.05609 | -16.1% | -0.9027% | -167.5% |  |
| 2014-03-05 | ARWR@2004-09-03 | ARWR | 0.03662 | 24.5% | 0.8956% | 166.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -1.55

- Top 1% of name-days: 122% of the gross P&L (60% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe -1.69 (return a year -12.68% against -13.19%).
- Against the market: long side -9.75% a year (Sharpe -1.33), short side -3.44% (Sharpe -0.41; positive = its names lagged the market); long share 74%. Raw: long -2.04%, short -11.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | -7.14% | -1.27 | 0.35 |
| mid | 37% | -4.82% | -0.92 | 0.34 |
| high | 9% | -1.23% | -0.27 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.845% | -6.4% | 2285 |
| ZONA@2004-01-02 | RPRX | -0.570% | 4.3% | 650 |
| MGNX@2013-10-10 | MGNX | 0.530% | -4.0% | 1730 |
| DERM@2014-10-03 |  | -0.445% | 3.4% | 745 |
| BAS@2005-12-09 | BAS | -0.344% | 2.6% | 1349 |
| TACX@2004-01-27 | HMNY | -0.340% | 2.6% | 81 |
| RCPT@2013-05-09 |  | -0.322% | 2.4% | 327 |
| MJES@2005-01-26 | PTE | -0.315% | 2.4% | 271 |
| CRC@2014-12-01 | CRC | 0.300% | -2.3% | 935 |
| SFIX@2017-11-17 | SFIX | -0.299% | 2.3% | 791 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.04925 | 130.4% | 6.4235% | -4.9% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.06754 | 73.9% | 4.9878% | -3.8% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.06281 | 76.3% | -4.7953% | 3.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.04955 | 84.4% | -4.1802% | 3.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.03626 | 95.2% | -3.4529% | 2.6% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.04319 | 74.1% | -3.2022% | 2.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.03593 | 87.0% | -3.1257% | 2.4% |  |
| 2017-12-28 | TACX@2004-01-27 | HMNY | -0.10911 | 28.0% | -3.0567% | 2.3% |  |
| 2014-06-10 | RCPT@2013-05-09 | RCPT | -0.08288 | 36.8% | -3.0485% | 2.3% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.04819 | -60.0% | 2.8912% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.18 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **45,810**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
