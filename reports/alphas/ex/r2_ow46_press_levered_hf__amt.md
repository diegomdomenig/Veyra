# r2_ow46_press_levered_hf__amt

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; numerator only: pressure scaled by the HF stake.

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.13** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.21 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.17 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 19% / 13% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.27 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.51 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.57 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 1.48% |
| daily turnover | 6.8% |
| cost-model cost a year | 2.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.70% / 0.89% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.93 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.93 |
| residual Sharpe after momentum and reversal | 1.21 | 1.25 |
| Sharpe, gross, returns clipped at ±30% | 1.17 | 0.95 |
| rank IC x 100 | 0.14 | 0.20 |
| IC t-stat | 1.27 | 1.81 |
| P&L t-stat, gross, unsmoothed | 2.51 | 2.63 |
| Sharpe, gross, best-net half-life | 1.05 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 | 0.47 |
| best-net half-life | 40 | 40 |
| style R² | 0.17 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.13 | **1.21** | 0.14 | -0.10 | 0.09 |
| unsmoothed (h0) | 0.88 | 0.98 | 0.06 | -0.11 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.11 | 0.08 | 0.13 | -0.11 | 0.15 | 0.29 | 0.03 | 0.16 | 0.08 | -0.22 | -0.17 | -0.22 | -0.09 | 0.20 | 0.17 | 0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.39 | 0.88 | -3.56% | 5.53% | 43.9% |
| 2 | -0.27 | 0.97 | -0.69% | 2.87% | 22.8% |
| 5 | 0.09 | 1.02 | 0.24% | 2.10% | 16.6% |
| 10 | 0.39 | 1.11 | 1.01% | 1.60% | 12.7% |
| 20 | 0.57 | 1.13 | 1.45% | 1.17% | 9.3% |
| 40 | 0.60 | 1.05 | 1.48% | 0.86% | 6.8% |
| 60 | 0.57 | 0.98 | 1.40% | 0.74% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.19 | 0.21 | 0.20 | 0.32 | 0.25 | 0.15 | 0.17 | 0.16 | 0.25 | 0.27 | 0.21 | 0.28 | 0.36 | 0.24 | 0.16 | 0.18 | 0.23 | 0.28 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 2.51 | 1.68 | 1.33 | -1.61 | 2.38 | 1.66 |
| 2013 | -0.35 | -0.26 | -1.07 | -2.48 | -5.81 | 0.20 | -0.35 |
| 2014 | 0.36 | 2.38 | 1.69 | 2.97 | 0.34 | 2.53 | 1.98 |
| 2015 | 0.75 | 2.28 | 1.69 | 2.26 | -0.47 | 2.50 | 2.04 |
| 2016 | -0.03 | 2.29 | 1.68 | 0.84 | -1.33 | 1.71 | 1.19 |
| 2017 | -0.05 | 0.46 | -0.28 | 0.08 | -2.97 | 0.37 | -0.22 |
| 2018 | 0.23 | 0.37 | -0.32 | 0.85 | -1.80 | 0.28 | -0.26 |
| 2019 | 0.51 | 0.08 | -0.61 | 2.61 | -0.07 | -0.09 | -0.68 |
| 2020 | 0.13 | 0.79 | 0.51 | 0.21 | -1.00 | 0.59 | 0.36 |
| 2021 | -0.14 | 0.89 | 0.34 | 0.81 | -1.45 | 0.73 | 0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.13

- Top 1% of name-days: 50% of the gross P&L (19% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 2.89% against 2.87%).
- Against the market: long side 1.81% a year (Sharpe 0.83), short side 1.06% (Sharpe 0.49; positive = its names lagged the market); long share 63%. Raw: long 9.66%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.17% | 0.08 | 0.37 |
| mid | 50% | 1.42% | 0.98 | 0.35 |
| high | 44% | 1.27% | 1.16 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | 0.111% | 3.9% | 1295 |
| GPAC@2015-10-29 | PRPL | 0.086% | 3.0% | 437 |
| GME@2004-01-02 | GME | 0.084% | 2.9% | 2285 |
| TRGP@2010-12-07 | TRGP | 0.081% | 2.8% | 2517 |
| BRY@2018-07-26 | BRY | 0.069% | 2.4% | 36 |
| ARRY@2004-01-02 |  | -0.069% | -2.4% | 1018 |
| LXU@2004-01-02 | LXU | 0.067% | 2.3% | 1592 |
| ARWR@2004-09-03 | ARWR | 0.064% | 2.2% | 1424 |
| DPII@2004-01-02 | INFI | -0.062% | -2.2% | 957 |
| NSM@2012-03-08 |  | -0.060% | -2.1% | 1360 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.01055 | 61.9% | -0.6529% | -2.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00254 | 172.2% | 0.4371% | 1.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00307 | 121.7% | -0.3738% | -1.3% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00635 | -54.7% | -0.3474% | -1.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00340 | 101.1% | -0.3438% | -1.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00403 | 84.2% | 0.3391% | 1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00214 | 146.0% | -0.3119% | -1.1% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00386 | 70.5% | -0.2721% | -1.0% |  |
| 2020-04-15 | FIXX@2018-03-28 | FIXX | 0.00965 | -27.8% | -0.2678% | -0.9% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00311 | 83.9% | -0.2613% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.88

- Top 1% of name-days: 122% of the gross P&L (17% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 2.26% against 2.23%).
- Against the market: long side 1.27% a year (Sharpe 0.63), short side 0.95% (Sharpe 0.44; positive = its names lagged the market); long share 57%. Raw: long 9.16%, short -6.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.08% | 0.04 | 0.37 |
| mid | 65% | 1.44% | 0.97 | 0.35 |
| high | 32% | 0.70% | 0.64 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.075% | 3.4% | 1569 |
| NVRO@2014-11-06 | NVRO | 0.069% | 3.1% | 1547 |
| RUN@2015-08-05 | RUN | 0.068% | 3.1% | 1295 |
| PBYI@2012-10-19 | PBYI | 0.064% | 2.9% | 1946 |
| AVII@2004-01-02 | SRPT | 0.063% | 2.8% | 2320 |
| AXSM@2015-11-19 | AXSM | 0.061% | 2.7% | 690 |
| LEAF@2013-10-16 | OMF | 0.058% | 2.6% | 1779 |
| ZONA@2004-01-02 | RPRX | -0.058% | -2.6% | 674 |
| AMHC@2004-01-02 | TVTY | 0.057% | 2.6% | 2517 |
| ATRA@2014-10-16 | ATRA | -0.050% | -2.2% | 1569 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00239 | 172.2% | 0.4109% | 1.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00123 | 295.4% | 0.3625% | 1.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00299 | 114.4% | -0.3424% | -1.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00276 | 112.2% | -0.3090% | -1.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00285 | 103.9% | 0.2956% | 1.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00233 | 121.7% | -0.2834% | -1.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00259 | 106.0% | 0.2743% | 1.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00315 | 85.3% | -0.2690% | -1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00175 | 151.2% | 0.2643% | 1.2% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00285 | 92.8% | -0.2640% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.29 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **41,680**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
