# r2_pm59_seasonality_resid__fac

Raw minus residual over years 1-4: the market, beta and industry part (variant f).

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.10** |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.00 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.13 / -0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 17% / -18% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.15 |
| IC t-stat (Newey-West, 10 lags) | -0.47 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.79 |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -1.15 |
| annual return, net of 5 bps | -1.43% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.56% / -0.07% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.10 | -0.30 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | -0.24 | -0.41 |
| residual Sharpe after momentum and reversal | 0.00 | -0.33 |
| Sharpe, gross, returns clipped at ±30% | -0.13 | -0.31 |
| rank IC x 100 | -0.05 | -0.04 |
| IC t-stat | -0.47 | -0.27 |
| P&L t-stat, gross, unsmoothed | -0.82 | -1.29 |
| Sharpe, gross, best-net half-life | -0.27 | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 | -0.58 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.10 | **0.00** | -0.11 | -0.02 | 0.05 |
| unsmoothed (h0) | -0.24 | -0.19 | -0.09 | 0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.04 | -0.16 | 0.01 | 0.03 | -0.18 | -0.33 | 0.09 | -0.33 | 0.04 | 0.23 | 0.25 | 0.13 | 0.23 | -0.27 | 0.25 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.09 | -0.24 | -4.85% | 4.04% | 32.0% |
| 2 | -1.03 | -0.12 | -2.37% | 1.85% | 14.7% |
| 5 | -0.79 | -0.10 | -1.81% | 1.32% | 10.5% |
| 10 | -0.70 | -0.14 | -1.62% | 1.04% | 8.3% |
| 20 | -0.69 | -0.22 | -1.56% | 0.82% | 6.5% |
| 40 | -0.66 | -0.26 | -1.48% | 0.66% | 5.2% |
| 60 | -0.64 | -0.27 | -1.43% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.08 | -0.09 | -0.08 | -0.09 | -0.06 | -0.05 | -0.02 | -0.01 | 0.00 | -0.02 | -0.05 | -0.06 | -0.04 | -0.04 | -0.02 | -0.02 | -0.02 | -0.03 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.38 | -0.67 | 0.34 | -2.98 | -1.36 | -1.93 |
| 2013 | -0.09 | -0.35 | -1.55 | -0.81 | -4.02 | -1.30 | -1.92 |
| 2014 | -0.05 | 0.30 | -0.49 | 0.10 | -2.06 | 0.17 | -0.30 |
| 2015 | -0.22 | -1.41 | -2.21 | -0.95 | -3.15 | -1.38 | -1.74 |
| 2016 | 0.10 | 2.55 | 1.94 | 2.47 | 0.73 | 2.84 | 2.56 |
| 2017 | -0.62 | -1.65 | -2.59 | -2.02 | -4.58 | -1.25 | -1.75 |
| 2018 | 0.08 | -0.53 | -1.42 | -0.21 | -2.57 | -1.79 | -2.31 |
| 2019 | -0.07 | -0.30 | -1.11 | -0.81 | -2.97 | -0.50 | -0.94 |
| 2020 | 0.18 | -0.00 | -0.42 | -0.15 | -1.18 | -0.84 | -1.10 |
| 2021 | 0.03 | -0.72 | -1.25 | -1.04 | -2.38 | 0.64 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.10

- Top 1% of name-days: 73% of the gross P&L (17% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.29% against -0.24%).
- Against the market: long side -0.37% a year (Sharpe -0.26), short side 0.10% (Sharpe 0.06; positive = its names lagged the market); long share 135%. Raw: long 7.50%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | -0.05% | -0.04 | 0.35 |
| mid | 75% | -0.18% | -0.15 | 0.33 |
| high | 5% | -0.01% | -0.01 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CPE@2004-01-02 | CPE | 0.066% | -27.6% | 1426 |
| GME@2004-01-02 | GME | 0.064% | -26.9% | 2285 |
| CCS@2014-06-18 | CCS | 0.053% | -22.4% | 796 |
| AMC@2013-12-18 | AMC | 0.053% | -22.2% | 1313 |
| STRP@2013-08-01 |  | -0.050% | 20.9% | 565 |
| KMRT@2004-01-02 | SHLD | -0.049% | 20.6% | 1490 |
| IPOA@2017-09-29 | SPCE | -0.047% | 19.7% | 545 |
| BLNK@2018-02-14 | BLNK | -0.044% | 18.4% | 336 |
| NVTA@2015-02-12 | NVTA | -0.041% | 17.2% | 819 |
| CLW@2008-12-17 | CLW | 0.039% | -16.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00225 | 172.2% | 0.3871% | -16.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00231 | 146.0% | -0.3367% | 14.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00325 | 101.1% | 0.3282% | -13.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00308 | -87.3% | 0.2691% | -11.3% | yes |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00176 | 151.2% | -0.2660% | 11.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00250 | 95.2% | 0.2383% | -10.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00175 | 121.7% | 0.2129% | -9.0% |  |
| 2020-03-24 | CVNA@2017-04-28 | CVNA | 0.00461 | 43.0% | 0.1984% | -8.4% |  |
| 2020-03-19 | RRR@2016-04-27 | RRR | -0.00368 | 53.7% | -0.1975% | 8.3% |  |
| 2016-11-30 | CRC@2014-12-01 | CRC | 0.00413 | 44.4% | 0.1832% | -7.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.24

- Top 1% of name-days: 12% of the gross P&L (17% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe -0.27 (return a year -0.61% against -0.57%).
- Against the market: long side -0.72% a year (Sharpe -0.51), short side 0.11% (Sharpe 0.07; positive = its names lagged the market); long share 117%. Raw: long 7.16%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | -0.53% | -0.42 | 0.35 |
| mid | -25% | 0.14% | 0.12 | 0.33 |
| high | 31% | -0.17% | -0.18 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | 0.058% | -10.3% | 1313 |
| CVNA@2017-04-28 | CVNA | -0.053% | 9.3% | 678 |
| IBTX@2013-04-03 | IBTX | -0.051% | 8.9% | 882 |
| GME@2004-01-02 | GME | 0.048% | -8.4% | 2285 |
| CADE@2017-04-13 | CADE | -0.044% | 7.8% | 581 |
| CCS@2014-06-18 | CCS | 0.044% | -7.8% | 796 |
| CPE@2004-01-02 | CPE | 0.044% | -7.7% | 1426 |
| STRP@2013-08-01 |  | -0.044% | 7.7% | 565 |
| TRUP@2014-07-18 | TRUP | -0.044% | 7.7% | 946 |
| MTDR@2012-02-02 | MTDR | 0.043% | -7.5% | 1932 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00238 | 146.0% | -0.3475% | 6.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00260 | 101.1% | 0.2628% | -4.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00170 | 151.2% | -0.2576% | 4.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00264 | 95.2% | 0.2513% | -4.4% |  |
| 2015-02-13 | MX@2011-03-11 | MX | 0.00431 | -49.9% | -0.2152% | 3.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00243 | -87.3% | 0.2119% | -3.7% | yes |
| 2020-03-09 | CADE@2017-04-13 | CADE | 0.00638 | -30.8% | -0.1968% | 3.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00154 | 121.7% | 0.1870% | -3.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00155 | 114.4% | -0.1772% | 3.1% |  |
| 2020-10-05 | EIDX@2018-06-20 | EIDX | 0.00419 | 41.6% | 0.1742% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.02 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **44,634**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
