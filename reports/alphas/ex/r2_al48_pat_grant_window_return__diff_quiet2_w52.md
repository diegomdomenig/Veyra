# r2_al48_pat_grant_window_return__diff_quiet2_w52

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; quiet grant weeks against quiet non-grant Tuesdays over 52 weeks.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.17** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.13 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.12 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -35% / 12% / 136% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.02 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 15% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.75% / -1.46% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.24 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.10 | 0.19 |
| residual Sharpe after momentum and reversal | 0.13 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.22 |
| rank IC x 100 | -0.00 | 0.04 |
| IC t-stat | -0.02 | 0.48 |
| P&L t-stat, gross, unsmoothed | 0.30 | 0.59 |
| Sharpe, gross, best-net half-life | 0.17 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.17 | **0.13** | 0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.10 | 0.08 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.01 | 0.01 | -0.03 | -0.01 | 0.07 | 0.02 | -0.01 | -0.04 | 0.06 | 0.02 | 0.02 | 0.01 | 0.02 | 0.01 | 0.02 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | 0.10 | -0.70% | 0.61% | 4.8% |
| 2 | -0.36 | 0.08 | -0.57% | 0.45% | 3.6% |
| 5 | -0.31 | 0.09 | -0.49% | 0.38% | 3.0% |
| 10 | -0.26 | 0.11 | -0.42% | 0.34% | 2.7% |
| 20 | -0.22 | 0.12 | -0.36% | 0.31% | 2.5% |
| 40 | -0.16 | 0.16 | -0.27% | 0.29% | 2.3% |
| 60 | -0.15 | 0.17 | -0.25% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.01 | -0.01 | -0.02 | -0.02 | -0.02 | -0.01 | -0.02 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.02 | -0.02 | -0.02 | -0.01 | -0.00 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.40 | -1.11 | -1.46 | -0.85 | -1.41 | -1.11 | -1.46 |
| 2013 | 0.62 | 0.35 | -0.00 | 1.47 | 0.79 | 0.35 | -0.00 |
| 2014 | -0.20 | 0.11 | -0.17 | 0.12 | -0.41 | 0.11 | -0.17 |
| 2015 | 0.21 | -0.30 | -0.64 | 1.19 | 0.60 | -0.30 | -0.64 |
| 2016 | -0.14 | -0.01 | -0.34 | 0.39 | -0.16 | -0.01 | -0.34 |
| 2017 | -0.15 | -0.89 | -1.20 | -1.58 | -2.16 | -0.89 | -1.20 |
| 2018 | 0.21 | 1.38 | 1.09 | 0.76 | 0.27 | 1.38 | 1.09 |
| 2019 | 0.29 | 1.70 | 1.38 | 1.01 | 0.42 | 1.70 | 1.38 |
| 2020 | -0.19 | 0.41 | 0.12 | -0.12 | -0.60 | 0.41 | 0.12 |
| 2021 | -0.25 | -0.35 | -0.66 | -1.05 | -1.56 | -0.35 | -0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.17

- Top 1% of name-days: -35% of the gross P&L (12% of the absolute contributions); top 10 names: 136%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.19% against 0.28%).
- Against the market: long side 1.75% a year (Sharpe 0.72), short side -1.46% (Sharpe -0.58; positive = its names lagged the market); long share 611%. Raw: long 9.61%, short -9.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.14% | 0.13 | 0.26 |
| mid | 4% | 0.01% | 0.01 | 0.31 |
| high | 48% | 0.14% | 0.13 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SEDG@2015-03-26 | SEDG | 0.108% | 37.9% | 1449 |
| ENPH@2012-03-30 | ENPH | 0.105% | 36.9% | 989 |
| MRNA@2018-12-07 | MRNA | 0.094% | 33.1% | 525 |
| TDSC@2004-01-02 | DDD | 0.093% | 32.6% | 2434 |
| PCYC@2004-01-02 |  | -0.093% | -32.5% | 857 |
| PBYI@2012-10-19 | PBYI | 0.078% | 27.3% | 1924 |
| ICPT@2012-10-11 | ICPT | 0.076% | 26.8% | 2014 |
| HUN@2005-02-11 | HUN | -0.076% | -26.6% | 2517 |
| ABMD@2004-01-02 | ABMD | 0.073% | 25.5% | 2132 |
| TNDM@2013-11-14 | TNDM | -0.070% | -24.7% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00333 | 295.4% | 0.9837% | 34.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00335 | 199.7% | -0.6691% | -23.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00176 | 281.1% | 0.4959% | 17.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00218 | 193.5% | -0.4213% | -14.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00317 | 120.1% | 0.3812% | 13.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00186 | 170.8% | 0.3171% | 11.1% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00360 | -82.8% | -0.2983% | -10.5% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00170 | 171.6% | -0.2913% | -10.2% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00387 | 71.9% | 0.2781% | 9.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00294 | 92.4% | 0.2715% | 9.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: 89% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.09% against 0.15%).
- Against the market: long side 1.69% a year (Sharpe 0.71), short side -1.55% (Sharpe -0.63; positive = its names lagged the market); long share 1170%. Raw: long 9.56%, short -9.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 121% | 0.19% | 0.19 | 0.26 |
| mid | -39% | -0.06% | -0.06 | 0.31 |
| high | 18% | 0.03% | 0.03 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.087% | -56.5% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.086% | 55.8% | 989 |
| SEDG@2015-03-26 | SEDG | 0.077% | 50.2% | 1449 |
| PCYC@2004-01-02 |  | -0.076% | -49.4% | 857 |
| ABMD@2004-01-02 | ABMD | 0.075% | 48.7% | 2132 |
| TEX@2004-01-02 | TEX | -0.071% | -46.3% | 2517 |
| SGEN@2004-01-02 | SGEN | -0.071% | -46.1% | 2517 |
| ENDP@2004-01-02 | ENDP | 0.071% | 46.1% | 1948 |
| MTSC@2004-01-02 |  | -0.066% | -42.7% | 2348 |
| TDSC@2004-01-02 | DDD | 0.064% | 41.8% | 2434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00265 | 295.4% | 0.7827% | 51.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00277 | 199.7% | -0.5538% | -36.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00215 | 193.5% | -0.4163% | -27.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00129 | 281.1% | 0.3628% | 23.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00182 | 168.1% | -0.3062% | -20.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00247 | 120.1% | 0.2966% | 19.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00124 | 230.9% | -0.2855% | -18.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00227 | 119.6% | 0.2716% | 17.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00300 | 87.7% | -0.2627% | -17.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00230 | 112.2% | -0.2574% | -16.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.02 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **45,754**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
