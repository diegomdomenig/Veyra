# r2_pa3_voltime_resid_s__sflip

PA3 (trading time, cap 3) in the less liquid half, its mirror (heavy days count more) in the more liquid half.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.13** |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.82 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.15 / 1.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.22 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 6.3% |
| cost-model cost a year | 2.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 0.66% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 1.01 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 1.08 | 1.01 |
| residual Sharpe after momentum and reversal | 0.82 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 1.03 |
| rank IC x 100 | 0.02 | 0.01 |
| IC t-stat | 0.22 | 0.15 |
| P&L t-stat, gross, unsmoothed | 2.59 | 2.45 |
| Sharpe, gross, best-net half-life | 0.82 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.13 | **0.82** | 0.01 | 0.21 | 0.29 |
| unsmoothed (h0) | 1.08 | 0.74 | 0.02 | 0.25 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.27 | 0.04 | -0.09 | 0.06 | 0.22 | -0.21 | -0.28 | -0.05 | -0.24 | 0.14 | 0.17 | 0.14 | 0.10 | -0.07 | 0.23 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.69 | 1.08 | -2.61% | 4.04% | 32.0% |
| 2 | -0.36 | 1.13 | -0.52% | 1.89% | 15.0% |
| 5 | -0.10 | 1.06 | -0.14% | 1.37% | 10.9% |
| 10 | 0.00 | 0.98 | 0.00% | 1.13% | 9.0% |
| 20 | 0.11 | 0.95 | 0.16% | 0.97% | 7.7% |
| 40 | 0.16 | 0.87 | 0.26% | 0.85% | 6.8% |
| 60 | 0.20 | 0.82 | 0.33% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.05 | 0.06 | 0.07 | 0.07 | 0.06 | 0.04 | 0.02 | 0.00 | 0.02 | 0.03 | -0.01 | 0.02 | -0.04 | -0.03 | -0.03 | -0.03 | -0.04 | -0.05 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 2.31 | 0.12 | 2.38 | -1.96 | 2.46 | 1.66 |
| 2013 | -0.00 | 0.02 | -2.39 | 0.51 | -4.29 | -0.23 | -1.13 |
| 2014 | 0.13 | 0.82 | -1.05 | 0.88 | -2.66 | -0.52 | -1.11 |
| 2015 | 0.02 | 0.57 | -1.47 | 0.88 | -3.08 | -0.78 | -1.48 |
| 2016 | -0.04 | 0.63 | -1.19 | 0.47 | -3.13 | 2.53 | 1.73 |
| 2017 | 0.22 | 1.08 | -1.01 | 1.02 | -3.38 | 2.06 | 1.16 |
| 2018 | 0.20 | 1.94 | 0.01 | 2.61 | -1.23 | -0.59 | -1.30 |
| 2019 | -0.46 | -0.40 | -2.39 | -1.23 | -5.26 | 1.12 | 0.33 |
| 2020 | -0.07 | 1.60 | 0.86 | 1.65 | 0.38 | 1.31 | 0.95 |
| 2021 | 0.01 | 2.42 | 1.14 | 1.76 | -0.69 | 1.44 | 0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.13

- Top 1% of name-days: 66% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 1.58% against 1.62%).
- Against the market: long side 0.89% a year (Sharpe 1.13), short side 0.75% (Sharpe 0.96; positive = its names lagged the market); long share 54%. Raw: long 8.76%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.59% | 0.57 | 0.33 |
| mid | 37% | 0.60% | 0.79 | 0.33 |
| high | 27% | 0.43% | 0.53 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.039% | -2.4% | 2008 |
| OSTK@2004-01-02 | OSTK | -0.034% | -2.1% | 2180 |
| SPWRA@2008-09-30 | SPWR | 0.030% | 1.8% | 2317 |
| NVAX@2004-01-02 | NVAX | 0.029% | 1.8% | 980 |
| WRLD@2004-01-02 | WRLD | 0.028% | 1.7% | 2517 |
| WATT@2014-03-28 | WATT | 0.028% | 1.7% | 669 |
| TGI@2004-01-02 | TGI | 0.027% | 1.7% | 2514 |
| INSM@2004-01-02 | INSM | 0.026% | 1.6% | 2054 |
| ASF@2004-01-02 | NSP | -0.026% | -1.6% | 2517 |
| VRX@2004-01-02 | BHC | -0.025% | -1.6% | 2487 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00097 | 281.1% | -0.2739% | -1.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00101 | 168.1% | 0.1703% | 1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00096 | 151.2% | -0.1451% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00075 | 171.6% | 0.1286% | 0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00107 | 119.6% | 0.1279% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 130.4% | 0.1223% | 0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00093 | 112.2% | -0.1042% | -0.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00111 | 92.6% | -0.1023% | -0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00107 | 95.1% | -0.1016% | -0.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00097 | 95.9% | 0.0935% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.08

- Top 1% of name-days: 73% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 1.64% against 1.68%).
- Against the market: long side 0.94% a year (Sharpe 1.12), short side 0.74% (Sharpe 0.89; positive = its names lagged the market); long share 56%. Raw: long 8.82%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.59% | 0.56 | 0.33 |
| mid | 33% | 0.55% | 0.71 | 0.33 |
| high | 32% | 0.54% | 0.64 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.035% | -2.1% | 1983 |
| NVAX@2004-01-02 | NVAX | 0.031% | 1.9% | 959 |
| OSTK@2004-01-02 | OSTK | -0.031% | -1.8% | 2157 |
| ASF@2004-01-02 | NSP | -0.030% | -1.8% | 2493 |
| SNCR@2006-06-15 | SNCR | -0.029% | -1.7% | 1599 |
| SPWRA@2008-09-30 | SPWR | 0.029% | 1.7% | 2292 |
| CODX@2017-07-12 | CODX | 0.027% | 1.6% | 442 |
| SNTA@2007-02-06 | MDGL | 0.027% | 1.6% | 1310 |
| WATT@2014-03-28 | WATT | 0.027% | 1.6% | 666 |
| TEX@2004-01-02 | TEX | 0.025% | 1.5% | 2512 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00095 | 281.1% | -0.2664% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00112 | 168.1% | 0.1875% | 1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00085 | 151.2% | -0.1284% | -0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00099 | 119.6% | 0.1186% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00089 | 130.4% | 0.1157% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00078 | 145.0% | 0.1133% | 0.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00109 | 96.0% | -0.1049% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00058 | 171.6% | 0.1000% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00101 | 95.1% | -0.0962% | -0.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00099 | 95.9% | 0.0947% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.00 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **10,670**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
