# r2_pr58_liq_shock__illiq_ctrl

Control: ln mean Amihud ratio over 252 sessions (illiquidity level).

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.14** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.01 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.09 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -241% / 14% / 64% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.20 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.11% / 0.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.28.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.02 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | -0.20 | 0.02 |
| residual Sharpe after momentum and reversal | -0.01 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | -0.08 |
| rank IC x 100 | 0.03 | -0.79 |
| IC t-stat | 0.20 | -3.23 |
| P&L t-stat, gross, unsmoothed | -0.64 | 0.05 |
| Sharpe, gross, best-net half-life | 0.14 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.09 |
| best-net half-life | 60 | 20 |
| style R² | 0.83 | 0.95 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.14 | **-0.01** | 0.35 | -0.08 | 0.40 |
| unsmoothed (h0) | -0.20 | -0.21 | 0.36 | -0.25 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.15 | 0.19 | -0.27 | 0.30 | -0.54 | 0.61 | 0.07 | 0.23 | 0.12 | -0.19 | -0.24 | -0.23 | -0.30 | 0.10 | 0.83 | 0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | -0.20 | -1.31% | 0.48% | 3.8% |
| 2 | -0.32 | -0.11 | -0.90% | 0.33% | 2.6% |
| 5 | -0.23 | -0.04 | -0.66% | 0.29% | 2.3% |
| 10 | -0.17 | 0.02 | -0.47% | 0.28% | 2.2% |
| 20 | -0.12 | 0.08 | -0.31% | 0.27% | 2.1% |
| 40 | -0.08 | 0.11 | -0.22% | 0.26% | 2.1% |
| 60 | -0.06 | 0.14 | -0.16% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.03 | 0.04 | 0.06 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.08 | 0.08 | 0.09 | 0.08 | 0.09 | 0.09 | 0.10 | 0.11 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | -0.46 | -0.66 | -0.64 | -0.89 | -0.46 | -0.66 |
| 2013 | -0.10 | 0.20 | -0.07 | 0.12 | -0.25 | 0.20 | -0.07 |
| 2014 | -0.49 | 0.27 | 0.03 | -0.11 | -0.42 | 0.27 | 0.03 |
| 2015 | 0.67 | 1.08 | 0.90 | 0.92 | 0.67 | 1.08 | 0.90 |
| 2016 | 0.14 | -0.17 | -0.37 | -0.11 | -0.40 | -0.17 | -0.37 |
| 2017 | -0.37 | 0.23 | 0.01 | 0.10 | -0.21 | 0.23 | 0.01 |
| 2018 | 0.48 | 0.59 | 0.35 | 0.59 | 0.28 | 0.59 | 0.35 |
| 2019 | 0.08 | 0.20 | -0.00 | -0.21 | -0.50 | 0.20 | -0.00 |
| 2020 | -0.35 | -0.59 | -0.76 | -1.52 | -1.69 | -0.59 | -0.76 |
| 2021 | 0.31 | 0.49 | 0.30 | 0.25 | 0.00 | 0.49 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.14

- Top 1% of name-days: -241% of the gross P&L (14% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.22% against 0.35%).
- Against the market: long side -0.11% a year (Sharpe -0.08), short side 0.46% (Sharpe 0.33; positive = its names lagged the market); long share -31%. Raw: long 7.76%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1055% | 3.71% | 0.72 | 0.33 |
| mid | -454% | -1.60% | -0.58 | 0.32 |
| high | -501% | -1.76% | -0.59 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMZN@2004-01-02 | AMZN | 0.060% | 17.0% | 2517 |
| AAPL@2004-01-02 | AAPL | 0.054% | 15.3% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.054% | 15.3% | 2014 |
| MSFT@2004-01-02 | MSFT | 0.052% | 14.8% | 2517 |
| LOGI@2004-01-02 | LOGI | 0.046% | 13.1% | 2517 |
| CD@2004-01-02 | CAR | -0.042% | -11.9% | 2517 |
| FB@2012-05-18 | FB | 0.041% | 11.8% | 2162 |
| UHALQ@2004-01-02 | UHAL | 0.041% | 11.7% | 2517 |
| EDMC@2009-10-02 | EDMC | -0.041% | -11.6% | 147 |
| X@2004-01-02 | X | -0.041% | -11.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00153 | 281.1% | 0.4294% | 12.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00108 | 295.4% | 0.3182% | 9.1% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00452 | 61.9% | 0.2794% | 8.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00254 | 109.7% | 0.2787% | 7.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00375 | 68.6% | 0.2573% | 7.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00162 | 140.1% | 0.2272% | 6.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00156 | 145.0% | 0.2265% | 6.4% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00228 | -91.8% | -0.2094% | -6.0% | yes |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00358 | 47.2% | 0.1690% | 4.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00128 | 130.0% | -0.1665% | -4.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.20

- Top 1% of name-days: 247% of the gross P&L (14% of the absolute contributions); top 10 names: -41%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.70% against -0.58%).
- Against the market: long side -0.46% a year (Sharpe -0.30), short side -0.10% (Sharpe -0.06; positive = its names lagged the market); long share 82%. Raw: long 7.38%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -621% | 3.63% | 0.68 | 0.34 |
| mid | 364% | -2.13% | -0.75 | 0.31 |
| high | 357% | -2.09% | -0.62 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.087% | -14.9% | 2285 |
| AMZN@2004-01-02 | AMZN | 0.058% | -9.9% | 2517 |
| AAPL@2004-01-02 | AAPL | 0.050% | -8.6% | 2517 |
| MSFT@2004-01-02 | MSFT | 0.050% | -8.6% | 2517 |
| MWK@2019-06-12 | ATER | -0.049% | 8.4% | 169 |
| AVII@2004-01-02 | SRPT | -0.048% | 8.2% | 2328 |
| CSIQ@2006-11-09 | CSIQ | 0.046% | -7.9% | 2142 |
| LOGI@2004-01-02 | LOGI | 0.046% | -7.8% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.045% | -7.7% | 2014 |
| CD@2004-01-02 | CAR | -0.045% | 7.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00155 | 281.1% | 0.4362% | -7.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00419 | 103.9% | 0.4355% | -7.5% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00439 | 61.9% | 0.2716% | -4.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00077 | 295.4% | 0.2262% | -3.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00159 | 140.1% | 0.2227% | -3.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00126 | 171.6% | -0.2168% | 3.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00190 | 109.7% | 0.2082% | -3.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00142 | 145.0% | 0.2058% | -3.5% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.00415 | 46.8% | 0.1941% | -3.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00139 | 130.0% | -0.1807% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.28 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **36,276**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
