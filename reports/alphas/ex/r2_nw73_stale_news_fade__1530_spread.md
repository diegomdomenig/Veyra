# r2_nw73_stale_news_fade__1530_spread

Post-hoc [1530]: as __1530 with the two legs: -z1530[t] (then -z[t]) where the staleness of the articles known by 15:30 of t is >= 0.6, +z where it is <= 0.2.

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 1.00 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.94 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 21% / 27% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.53 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.86% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.90 |
| best-gross half-life | 40 | 5 |
| Sharpe, gross, unsmoothed | 0.42 | 0.57 |
| residual Sharpe after momentum and reversal | 1.00 | 1.19 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.90 |
| rank IC x 100 | 0.02 | 0.03 |
| IC t-stat | 0.53 | 0.62 |
| P&L t-stat, gross, unsmoothed | 1.30 | 1.79 |
| Sharpe, gross, best-net half-life | 0.93 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.94 | **1.00** | 0.06 | -0.06 | 0.04 |
| unsmoothed (h0) | 0.42 | 0.56 | -0.00 | -0.24 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.10 | 0.01 | 0.03 | 0.01 | -0.04 | 0.17 | 0.07 | 0.09 | 0.11 | -0.07 | -0.06 | -0.07 | -0.05 | 0.05 | 0.05 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.43 | 0.42 | -7.90% | 9.98% | 79.2% |
| 2 | -0.52 | 0.80 | -1.97% | 4.71% | 37.4% |
| 5 | -0.27 | 0.82 | -0.74% | 2.76% | 21.9% |
| 10 | -0.07 | 0.83 | -0.15% | 1.73% | 13.8% |
| 20 | 0.20 | 0.92 | 0.38% | 1.09% | 8.7% |
| 40 | 0.36 | 0.94 | 0.63% | 0.75% | 6.0% |
| 60 | 0.41 | 0.93 | 0.71% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.02 | 0.02 | 0.00 | -0.03 | -0.04 | 0.00 | 0.00 | 0.00 | -0.01 | -0.01 | -0.02 | 0.03 | 0.03 | 0.04 | 0.01 | 0.03 | 0.04 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 1.35 | 0.69 | 1.08 | -0.73 | 1.16 | 0.56 |
| 2013 | -0.05 | 1.25 | 0.59 | -0.74 | -3.13 | 1.60 | 1.02 |
| 2014 | 0.05 | 1.20 | 0.52 | 0.45 | -1.95 | 1.23 | 0.63 |
| 2015 | 0.21 | 1.05 | 0.43 | -0.27 | -2.30 | 0.88 | 0.33 |
| 2016 | 0.05 | 0.55 | -0.05 | 1.18 | -0.88 | 0.02 | -0.55 |
| 2017 | -0.17 | 0.82 | 0.30 | 0.38 | -1.30 | 0.96 | 0.51 |
| 2018 | -0.19 | 0.88 | 0.33 | -0.67 | -2.62 | 0.92 | 0.43 |
| 2019 | -0.06 | 1.83 | 1.29 | 0.08 | -1.66 | 1.70 | 1.22 |
| 2020 | 0.15 | -0.69 | -1.21 | 0.58 | -0.85 | -0.50 | -0.98 |
| 2021 | 0.14 | 1.70 | 1.16 | 1.74 | 0.06 | 1.80 | 1.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.94

