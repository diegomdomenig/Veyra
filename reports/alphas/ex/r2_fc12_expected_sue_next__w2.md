# r2_fc12_expected_sue_next__w2

F = 0.35 sue + 0.20 sue[1] + 0.10 sue[2] - 0.25 sue[3] (seasonal EPS surprises, each clipped +-3, all public by the latest release), in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 2: the sessions around the release only.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.05 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.17 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -189% / 18% / 37% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.54 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / -0.00% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | -0.10 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | -0.12 | -0.27 |
| residual Sharpe after momentum and reversal | -0.05 | -0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | -0.10 |
| rank IC x 100 | 0.05 | 0.04 |
| IC t-stat | 0.54 | 0.41 |
| P&L t-stat, gross, unsmoothed | -0.42 | -0.92 |
| Sharpe, gross, best-net half-life | 0.15 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.15 | **-0.05** | 0.18 | 0.01 | 0.20 |
| unsmoothed (h0) | -0.12 | -0.17 | 0.11 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.14 | 0.00 | 0.03 | -0.01 | 0.03 | 0.40 | -0.04 | 0.18 | 0.12 | -0.14 | -0.17 | 0.03 | -0.10 | 0.26 | 0.25 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.03 | -0.12 | -4.53% | 3.90% | 31.0% |
| 2 | -1.01 | -0.24 | -2.91% | 2.10% | 16.7% |
| 5 | -0.83 | -0.07 | -1.92% | 1.63% | 13.0% |
| 10 | -0.71 | 0.03 | -1.62% | 1.52% | 12.0% |
| 20 | -0.54 | 0.10 | -1.13% | 1.12% | 8.9% |
| 40 | -0.30 | 0.07 | -0.54% | 0.42% | 3.3% |
| 60 | -0.21 | 0.15 | -0.38% | 0.40% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.03 | 0.04 | 0.17 | 0.13 | 0.08 | 0.07 | 0.07 | 0.11 | 0.04 | 0.05 | 0.06 | 0.18 | 0.25 | 0.18 | 0.16 | 0.14 | 0.06 | -0.04 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 0.78 | 0.36 | 1.52 | 0.35 | 0.78 | 0.36 |
| 2013 | 0.12 | 0.40 | -0.11 | 0.47 | -0.56 | 0.40 | -0.11 |
| 2014 | 0.18 | 0.10 | -0.41 | 0.67 | -0.56 | 0.10 | -0.41 |
| 2015 | -0.10 | 0.07 | -0.27 | -0.70 | -1.45 | 0.07 | -0.27 |
| 2016 | -0.27 | -0.79 | -1.16 | -0.56 | -1.40 | -0.79 | -1.16 |
| 2017 | 0.32 | 0.07 | -0.30 | -0.42 | -1.33 | 0.07 | -0.30 |
| 2018 | -0.12 | 0.32 | -0.03 | -0.86 | -1.97 | 0.32 | -0.03 |
| 2019 | -0.29 | 0.26 | -0.13 | 0.03 | -0.86 | 0.26 | -0.13 |
| 2020 | 0.21 | -0.37 | -0.64 | 0.02 | -0.69 | -0.37 | -0.64 |
| 2021 | 0.12 | 1.06 | 0.74 | -0.43 | -1.46 | 1.06 | 0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.15

