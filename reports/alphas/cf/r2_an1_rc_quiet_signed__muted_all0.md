# r2_an1_rc_quiet_signed__muted_all0

As muted_all with sign(x) * z1530[k] < 0.

Family AN, catalogue idea AN1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.70 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.77 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 27% / -34% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -0.48 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0023 / -0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 1.18% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.37% / 0.48% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.22 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.25 | 0.22 |
| residual Sharpe after momentum and reversal | 0.70 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.16 |
| rank IC x 100 | -0.05 | -0.01 |
| IC t-stat | -0.48 | -0.07 |
| P&L t-stat, gross, unsmoothed | 0.44 | 0.32 |
| Sharpe, gross, best-net half-life | 0.73 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.73 | **0.70** | 0.03 | 0.13 | 0.04 |
| unsmoothed (h0) | 0.25 | 0.21 | 0.06 | 0.31 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.28 | 0.23 | 0.07 | 0.03 | 0.00 | 0.06 | -0.13 | 0.12 | -0.17 | -0.07 | -0.09 | -0.28 | -0.11 | 0.19 | 0.24 | 0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | 0.25 | -4.42% | 6.35% | 50.4% |
| 2 | -0.31 | 0.14 | -2.62% | 3.54% | 28.1% |
| 5 | -0.04 | 0.32 | -0.26% | 2.17% | 17.2% |
| 10 | 0.12 | 0.43 | 0.63% | 1.36% | 10.8% |
| 20 | 0.13 | 0.42 | 0.55% | 0.91% | 7.2% |
| 40 | 0.25 | 0.53 | 0.77% | 0.64% | 5.1% |
| 60 | 0.44 | 0.73 | 1.18% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | 0.04 | -0.04 | 0.03 | 0.02 | -0.05 | 0.11 | 0.11 | -0.01 | 0.20 | 0.21 | 0.32 | 0.13 | 0.32 | 0.20 | 0.12 | -0.02 | -0.11 | -0.10 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.11 | 0.57 | 0.28 | -0.52 | -1.27 | 0.57 | 0.28 |
| 2023 | 0.03 | 0.90 | 0.61 | 1.14 | 0.38 | 0.90 | 0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.73

- Top 1% of name-days: 12% of the gross P&L (27% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.99% against 1.97%).
- Against the market: long side 1.37% a year (Sharpe 0.65), short side 0.48% (Sharpe 0.23; positive = its names lagged the market); long share 74%. Raw: long 2.26%, short -0.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 1.38% | 1.19 | 0.11 |
| mid | 65% | 1.28% | 0.94 | 0.27 |
| high | -35% | -0.68% | -0.30 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DASH@2020-12-09 | DASH | -0.464% | -23.5% | 501 |
| CRTX@2019-05-09 | CRTX | 0.420% | 21.3% | 21 |
| FB@2012-05-18 | META | 0.398% | 20.2% | 501 |
| DDOG@2019-09-19 | DDOG | -0.379% | -19.2% | 479 |
| BTAI@2018-03-08 | BTAI | -0.366% | -18.5% | 34 |
| ARVN@2018-09-27 | ARVN | 0.360% | 18.3% | 47 |
| KOD@2018-10-04 | KOD | -0.340% | -17.3% | 40 |
| RUN@2015-08-05 | RUN | -0.300% | -15.2% | 501 |
| SMTC@2004-01-02 | SMTC | 0.284% | 14.4% | 501 |
| MQ@2021-06-09 | MQ | -0.279% | -14.1% | 315 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00600 | -80.4% | -0.4823% | -12.3% | yes |
| 2022-10-04 | TWTR@2013-11-07 | TWTR | -0.01997 | 22.2% | -0.4441% | -11.3% |  |
| 2022-06-09 | MQ@2021-06-09 | MQ | 0.03179 | -13.9% | -0.4432% | -11.3% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00427 | 97.0% | 0.4147% | 10.6% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00498 | 81.7% | 0.4067% | 10.4% |  |
| 2023-08-14 | BTAI@2018-03-08 | BTAI | 0.00803 | -41.5% | -0.3333% | -8.5% |  |
| 2023-01-20 | ALLY@2014-04-10 | ALLY | -0.01641 | 20.0% | -0.3283% | -8.4% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | 0.00509 | -50.6% | -0.2578% | -6.6% |  |
| 2023-11-07 | DDOG@2019-09-19 | DDOG | -0.00905 | 28.5% | -0.2577% | -6.6% |  |
| 2022-05-12 | RBLX@2021-03-10 | RBLX | -0.01278 | 19.2% | -0.2457% | -6.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: 112% of the gross P&L (13% of the absolute contributions); top 10 names: -142%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 1.70% against 2.14%).
- Against the market: long side 1.42% a year (Sharpe 0.23), short side 0.71% (Sharpe 0.10; positive = its names lagged the market); long share 67%. Raw: long 1.52%, short 0.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -21% | -0.46% | -0.11 | 0.07 |
| mid | 203% | 4.34% | 0.82 | 0.20 |
| high | -81% | -1.74% | -0.27 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ECL@2004-01-02 | ECL | -1.558% | -72.9% | 29 |
| U@2020-09-18 | U | -1.169% | -54.7% | 29 |
| ABNB@2020-12-10 | ABNB | -1.072% | -50.2% | 49 |
| SPWRA@2008-09-30 | SPWR | 0.979% | 45.8% | 30 |
| NVAX@2004-01-02 | NVAX | -0.974% | -45.6% | 10 |
| MRVL@2004-01-02 | MRVL | 0.973% | 45.5% | 13 |
| SNOW@2020-09-16 | SNOW | -0.963% | -45.1% | 40 |
| CRSP@2016-10-19 | CRSP | -0.952% | -44.6% | 10 |
| TMDX@2019-05-02 | TMDX | 0.858% | 40.1% | 10 |
| ENPH@2012-03-30 | ENPH | 0.851% | 39.8% | 28 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-14 | FCBP@2004-01-02 | PACW | 0.06431 | 33.8% | 2.1765% | 51.2% |  |
| 2022-03-29 | RETA@2016-05-26 | RETA | 0.14904 | 14.5% | 2.1588% | 50.8% |  |
| 2022-03-28 | RETA@2016-05-26 | RETA | 0.12093 | -17.0% | -2.0504% | -48.3% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | -0.02740 | -61.5% | 1.6836% | 39.6% |  |
| 2022-03-08 | TPIC@2016-07-22 | TPIC | -0.09917 | 16.9% | -1.6750% | -39.4% |  |
| 2022-05-11 | RNG@2013-09-27 | RNG | 0.14923 | -10.0% | -1.4903% | -35.1% |  |
| 2022-05-13 | RNG@2013-09-27 | RNG | 0.12172 | 11.8% | 1.4397% | 33.9% |  |
| 2022-03-02 | TPIC@2016-07-22 | TPIC | -0.10270 | -14.0% | 1.4347% | 33.8% |  |
| 2022-07-05 | CRSP@2016-10-19 | CRSP | -0.13290 | 10.7% | -1.4188% | -33.4% |  |
| 2023-08-22 | NVAX@2004-01-02 | NVAX | -0.10270 | 13.5% | -1.3871% | -32.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.08 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **6,784**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
