# r2_an32_pt_rev_own_prev__cons

Consensus version: ln(TPmean[t] / TPmean[t-63]) over the brokers live in the target book (age <= 126 sessions) at both dates.

Family AN, catalogue idea AN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.44 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 23% / 33% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 61% |
| event IC (scored names only), mean / t-stat | 0.0093 / 3.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 1.60% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.91% / 0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.39 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.40 | 0.18 |
| residual Sharpe after momentum and reversal | 0.44 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.38 |
| rank IC x 100 | 0.10 | 0.21 |
| IC t-stat | 1.10 | 2.00 |
| P&L t-stat, gross, unsmoothed | 1.32 | 0.59 |
| Sharpe, gross, best-net half-life | 0.54 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.71 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.54 | **0.44** | 0.78 | -0.02 | 0.72 |
| unsmoothed (h0) | 0.40 | 0.30 | 0.61 | -0.10 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.15 | 0.02 | -0.05 | -0.03 | 0.81 | -0.00 | 0.35 | 0.17 | -0.34 | -0.34 | -0.25 | -0.24 | 0.26 | 0.71 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.40 | 0.03% | 1.29% | 10.3% |
| 2 | 0.09 | 0.38 | 0.36% | 0.90% | 7.2% |
| 5 | 0.13 | 0.38 | 0.53% | 0.75% | 5.9% |
| 10 | 0.15 | 0.37 | 0.62% | 0.63% | 5.0% |
| 20 | 0.23 | 0.42 | 0.92% | 0.53% | 4.2% |
| 40 | 0.32 | 0.49 | 1.32% | 0.44% | 3.5% |
| 60 | 0.39 | 0.54 | 1.60% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.12 | 0.10 | 0.10 | 0.07 | 0.05 | 0.06 | 0.04 | 0.04 | 0.04 | 0.06 | 0.04 | 0.04 | 0.04 | 0.04 | 0.06 | 0.04 | 0.02 | -0.00 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 0.46 | 0.28 | 0.64 | 0.20 | 0.46 | 0.28 |
| 2013 | 0.39 | 1.53 | 1.30 | 0.77 | 0.21 | 1.53 | 1.30 |
| 2014 | -0.17 | 1.64 | 1.36 | 1.70 | 1.17 | 1.64 | 1.36 |
| 2015 | -0.54 | 1.26 | 1.10 | 1.73 | 1.30 | 1.26 | 1.10 |
| 2016 | 0.50 | -0.98 | -1.19 | -0.39 | -0.94 | -0.98 | -1.19 |
| 2017 | -0.03 | -0.12 | -0.32 | -0.92 | -1.30 | -0.12 | -0.32 |
| 2018 | -0.31 | 0.58 | 0.42 | -0.02 | -0.40 | 0.58 | 0.42 |
| 2019 | -0.28 | -0.45 | -0.59 | -0.59 | -0.97 | -0.45 | -0.59 |
| 2020 | 0.42 | 0.59 | 0.48 | 0.50 | 0.25 | 0.59 | 0.48 |
| 2021 | 0.72 | 1.65 | 1.50 | 1.39 | 1.00 | 1.65 | 1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.54

- Top 1% of name-days: -8% of the gross P&L (23% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 2.11% against 2.25%).
- Against the market: long side 1.91% a year (Sharpe 0.63), short side 0.36% (Sharpe 0.14; positive = its names lagged the market); long share 84%. Raw: long 9.76%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.06% | 0.05 | 0.21 |
| mid | 47% | 1.06% | 0.58 | 0.33 |
| high | 50% | 1.13% | 0.42 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZYNE@2015-08-05 | ZYNE | -0.177% | -7.9% | 598 |
| INHX@2004-06-04 |  | 0.119% | 5.3% | 40 |
| AMD@2004-01-02 | AMD | 0.118% | 5.3% | 1518 |
| MU@2004-01-02 | MU | 0.113% | 5.0% | 2517 |
| WLL@2004-01-02 | WLL | 0.110% | 4.9% | 2077 |
| VSI@2009-10-28 | VSI | 0.100% | 4.4% | 1469 |
| NVDA@2004-01-02 | NVDA | 0.095% | 4.2% | 2517 |
| TDSC@2004-01-02 | DDD | 0.089% | 3.9% | 2434 |
| FCX@2004-01-02 | FCX | 0.083% | 3.7% | 2497 |
| GME@2004-01-02 | GME | 0.082% | 3.6% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00806 | 140.1% | 1.1300% | 5.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00775 | 145.0% | 1.1240% | 5.0% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00842 | 88.3% | -0.7434% | -3.3% |  |
| 2015-11-04 | FBST@2004-01-02 | EFOI | 0.01636 | 37.0% | 0.6051% | 2.7% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.00875 | -55.7% | -0.4874% | -2.2% |  |
| 2017-08-09 | VSI@2009-10-28 | VSI | -0.01316 | -36.5% | 0.4799% | 2.1% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00620 | 75.0% | -0.4647% | -2.1% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00563 | 76.3% | 0.4296% | 1.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00491 | 87.3% | 0.4284% | 1.9% |  |
| 2015-08-14 | AAVL@2014-07-31 | AAVL | -0.01499 | -27.6% | 0.4141% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: -41% of the gross P&L (23% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.41% against 1.57%).
- Against the market: long side 1.64% a year (Sharpe 0.57), short side -0.08% (Sharpe -0.02; positive = its names lagged the market); long share 105%. Raw: long 9.51%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | -0.17% | -0.10 | 0.19 |
| mid | 36% | 0.57% | 0.29 | 0.33 |
| high | 75% | 1.17% | 0.46 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZYNE@2015-08-05 | ZYNE | -0.359% | -22.8% | 474 |
| WLL@2004-01-02 | WLL | 0.198% | 12.6% | 1979 |
| MU@2004-01-02 | MU | 0.197% | 12.5% | 2468 |
| ESPR@2013-06-26 | ESPR | -0.158% | -10.0% | 1538 |
| ATW@2004-01-02 | ATW | -0.149% | -9.5% | 1145 |
| AVII@2004-01-02 | SRPT | -0.141% | -9.0% | 2155 |
| AMD@2004-01-02 | AMD | 0.128% | 8.2% | 1390 |
| MSM@2004-01-02 | MSM | -0.116% | -7.4% | 2057 |
| SOLR@2008-07-24 |  | 0.115% | 7.3% | 438 |
| NFLX@2004-01-02 | NFLX | 0.107% | 6.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.04458 | 52.5% | -2.3404% | -14.9% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | -0.06261 | 21.2% | -1.3280% | -8.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00515 | 140.1% | 0.7215% | 4.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00748 | -92.8% | 0.6942% | 4.4% | yes |
| 2016-02-23 | PTCT@2013-06-20 | PTCT | -0.00961 | -61.6% | 0.5923% | 3.8% |  |
| 2017-07-28 | DRQ@2004-01-02 | DRQ | -0.05061 | -11.7% | 0.5908% | 3.8% |  |
| 2017-10-03 | ZYNE@2015-08-05 | ZYNE | -0.04334 | 12.5% | -0.5436% | -3.5% |  |
| 2017-08-14 | ZYNE@2015-08-05 | ZYNE | -0.06239 | -8.7% | 0.5414% | 3.4% |  |
| 2016-10-17 | PTCT@2013-06-20 | PTCT | -0.01323 | -39.9% | 0.5284% | 3.4% |  |
| 2017-09-29 | ZYNE@2015-08-05 | ZYNE | -0.04465 | -11.4% | 0.5108% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.17 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **91,240**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