- Top 1% of name-days: -189% of the gross P&L (18% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.30% against 0.26%).
- Against the market: long side 0.26% a year (Sharpe 0.18), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 101%. Raw: long 8.12%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 0.18% | 0.17 | 0.30 |
| mid | 39% | 0.10% | 0.10 | 0.32 |
| high | -9% | -0.02% | -0.03 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.097% | -36.7% | 757 |
| GILD@2004-01-02 | GILD | -0.088% | -33.5% | 2517 |
| SOLR@2008-07-24 |  | -0.086% | -32.8% | 317 |
| FIXX@2018-03-28 | FIXX | 0.080% | 30.2% | 413 |
| OMI@2004-01-02 | OMI | 0.076% | 28.9% | 2228 |
| EXPI@2018-05-21 | EXPI | 0.072% | 27.2% | 292 |
| EHTH@2006-10-13 | EHTH | 0.070% | 26.4% | 1358 |
| SGMO@2004-01-02 | SGMO | 0.069% | 26.3% | 1839 |
| CUBI@2013-05-16 | CUBI | 0.060% | 22.8% | 1305 |
| NLNK@2011-11-11 | NLNK | -0.057% | -21.8% | 1047 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-15 | FIXX@2018-03-28 | FIXX | -0.02354 | -27.8% | 0.6537% | 24.9% |  |
| 2020-03-04 | QPSA@2011-01-21 | MEET | -0.01810 | 23.1% | -0.4183% | -15.9% |  |
| 2015-11-04 | MXL@2010-03-24 | MXL | -0.01427 | 27.9% | -0.3979% | -15.1% |  |
| 2017-11-09 | OSTK@2004-01-02 | OSTK | -0.01292 | 30.7% | -0.3964% | -15.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00372 | 95.9% | 0.3571% | 13.6% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.00600 | 52.4% | -0.3143% | -11.9% |  |
| 2017-05-02 | HSKA@2004-01-02 | HSKA | 0.02164 | -14.2% | -0.3074% | -11.7% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00481 | 62.5% | -0.3009% | -11.4% |  |
| 2021-08-27 | MWK@2019-06-12 | ATER | -0.00601 | 47.2% | -0.2836% | -10.8% |  |
| 2017-12-11 | OSTK@2004-01-02 | OSTK | -0.01288 | 22.0% | -0.2836% | -10.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: 24% of the gross P&L (18% of the absolute contributions); top 10 names: 165%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.64% against -0.54%).
- Against the market: long side -0.59% a year (Sharpe -0.17), short side 0.08% (Sharpe 0.02; positive = its names lagged the market); long share 115%. Raw: long 2.79%, short -3.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -122% | 0.66% | 0.25 | 0.10 |
| mid | 194% | -1.05% | -0.43 | 0.11 |
| high | 28% | -0.15% | -0.06 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | -0.341% | 62.8% | 123 |
| OMER@2009-10-08 | OMER | 0.255% | -47.0% | 63 |
| GEB@2004-01-02 | INO | -0.241% | 44.4% | 36 |
| NVAX@2004-01-02 | NVAX | -0.206% | 37.9% | 36 |
| MYGN@2004-01-02 | MYGN | -0.188% | 34.6% | 108 |
| FGEN@2014-11-14 | FGEN | -0.165% | 30.3% | 56 |
| SPWRA@2008-09-30 | SPWR | 0.161% | -29.6% | 114 |
| ATHN@2007-09-20 |  | -0.160% | 29.4% | 104 |
| AVII@2004-01-02 | SRPT | -0.150% | 27.6% | 98 |
| PEGA@2004-01-02 | PEGA | 0.136% | -25.1% | 95 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-03 | OMER@2009-10-08 | OMER | 0.03109 | 55.4% | 1.7210% | -31.7% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.02596 | 62.5% | -1.6233% | 29.9% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.02448 | -64.0% | -1.5668% | 28.9% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | 0.02379 | 58.3% | 1.3862% | -25.5% |  |
| 2016-03-01 | ASPS@2009-08-10 | ASPS | 0.04855 | -28.4% | -1.3788% | 25.4% |  |
| 2020-05-21 | LTD@2004-01-02 | LB | -0.06994 | 18.2% | -1.2764% | 23.5% |  |
| 2016-08-10 | MYGN@2004-01-02 | MYGN | 0.03638 | -33.1% | -1.2051% | 22.2% |  |
| 2018-03-08 | ZAGG@2009-11-10 | ZAGG | 0.05318 | -22.4% | -1.1924% | 22.0% |  |
| 2020-11-10 | GEB@2004-01-02 | INO | -0.03101 | 35.4% | -1.0982% | 20.2% |  |
| 2015-05-12 | RAX@2008-08-08 | RAX | 0.08086 | -13.5% | -1.0912% | 20.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | -0.14 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **61,196**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
