# r2_pr2_lowrisk_short_leg_kink__to

Only the turnover hinge (kink at 0.8).

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.13** |
| Sharpe, gross, unsmoothed | -0.23 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.04 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.14 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 643% / 15% / 221% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.09 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.92% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / -0.51% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.13 | -0.14 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.23 | -0.19 |
| residual Sharpe after momentum and reversal | -0.04 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | -0.14 | -0.07 |
| rank IC x 100 | -0.01 | 0.29 |
| IC t-stat | -0.09 | 2.55 |
| P&L t-stat, gross, unsmoothed | -0.73 | -0.57 |
| Sharpe, gross, best-net half-life | -0.13 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.67 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.13 | **-0.04** | -0.09 | -0.03 | 0.03 |
| unsmoothed (h0) | -0.23 | -0.18 | -0.07 | 0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.03 | -0.31 | -0.10 | 0.18 | -0.77 | -0.15 | 0.02 | 0.00 | 0.07 | 0.09 | 0.10 | 0.14 | 0.02 | -0.17 | 0.67 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | -0.23 | -1.53% | 0.73% | 5.8% |
| 2 | -0.53 | -0.22 | -1.30% | 0.51% | 4.0% |
| 5 | -0.50 | -0.22 | -1.23% | 0.44% | 3.5% |
| 10 | -0.48 | -0.22 | -1.18% | 0.40% | 3.2% |
| 20 | -0.46 | -0.21 | -1.13% | 0.37% | 2.9% |
| 40 | -0.41 | -0.17 | -1.03% | 0.34% | 2.7% |
| 60 | -0.37 | -0.13 | -0.92% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.01 | -0.02 | -0.01 | -0.01 | -0.01 | -0.00 | -0.00 | -0.01 | -0.00 | -0.01 | -0.01 | -0.02 | -0.02 | -0.01 | -0.01 | -0.04 | -0.04 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.33 | 0.09 | 0.28 | -0.18 | 0.33 | 0.09 |
| 2013 | 0.06 | -0.42 | -0.71 | -0.52 | -1.04 | -0.42 | -0.71 |
| 2014 | -0.36 | 0.78 | 0.52 | 1.11 | 0.61 | 0.78 | 0.52 |
| 2015 | -0.49 | 0.52 | 0.25 | 0.43 | -0.07 | 0.52 | 0.25 |
| 2016 | 0.20 | 0.00 | -0.28 | -0.02 | -0.51 | 0.00 | -0.28 |
| 2017 | -0.00 | 0.50 | 0.22 | 0.07 | -0.40 | 0.50 | 0.22 |
| 2018 | -0.38 | -0.10 | -0.39 | -0.96 | -1.45 | -0.10 | -0.39 |
| 2019 | 0.38 | 0.71 | 0.41 | 0.75 | 0.22 | 0.71 | 0.41 |
| 2020 | -0.20 | -2.34 | -2.52 | -2.04 | -2.31 | -2.34 | -2.52 |
| 2021 | 0.58 | 0.46 | 0.28 | 0.21 | -0.09 | 0.46 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.13

- Top 1% of name-days: 643% of the gross P&L (15% of the absolute contributions); top 10 names: 221%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.35% against -0.33%).
- Against the market: long side 0.13% a year (Sharpe 0.08), short side -0.51% (Sharpe -0.19; positive = its names lagged the market); long share -34%. Raw: long 7.98%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -866% | 2.87% | 0.74 | 0.30 |
| mid | 340% | -1.13% | -0.61 | 0.34 |
| high | 626% | -2.07% | -0.78 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.087% | 26.1% | 2517 |
| AVII@2004-01-02 | SRPT | -0.085% | 25.5% | 2328 |
| NFLX@2004-01-02 | NFLX | -0.077% | 23.1% | 2517 |
| AMD@2004-01-02 | AMD | -0.076% | 23.0% | 1532 |
| MU@2004-01-02 | MU | -0.072% | 21.8% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.071% | 21.5% | 2517 |
| TTD@2016-09-21 | TTD | -0.070% | 21.0% | 1024 |
| CD@2004-01-02 | CAR | -0.067% | 20.2% | 1059 |
| TTWO@2004-01-02 | TTWO | -0.065% | 19.7% | 2517 |
| TWLO@2016-06-23 | TWLO | -0.062% | 18.6% | 1087 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00232 | 295.4% | 0.6858% | -20.7% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00185 | 229.0% | 0.4245% | -12.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00194 | 171.6% | -0.3332% | 10.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00161 | 170.8% | 0.2751% | -8.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00177 | 114.4% | 0.2023% | -6.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00146 | 124.5% | -0.1815% | 5.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00161 | 112.4% | -0.1807% | 5.5% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00193 | 92.4% | 0.1781% | -5.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00077 | 230.9% | 0.1767% | -5.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00145 | 112.2% | 0.1624% | -4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.23

- Top 1% of name-days: 391% of the gross P&L (14% of the absolute contributions); top 10 names: 115%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -0.49% against -0.55%).
- Against the market: long side -0.13% a year (Sharpe -0.07), short side -0.50% (Sharpe -0.18; positive = its names lagged the market); long share 21%. Raw: long 7.72%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -467% | 2.57% | 0.68 | 0.29 |
| mid | 176% | -0.97% | -0.63 | 0.35 |
| high | 391% | -2.15% | -0.81 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.094% | 17.1% | 2517 |
| AMD@2004-01-02 | AMD | -0.068% | 12.3% | 1532 |
| NFLX@2004-01-02 | NFLX | -0.068% | 12.3% | 2517 |
| AVII@2004-01-02 | SRPT | -0.067% | 12.2% | 2328 |
| MU@2004-01-02 | MU | -0.061% | 11.1% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.057% | 10.4% | 2517 |
| ETSY@2015-04-16 | ETSY | -0.057% | 10.3% | 1403 |
| TTWO@2004-01-02 | TTWO | -0.056% | 10.2% | 2517 |
| TTD@2016-09-21 | TTD | -0.053% | 9.6% | 1024 |
| TWLO@2016-06-23 | TWLO | -0.051% | 9.2% | 1087 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00186 | 295.4% | 0.5501% | -10.0% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00143 | 229.0% | 0.3275% | -5.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00168 | 171.6% | -0.2883% | 5.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00143 | 193.5% | -0.2760% | 5.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00160 | 170.8% | 0.2724% | -4.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00177 | 114.4% | 0.2024% | -3.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00151 | 124.5% | -0.1879% | 3.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00141 | 130.0% | -0.1827% | 3.3% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00097 | 188.8% | 0.1825% | -3.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00069 | 230.9% | 0.1590% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | 0.29 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **1,920**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
