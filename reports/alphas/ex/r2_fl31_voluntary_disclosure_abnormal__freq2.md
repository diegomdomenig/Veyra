# r2_fl31_voluntary_disclosure_abnormal__freq2

FL31 abnormal voluntary disclosure: (V - base) / sqrt(base + 1), V the firm's count of voluntary 8-Ks (items within 7.01, 8.01, 9.01; no earnings 2.02 within a session, no M&A event within 5 sessions before) known on rows t-W .. t-1, base its count over the 504 sessions before scaled to W; W = 63; only firms with base >= 2 (16+ voluntary 8-Ks in the 504 sessions; others neutral).

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.37 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.35 / -0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 20% / 26% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.89 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 6% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.40% / 2.72% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.28 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.01 | -0.14 |
| residual Sharpe after momentum and reversal | 0.37 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.21 |
| rank IC x 100 | 0.04 | 0.01 |
| IC t-stat | 0.89 | 0.34 |
| P&L t-stat, gross, unsmoothed | 0.02 | -0.44 |
| Sharpe, gross, best-net half-life | 0.42 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.42 | **0.37** | 0.07 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.01 | 0.01 | 0.03 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.04 | 0.01 | -0.06 | 0.05 | -0.08 | 0.07 | -0.03 | 0.01 | 0.04 | 0.01 | -0.07 | -0.03 | -0.07 | 0.04 | 0.03 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | 0.01 | -1.90% | 1.67% | 13.3% |
| 2 | -0.28 | 0.09 | -0.90% | 0.94% | 7.5% |
| 5 | -0.16 | 0.15 | -0.51% | 0.71% | 5.7% |
| 10 | -0.05 | 0.22 | -0.16% | 0.59% | 4.7% |
| 20 | 0.05 | 0.29 | 0.15% | 0.50% | 4.0% |
| 40 | 0.16 | 0.38 | 0.51% | 0.43% | 3.4% |
| 60 | 0.21 | 0.42 | 0.66% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.07 | 0.07 | 0.08 | 0.07 | 0.06 | 0.04 | 0.06 | 0.03 | 0.01 | 0.03 | 0.06 | 0.06 | 0.06 | 0.02 | 0.05 | 0.03 | 0.05 | 0.04 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 1.55 | 1.32 | 1.74 | 0.98 | 1.55 | 1.32 |
| 2013 | -0.09 | 0.96 | 0.71 | -0.34 | -1.15 | 0.96 | 0.71 |
| 2014 | -0.12 | -0.87 | -1.13 | -0.70 | -1.55 | -0.87 | -1.13 |
| 2015 | 0.21 | -0.22 | -0.45 | 0.30 | -0.43 | -0.22 | -0.45 |
| 2016 | 0.24 | 0.01 | -0.21 | 0.06 | -0.50 | 0.01 | -0.21 |
| 2017 | -0.12 | 1.44 | 1.25 | -0.07 | -0.60 | 1.44 | 1.25 |
| 2018 | 0.15 | -3.16 | -3.41 | -1.19 | -1.78 | -3.16 | -3.41 |
| 2019 | 0.01 | 0.73 | 0.55 | 0.21 | -0.33 | 0.73 | 0.55 |
| 2020 | -0.09 | 1.57 | 1.38 | 0.37 | -0.10 | 1.57 | 1.38 |
| 2021 | -0.15 | 0.95 | 0.77 | -0.32 | -0.88 | 0.95 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.42

