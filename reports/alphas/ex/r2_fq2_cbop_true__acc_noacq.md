# r2_fq2_cbop_true__acc_noacq

__acc among firms without acquisitions in the year (names outside at 0).

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.17 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 215% / 12% / 64% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.30 |
| IC t-stat (Newey-West, 10 lags) | -0.94 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.66 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / -0.10% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.23 | 0.28 |
| residual Sharpe after momentum and reversal | 0.34 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.25 |
| rank IC x 100 | -0.05 | -0.02 |
| IC t-stat | -0.94 | -0.28 |
| P&L t-stat, gross, unsmoothed | 0.66 | 0.80 |
| Sharpe, gross, best-net half-life | 0.23 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.11 |
| best-net half-life | 0 | 0 |
| style R² | 0.16 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.23 | **0.34** | -0.06 | -0.03 | 0.03 |
| unsmoothed (h0) | 0.23 | 0.34 | -0.06 | -0.03 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.07 | -0.04 | -0.03 | -0.04 | -0.06 | -0.15 | 0.08 | -0.28 | -0.03 | 0.16 | 0.16 | 0.03 | 0.11 | -0.27 | 0.16 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.23 | -0.35% | 0.47% | 3.8% |
| 2 | -0.27 | 0.12 | -0.45% | 0.41% | 3.2% |
| 5 | -0.34 | 0.04 | -0.57% | 0.38% | 3.0% |
| 10 | -0.41 | -0.04 | -0.68% | 0.36% | 2.9% |
| 20 | -0.46 | -0.11 | -0.77% | 0.34% | 2.7% |
| 40 | -0.48 | -0.15 | -0.81% | 0.31% | 2.5% |
| 60 | -0.44 | -0.12 | -0.77% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.07 | -0.08 | -0.08 | -0.08 | -0.08 | -0.08 | -0.09 | -0.09 | -0.10 | -0.10 | -0.10 | -0.10 | -0.10 | -0.10 | -0.09 | -0.09 | -0.09 | -0.10 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 2.45 | 1.93 | 2.45 | 1.93 | 2.45 | 1.93 |
| 2013 | 0.10 | 0.37 | -0.17 | 0.37 | -0.17 | 0.37 | -0.17 |
| 2014 | -0.01 | -0.04 | -0.53 | -0.04 | -0.53 | -0.04 | -0.53 |
| 2015 | -0.04 | 0.17 | -0.30 | 0.17 | -0.30 | 0.17 | -0.30 |
| 2016 | 0.06 | 1.74 | 1.33 | 1.74 | 1.33 | 1.74 | 1.33 |
| 2017 | 0.10 | 0.33 | -0.16 | 0.33 | -0.16 | 0.33 | -0.16 |
| 2018 | -0.05 | -0.77 | -1.20 | -0.77 | -1.20 | -0.77 | -1.20 |
| 2019 | -0.32 | 0.08 | -0.38 | 0.08 | -0.38 | 0.08 | -0.38 |
| 2020 | -0.46 | -2.10 | -2.50 | -2.10 | -2.50 | -2.10 | -2.50 |
| 2021 | 0.00 | 0.79 | 0.44 | 0.79 | 0.44 | 0.79 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.23

- Top 1% of name-days: 215% of the gross P&L (12% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.26% against 0.37%).
- Against the market: long side 0.48% a year (Sharpe 0.26), short side -0.10% (Sharpe -0.05; positive = its names lagged the market); long share 125%. Raw: long 8.34%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | -0.09% | -0.09 | 0.36 |
| mid | 141% | 0.53% | 0.51 | 0.33 |
| high | -16% | -0.06% | -0.07 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.068% | 18.2% | 2406 |
| TSRO@2012-06-28 |  | 0.064% | 17.1% | 1407 |
| PBYI@2012-10-19 | PBYI | 0.060% | 16.1% | 1951 |
| W@2014-10-02 | W | 0.054% | 14.5% | 1543 |
| LRCX@2004-01-02 | LRCX | -0.050% | -13.2% | 2390 |
| TTD@2016-09-21 | TTD | -0.047% | -12.5% | 1020 |
| NTLA@2016-05-06 | NTLA | 0.046% | 12.2% | 1048 |
| ESI@2004-01-02 | ESI | 0.042% | 11.1% | 658 |
| ARRY@2004-01-02 |  | 0.041% | 11.1% | 1023 |
| FLGT@2016-09-29 | FLGT | -0.041% | -11.0% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00186 | 295.4% | 0.5507% | 14.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00190 | 199.7% | 0.3786% | 10.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00206 | 151.2% | 0.3116% | 8.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00147 | 145.0% | -0.2135% | -5.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00162 | 130.4% | -0.2117% | -5.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00091 | 230.9% | -0.2101% | -5.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00220 | -92.8% | -0.2045% | -5.5% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00152 | 120.1% | 0.1823% | 4.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00105 | 170.8% | -0.1796% | -4.8% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00186 | 92.8% | 0.1722% | 4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.15 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **53,230**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
