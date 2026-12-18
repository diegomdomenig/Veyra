# r2_fq2_cbop_true__acc_noacq

__acc among firms without acquisitions in the year (names outside at 0).

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.18 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 205% / 12% / 82% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.29 |
| IC t-stat (Newey-West, 10 lags) | -0.92 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.69 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / -0.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.24 | 0.28 |
| residual Sharpe after momentum and reversal | 0.34 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.26 |
| rank IC x 100 | -0.05 | -0.02 |
| IC t-stat | -0.92 | -0.31 |
| P&L t-stat, gross, unsmoothed | 0.69 | 0.82 |
| Sharpe, gross, best-net half-life | 0.24 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.11 |
| best-net half-life | 0 | 0 |
| style R² | 0.15 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.24 | **0.34** | -0.06 | -0.02 | 0.03 |
| unsmoothed (h0) | 0.24 | 0.34 | -0.06 | -0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.07 | -0.04 | -0.03 | -0.03 | -0.06 | -0.15 | 0.08 | -0.28 | -0.03 | 0.16 | 0.16 | 0.03 | 0.12 | -0.27 | 0.15 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.24 | -0.33% | 0.47% | 3.8% |
| 2 | -0.26 | 0.14 | -0.43% | 0.41% | 3.2% |
| 5 | -0.33 | 0.05 | -0.54% | 0.38% | 3.0% |
| 10 | -0.39 | -0.02 | -0.65% | 0.36% | 2.9% |
| 20 | -0.44 | -0.09 | -0.73% | 0.34% | 2.7% |
| 40 | -0.45 | -0.12 | -0.77% | 0.31% | 2.5% |
| 60 | -0.42 | -0.10 | -0.72% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.07 | -0.08 | -0.08 | -0.08 | -0.08 | -0.08 | -0.09 | -0.09 | -0.09 | -0.10 | -0.09 | -0.10 | -0.10 | -0.10 | -0.09 | -0.09 | -0.09 | -0.10 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 2.46 | 1.94 | 2.46 | 1.94 | 2.46 | 1.94 |
| 2013 | 0.09 | 0.38 | -0.15 | 0.38 | -0.15 | 0.38 | -0.15 |
| 2014 | -0.01 | -0.04 | -0.53 | -0.04 | -0.53 | -0.04 | -0.53 |
| 2015 | -0.04 | 0.17 | -0.30 | 0.17 | -0.30 | 0.17 | -0.30 |
| 2016 | 0.06 | 1.74 | 1.33 | 1.74 | 1.33 | 1.74 | 1.33 |
| 2017 | 0.09 | 0.29 | -0.19 | 0.29 | -0.19 | 0.29 | -0.19 |
| 2018 | -0.05 | -0.74 | -1.17 | -0.74 | -1.17 | -0.74 | -1.17 |
| 2019 | -0.31 | 0.16 | -0.30 | 0.16 | -0.30 | 0.16 | -0.30 |
| 2020 | -0.46 | -2.12 | -2.52 | -2.12 | -2.52 | -2.12 | -2.52 |
| 2021 | 0.00 | 0.79 | 0.45 | 0.79 | 0.45 | 0.79 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.24

- Top 1% of name-days: 205% of the gross P&L (12% of the absolute contributions); top 10 names: 82%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.28% against 0.39%).
- Against the market: long side 0.47% a year (Sharpe 0.26), short side -0.07% (Sharpe -0.04; positive = its names lagged the market); long share 117%. Raw: long 8.33%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | -0.08% | -0.07 | 0.36 |
| mid | 134% | 0.52% | 0.51 | 0.33 |
| high | -14% | -0.05% | -0.07 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.068% | 17.4% | 2406 |
| TSRO@2012-06-28 |  | 0.064% | 16.5% | 1407 |
| PBYI@2012-10-19 | PBYI | 0.060% | 15.4% | 1951 |
| W@2014-10-02 | W | 0.054% | 13.9% | 1543 |
| LRCX@2004-01-02 | LRCX | -0.050% | -12.8% | 2390 |
| TTD@2016-09-21 | TTD | -0.047% | -12.1% | 1020 |
| NTLA@2016-05-06 | NTLA | 0.045% | 11.7% | 1048 |
| ESI@2004-01-02 | ESI | 0.042% | 10.7% | 658 |
| CTRN@2005-05-18 | CTRN | 0.041% | 10.6% | 2447 |
| ARRY@2004-01-02 |  | 0.041% | 10.6% | 1023 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00186 | 295.4% | 0.5507% | 14.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00190 | 199.7% | 0.3786% | 9.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00206 | 151.2% | 0.3120% | 8.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00093 | 230.9% | -0.2155% | -5.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00148 | 145.0% | -0.2142% | -5.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00164 | 130.4% | -0.2133% | -5.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00220 | -92.8% | -0.2045% | -5.3% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00153 | 120.1% | 0.1843% | 4.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00105 | 170.8% | -0.1796% | -4.6% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00186 | 92.8% | 0.1722% | 4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.14 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **5,952**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
