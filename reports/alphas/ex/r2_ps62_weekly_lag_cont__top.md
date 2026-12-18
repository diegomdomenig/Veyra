# r2_ps62_weekly_lag_cont__top

Main within the more liquid half.

Family PS, catalogue idea PS62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.06 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.22 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -199% / 16% / 39% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.30 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 9.4% |
| cost-model cost a year | 1.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / 0.46% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.10 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.03 | -0.02 |
| residual Sharpe after momentum and reversal | 0.06 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.11 |
| rank IC x 100 | 0.11 | 0.08 |
| IC t-stat | 1.30 | 0.72 |
| P&L t-stat, gross, unsmoothed | 0.10 | -0.06 |
| Sharpe, gross, best-net half-life | 0.23 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.74 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.23 | **0.06** | 0.86 | -0.18 | 0.73 |
| unsmoothed (h0) | 0.03 | 0.35 | 0.09 | -0.30 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.23 | 0.10 | 0.09 | -0.08 | -0.11 | 0.77 | 0.12 | 0.33 | 0.27 | -0.35 | -0.37 | -0.33 | -0.28 | 0.23 | 0.74 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.76 | 0.03 | -17.30% | 17.12% | 135.9% |
| 2 | -3.14 | -0.43 | -10.36% | 8.71% | 69.1% |
| 5 | -1.82 | -0.42 | -6.44% | 4.71% | 37.4% |
| 10 | -1.14 | -0.27 | -4.27% | 3.02% | 24.0% |
| 20 | -0.62 | -0.06 | -2.53% | 2.03% | 16.1% |
| 40 | -0.25 | 0.13 | -1.10% | 1.43% | 11.3% |
| 60 | -0.08 | 0.23 | -0.35% | 1.19% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.02 | -0.03 | -0.02 | -0.09 | 0.06 | 0.07 | 0.07 | -0.01 | -0.10 | 0.03 | 0.10 | 0.15 | 0.13 | -0.00 | 0.03 | 0.09 | 0.17 | 0.22 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | -1.01 | -1.42 | 0.89 | -9.00 | -1.01 | -1.42 |
| 2013 | -0.13 | 0.94 | 0.49 | -0.26 | -12.28 | 0.94 | 0.49 |
| 2014 | -0.18 | 1.16 | 0.75 | 0.46 | -7.76 | 1.16 | 0.75 |
| 2015 | 0.43 | 1.33 | 1.07 | 1.21 | -5.81 | 1.33 | 1.07 |
| 2016 | 0.03 | -1.49 | -1.89 | 0.59 | -7.24 | -1.49 | -1.89 |
| 2017 | -0.24 | 0.70 | 0.30 | -1.34 | -10.80 | 0.70 | 0.30 |
| 2018 | 0.14 | 0.96 | 0.61 | 0.22 | -8.74 | 0.96 | 0.61 |
| 2019 | -0.13 | -0.85 | -1.20 | -1.07 | -9.35 | -0.85 | -1.20 |
| 2020 | 0.42 | 0.33 | 0.14 | -0.19 | -4.04 | 0.33 | 0.14 |
| 2021 | 0.24 | 0.18 | -0.12 | -0.14 | -5.03 | 0.18 | -0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.23

- Top 1% of name-days: -199% of the gross P&L (16% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 1.02% against 1.08%).
- Against the market: long side 0.61% a year (Sharpe 0.19), short side 0.46% (Sharpe 0.18; positive = its names lagged the market); long share 57%. Raw: long 8.47%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.04% | -0.29 | 0.01 |
| mid | 6% | 0.06% | 0.04 | 0.35 |
| high | 98% | 1.06% | 0.30 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.076% | 7.0% | 2517 |
| SQ@2015-11-19 | SQ | 0.072% | 6.6% | 1278 |
| GME@2004-01-02 | GME | 0.069% | 6.3% | 2284 |
| CCw@2015-06-19 | CC | 0.068% | 6.2% | 1384 |
| TSLA@2010-06-29 | TSLA | 0.061% | 5.6% | 2517 |
| AMC@2013-12-18 | AMC | 0.061% | 5.6% | 1007 |
| SHOP@2015-05-21 | SHOP | 0.060% | 5.5% | 1358 |
| NVAX@2004-01-02 | NVAX | 0.058% | 5.4% | 907 |
| AVII@2004-01-02 | SRPT | -0.051% | -4.7% | 2327 |
| KMRT@2004-01-02 | SHLD | -0.050% | -4.6% | 1490 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00287 | 199.7% | -0.5723% | -5.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00657 | 68.6% | 0.4505% | 4.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00340 | 95.2% | 0.3233% | 3.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00356 | 85.8% | -0.3058% | -2.8% |  |
| 2017-11-09 | OSTK@2004-01-02 | OSTK | 0.00929 | 30.7% | 0.2851% | 2.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00088 | 295.4% | -0.2602% | -2.4% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | 0.00490 | 50.7% | 0.2486% | 2.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00236 | 103.9% | 0.2449% | 2.3% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.00440 | 52.7% | 0.2318% | 2.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00164 | 140.1% | 0.2297% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.03

- Top 1% of name-days: -161% of the gross P&L (12% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.03% against 0.08%).
- Against the market: long side -0.27% a year (Sharpe -0.13), short side 0.37% (Sharpe 0.18; positive = its names lagged the market); long share -285%. Raw: long 7.58%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 184% | 0.14% | 0.12 | 0.34 |
| high | -84% | -0.06% | -0.03 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.067% | 87.5% | 1276 |
| AMC@2013-12-18 | AMC | 0.048% | 62.1% | 559 |
| CLR@2007-05-15 | CLR | 0.045% | 58.8% | 2517 |
| SIG@2004-11-16 | SIG | -0.043% | -56.1% | 2376 |
| CODX@2017-07-12 | CODX | -0.042% | -54.5% | 175 |
| TSLA@2010-06-29 | TSLA | 0.040% | 52.1% | 2517 |
| UAA@2016-12-07 | UAA | -0.038% | -49.4% | 1026 |
| COTY@2013-06-13 | COTY | -0.038% | -49.1% | 1500 |
| STX@2004-01-02 | STX | 0.038% | 49.0% | 2517 |
| DALw@2007-04-26 | DAL | -0.036% | -47.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00215 | 295.4% | 0.6346% | 82.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00193 | 97.6% | -0.1884% | -24.5% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00267 | -64.1% | -0.1715% | -22.3% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | 0.00294 | 57.2% | 0.1684% | 21.9% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | 0.00303 | -55.0% | -0.1665% | -21.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00079 | 199.7% | -0.1584% | -20.6% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00228 | 67.6% | -0.1544% | -20.1% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00226 | 67.9% | 0.1534% | 20.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00153 | 95.2% | 0.1461% | 19.0% |  |
| 2016-10-06 | ALNY@2004-05-28 | ALNY | -0.00301 | -48.5% | 0.1459% | 19.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.14 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **72,200**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
