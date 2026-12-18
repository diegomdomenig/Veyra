# r2_nw7_large_move_no_news_reversal__vol

As main sized by inverse volatility (scale = vol).

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.01** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.74 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.06 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 17% / -7% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.68 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 2.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.80 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 0.81% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.64 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.25 | 0.20 |
| residual Sharpe after momentum and reversal | 0.74 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.68 |
| rank IC x 100 | 0.18 | 0.21 |
| IC t-stat | 2.68 | 2.57 |
| P&L t-stat, gross, unsmoothed | 0.80 | 0.67 |
| Sharpe, gross, best-net half-life | 0.98 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.27 |
| best-net half-life | 40 | 60 |
| style R² | 0.36 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.01 | **0.74** | -0.02 | 0.26 | 0.26 |
| unsmoothed (h0) | 0.25 | -0.17 | 0.06 | 0.59 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.21 | -0.02 | -0.10 | 0.07 | 0.20 | -0.12 | -0.47 | 0.07 | -0.15 | 0.09 | 0.15 | 0.19 | 0.15 | 0.07 | 0.36 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | 0.25 | -5.18% | 6.07% | 48.2% |
| 2 | -0.49 | 0.51 | -1.73% | 3.29% | 26.1% |
| 5 | -0.12 | 0.73 | -0.33% | 2.13% | 16.9% |
| 10 | 0.15 | 0.90 | 0.33% | 1.43% | 11.3% |
| 20 | 0.39 | 1.01 | 0.74% | 0.94% | 7.5% |
| 40 | 0.44 | 0.98 | 0.75% | 0.67% | 5.3% |
| 60 | 0.43 | 0.95 | 0.70% | 0.57% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.21 | 0.17 | 0.19 | 0.15 | 0.15 | 0.15 | 0.16 | 0.13 | 0.18 | 0.18 | 0.17 | 0.10 | 0.11 | 0.04 | 0.06 | 0.09 | 0.14 | 0.09 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.74 | -0.20 | 1.16 | -0.89 | 0.52 | -0.26 |
| 2013 | 0.06 | 0.08 | -1.01 | -1.41 | -4.29 | -0.17 | -1.05 |
| 2014 | -0.11 | 0.82 | -0.05 | -0.96 | -2.77 | 0.67 | -0.06 |
| 2015 | 0.13 | 1.59 | 0.77 | 1.24 | -0.61 | 1.70 | 1.00 |
| 2016 | 0.23 | 0.48 | -0.32 | 0.27 | -1.18 | 0.67 | -0.03 |
| 2017 | 0.09 | 0.29 | -0.58 | -1.28 | -2.99 | 0.76 | 0.03 |
| 2018 | 0.40 | 1.01 | 0.05 | 1.26 | -0.83 | 1.09 | 0.30 |
| 2019 | 0.11 | 1.89 | 1.15 | -1.26 | -2.69 | 1.56 | 0.90 |
| 2020 | 0.24 | 0.82 | 0.53 | 0.76 | 0.04 | 0.89 | 0.62 |
| 2021 | 0.50 | 3.52 | 2.82 | 1.69 | 0.39 | 3.29 | 2.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.01

- Top 1% of name-days: 51% of the gross P&L (17% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 1.98% against 1.93%).
- Against the market: long side 1.05% a year (Sharpe 0.74), short side 0.89% (Sharpe 0.51; positive = its names lagged the market); long share 54%. Raw: long 8.91%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.53% | 0.54 | 0.37 |
| mid | 38% | 0.74% | 0.72 | 0.35 |
| high | 34% | 0.66% | 0.83 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SAM@2004-01-02 | SAM | -0.036% | -1.8% | 2517 |
| IBKR@2007-05-04 | IBKR | -0.035% | -1.8% | 2517 |
| BTE@2006-03-27 | BTE | -0.035% | -1.8% | 943 |
| IMAX@2004-01-02 | IMAX | -0.034% | -1.8% | 2517 |
| AER@2006-11-21 | AER | -0.032% | -1.7% | 2517 |
| FFBC@2004-01-02 | FFBC | -0.032% | -1.6% | 2517 |
| SSW@2005-08-09 | ATCO | 0.031% | 1.6% | 2517 |
| MSTR@2004-01-02 | MSTR | -0.030% | -1.6% | 2517 |
| SFL@2004-06-17 | SFL | 0.030% | 1.6% | 2517 |
| DNLI@2017-12-08 | DNLI | 0.030% | 1.6% | 703 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-13 | AZPN@2004-01-02 | AZPN | 0.00863 | 29.1% | 0.2508% | 1.3% |  |
| 2020-08-06 | DNLI@2017-12-08 | DNLI | 0.00669 | 36.2% | 0.2423% | 1.3% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00294 | -60.0% | -0.1764% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00071 | 230.9% | -0.1642% | -0.8% |  |
| 2016-06-30 | HSY@2004-01-02 | HSY | -0.00952 | 16.8% | -0.1602% | -0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00093 | 172.2% | -0.1598% | -0.8% |  |
| 2015-05-15 | NYLD@2013-07-17 | NYLD | -0.00325 | -48.8% | 0.1587% | 0.8% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00224 | 69.2% | 0.1549% | 0.8% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | -0.00240 | -63.6% | 0.1527% | 0.8% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | 0.00215 | -69.3% | -0.1494% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: -73% of the gross P&L (15% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.68% against 1.15%).
- Against the market: long side 0.24% a year (Sharpe 0.07), short side 0.95% (Sharpe 0.27; positive = its names lagged the market); long share 20%. Raw: long 8.16%, short -7.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -95% | -1.09% | -0.37 | 0.40 |
| mid | 91% | 1.04% | 0.38 | 0.35 |
| high | 104% | 1.19% | 0.67 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMO@2004-01-02 | SGMO | 0.268% | 23.3% | 185 |
| CVT@2013-08-09 |  | -0.239% | -20.8% | 31 |
| DLX@2004-01-02 | DLX | -0.161% | -14.0% | 269 |
| NTCT@2004-01-02 | NTCT | 0.146% | 12.7% | 273 |
| IMGN@2004-01-02 | IMGN | -0.145% | -12.6% | 173 |
| CRON@2018-02-27 | CRON | 0.143% | 12.5% | 82 |
| ARDX@2014-06-19 | ARDX | 0.139% | 12.1% | 50 |
| TRIP@2011-12-21 | TRIP | -0.133% | -11.6% | 183 |
| CURO@2017-12-07 | CURO | 0.128% | 11.1% | 13 |
| PCRX@2011-02-03 | PCRX | -0.127% | -11.1% | 227 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.03436 | 65.4% | -2.2469% | -19.6% |  |
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.02821 | -46.8% | -1.3209% | -11.5% |  |
| 2020-06-11 | CRON@2018-02-27 | CRON | -0.08490 | -15.4% | 1.3088% | 11.4% |  |
| 2020-06-18 | SGMO@2004-01-02 | SGMO | -0.09425 | -13.2% | 1.2422% | 10.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.01351 | 85.3% | -1.1527% | -10.1% |  |
| 2020-05-18 | SOI@2017-05-12 | SOI | 0.08647 | 12.8% | 1.1059% | 9.7% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.03142 | 33.8% | -1.0619% | -9.3% |  |
| 2020-05-06 | AKCA@2017-07-14 | AKCA | 0.11935 | -8.0% | -0.9580% | -8.4% |  |
| 2020-05-06 | INSP@2004-01-02 | BCOR | 0.05361 | -17.6% | -0.9434% | -8.2% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.02574 | 36.0% | -0.9257% | -8.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.24 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **53,510**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