- Top 1% of name-days: 61% of the gross P&L (21% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 1.56% against 1.63%).
- Against the market: long side 0.74% a year (Sharpe 0.41), short side 0.90% (Sharpe 0.52; positive = its names lagged the market); long share 45%. Raw: long 8.59%, short -6.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.40% | 0.41 | 0.20 |
| mid | 45% | 0.74% | 0.61 | 0.31 |
| high | 30% | 0.50% | 0.45 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.108% | 6.6% | 1295 |
| CLN@2004-01-02 | CLSN | 0.077% | 4.7% | 11 |
| AAPL@2004-01-02 | AAPL | 0.067% | 4.1% | 2517 |
| FCAU@2014-10-13 | STLA | 0.066% | 4.1% | 1574 |
| SAGE@2014-07-18 | SAGE | 0.060% | 3.7% | 1582 |
| PLUG@2004-01-02 | PLUG | 0.058% | 3.6% | 442 |
| SQ@2015-11-19 | SQ | 0.058% | 3.5% | 1275 |
| AVGO@2009-08-06 | AVGO | -0.051% | -3.1% | 2517 |
| ARQL@2004-01-02 |  | 0.051% | 3.1% | 84 |
| WKHS@2016-01-07 | WKHS | -0.050% | -3.1% | 357 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00911 | -81.2% | 0.7397% | 4.5% | yes |
| 2021-02-02 | RIMM@2004-01-02 | BB | 0.02475 | -21.1% | -0.5210% | -3.2% |  |
| 2014-03-07 | NLNK@2011-11-11 | NLNK | -0.03047 | -16.2% | 0.4938% | 3.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00480 | 85.8% | -0.4119% | -2.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00396 | 103.9% | 0.4111% | 2.5% |  |
| 2012-01-13 | IDIX@2004-07-22 | IDIX | 0.02892 | 13.5% | 0.3891% | 2.4% |  |
| 2020-03-05 | NVAX@2004-01-02 | NVAX | -0.02587 | 13.7% | -0.3542% | -2.2% |  |
| 2020-03-16 | RDNT@2007-02-14 | RDNT | 0.01180 | -28.8% | -0.3394% | -2.1% |  |
| 2020-03-18 | RDNT@2007-02-14 | RDNT | 0.01006 | -32.8% | -0.3302% | -2.0% |  |
| 2012-01-10 | IDIX@2004-07-22 | IDIX | 0.01346 | 24.2% | 0.3260% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: 44% of the gross P&L (15% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 2.51% against 2.33%).
- Against the market: long side 0.16% a year (Sharpe 0.04), short side 2.15% (Sharpe 0.49; positive = its names lagged the market); long share 7%. Raw: long 7.97%, short -5.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.00 | 0.15 |
| mid | 55% | 1.27% | 0.36 | 0.27 |
| high | 45% | 1.06% | 0.31 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.310% | 13.3% | 284 |
| ALNY@2004-05-28 | ALNY | 0.272% | 11.7% | 336 |
| AIMT@2015-08-06 | AIMT | -0.269% | -11.6% | 36 |
| MNK@2013-07-01 | MNK | 0.208% | 8.9% | 242 |
| SGMO@2004-01-02 | SGMO | -0.191% | -8.2% | 105 |
| INSM@2004-01-02 | INSM | 0.189% | 8.1% | 86 |
| CRSP@2016-10-19 | CRSP | 0.188% | 8.1% | 123 |
| TSLA@2010-06-29 | TSLA | -0.181% | -7.8% | 914 |
| GDP@2004-01-02 | GDP | -0.179% | -7.7% | 83 |
| ITMN@2004-01-02 | ITMN | 0.177% | 7.6% | 77 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.01445 | 171.6% | -2.4789% | -10.7% |  |
| 2019-01-02 | WATT@2014-03-28 | WATT | 0.12119 | 18.7% | 2.2605% | 9.7% |  |
| 2017-12-28 | WATT@2014-03-28 | WATT | 0.06205 | 33.2% | 2.0604% | 8.9% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.05180 | -38.4% | -1.9886% | -8.6% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | 0.05545 | -35.8% | -1.9861% | -8.6% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.02678 | -55.7% | -1.4921% | -6.4% |  |
| 2018-01-02 | WATT@2014-03-28 | WATT | -0.09526 | 14.9% | -1.4154% | -6.1% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.02025 | 68.1% | 1.3782% | 5.9% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.02405 | 57.0% | -1.3702% | -5.9% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | -0.06073 | 21.2% | -1.2881% | -5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.11 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **84,401**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