- Top 1% of name-days: 22% of the gross P&L (20% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.02% against 1.31%).
- Against the market: long side -1.40% a year (Sharpe -0.49), short side 2.72% (Sharpe 0.92; positive = its names lagged the market); long share -106%. Raw: long 6.47%, short -5.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 1.05% | 0.57 | 0.23 |
| mid | 3% | 0.04% | 0.01 | 0.28 |
| high | 17% | 0.23% | 0.12 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.460% | 35.1% | 695 |
| ZONA@2004-01-02 | RPRX | 0.226% | 17.2% | 674 |
| CYTK@2004-04-29 | CYTK | 0.215% | 16.4% | 1155 |
| JBLU@2004-01-02 | JBLU | -0.210% | -16.0% | 2092 |
| TGTX@2013-05-30 | TGTX | -0.183% | -13.9% | 904 |
| LBIO@2015-02-26 | IOVA | -0.174% | -13.3% | 745 |
| FOLD@2007-05-31 | FOLD | 0.173% | 13.2% | 1150 |
| CHRS@2014-11-06 | CHRS | -0.172% | -13.1% | 1231 |
| IMMU@2004-01-02 |  | -0.172% | -13.1% | 865 |
| ACOR@2006-02-10 | ACOR | 0.171% | 13.0% | 1929 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.02017 | 72.7% | 1.4655% | 11.2% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.01902 | 70.5% | 1.3421% | 10.2% |  |
| 2021-03-01 | CATS@2017-04-26 | OTRK | -0.02069 | -46.4% | 0.9590% | 7.3% |  |
| 2021-11-05 | BLUE@2013-06-19 | BLUE | 0.01668 | -47.8% | -0.7979% | -6.1% |  |
| 2021-02-12 | FOLD@2007-05-31 | FOLD | -0.02255 | -32.9% | 0.7415% | 5.7% |  |
| 2021-04-07 | FGEN@2014-11-14 | FGEN | -0.01666 | -43.0% | 0.7167% | 5.5% |  |
| 2021-01-27 | SRNE@2013-10-25 | SRNE | 0.01540 | 46.2% | 0.7109% | 5.4% |  |
| 2020-03-24 | ADS@2004-01-02 | ADS | -0.01981 | 35.4% | -0.7019% | -5.4% |  |
| 2017-04-20 | OCN@2004-01-02 | OCN | -0.01293 | -53.9% | 0.6968% | 5.3% |  |
| 2021-07-19 | CYTK@2004-04-29 | CYTK | 0.01703 | 40.4% | 0.6879% | 5.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: 1268% of the gross P&L (13% of the absolute contributions); top 10 names: 258%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.01% against 0.03%).
- Against the market: long side -2.20% a year (Sharpe -0.72), short side 2.23% (Sharpe 0.71; positive = its names lagged the market); long share -6633%. Raw: long 5.68%, short -5.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3097% | 0.82% | 0.40 | 0.22 |
| mid | 525% | 0.14% | 0.06 | 0.28 |
| high | -3521% | -0.93% | -0.47 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.437% | 1656.6% | 695 |
| ZGNX@2010-11-23 | ZGNX | -0.368% | -1394.9% | 615 |
| LCC@2005-09-27 | AAL | -0.255% | -965.7% | 2516 |
| ZONA@2004-01-02 | RPRX | 0.234% | 887.2% | 674 |
| AKS@2004-01-02 | AKS | -0.218% | -826.4% | 671 |
| CYTK@2004-04-29 | CYTK | 0.218% | 824.4% | 926 |
| LINTA@2006-05-10 | QRTEA | 0.212% | 804.0% | 2084 |
| DW@2004-01-02 | LCII | 0.212% | 801.9% | 2517 |
| FCNCA@2004-01-02 | FCNCA | -0.206% | -778.7% | 295 |
| ZYME@2017-04-28 | ZYME | -0.198% | -750.9% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.01238 | 172.2% | -2.1322% | -808.5% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.01933 | 70.5% | 1.3635% | 517.0% |  |
| 2020-03-24 | JBLU@2004-01-02 | JBLU | -0.02406 | 37.0% | -0.8909% | -337.8% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.01223 | 72.7% | 0.8886% | 336.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01069 | 74.6% | -0.7972% | -302.3% |  |
| 2016-12-29 | CEMP@2012-02-03 | CEMP | 0.01387 | -57.4% | -0.7956% | -301.7% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.01035 | 74.6% | 0.7719% | 292.7% |  |
| 2012-09-19 | QSC@2004-01-02 | QCOR | 0.01476 | -47.8% | -0.7063% | -267.8% |  |
| 2019-12-05 | SAGE@2014-07-18 | SAGE | -0.01177 | -59.7% | 0.7021% | 266.2% |  |
| 2020-03-09 | OKE@2004-01-02 | OKE | 0.01854 | -37.8% | -0.7001% | -265.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.00 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **32,258**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
