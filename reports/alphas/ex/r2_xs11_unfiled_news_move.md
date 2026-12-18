# r2_xs11_unfiled_news_move

Part (ii): a non-LIST hard-channel (CORP) article on session k, |z[k]| >= 1.5, not an earnings day, and no 8-K accepted from k through the fourth session after k: -z[k] held 10 sessions from k+5 (catalogue).

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.78 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.78 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 99% / 47% / 1% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.87 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0083 / 2.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.31 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | -1.58 |
| annual return, net of 5 bps | 2.63% |
| daily turnover | 25.3% |
| cost-model cost a year | 17.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.06% / 3.98% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.37.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.68 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.71 | 0.68 |
| residual Sharpe after momentum and reversal | 0.78 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.67 |
| rank IC x 100 | 0.09 | 0.06 |
| IC t-stat | 1.87 | 1.22 |
| P&L t-stat, gross, unsmoothed | 2.31 | 2.15 |
| Sharpe, gross, best-net half-life | 0.80 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.37 |
| best-net half-life | 2 | 60 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.80 | **0.78** | -0.06 | 0.09 | 0.00 |
| unsmoothed (h0) | 0.71 | 0.69 | -0.04 | 0.11 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.04 | 0.05 | -0.04 | 0.03 | 0.04 | -0.03 | -0.04 | -0.03 | -0.03 | 0.07 | 0.04 | 0.03 | 0.01 | 0.02 | 0.02 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.71 | 0.21% | 5.99% | 47.6% |
| 2 | 0.35 | 0.80 | 2.63% | 3.18% | 25.3% |
| 5 | 0.25 | 0.63 | 1.57% | 2.09% | 16.6% |
| 10 | 0.25 | 0.57 | 1.24% | 1.38% | 10.9% |
| 20 | 0.26 | 0.54 | 1.06% | 0.91% | 7.3% |
| 40 | 0.10 | 0.36 | 0.34% | 0.63% | 5.0% |
| 60 | 0.09 | 0.34 | 0.30% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.10 | 0.09 | 0.07 | 0.03 | 0.09 | 0.10 | 0.07 | 0.08 | 0.06 | 0.08 | 0.11 | 0.08 | 0.06 | 0.09 | 0.08 | 0.05 | 0.05 | 0.07 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -0.34 | -0.96 | -0.65 | -1.56 | -0.34 | -0.96 |
| 2013 | -0.10 | -0.87 | -1.55 | -1.36 | -2.36 | -0.87 | -1.55 |
| 2014 | 0.52 | 1.46 | 0.85 | 2.53 | 1.63 | 1.46 | 0.85 |
| 2015 | 0.20 | 0.56 | 0.01 | 1.08 | 0.27 | 0.56 | 0.01 |
| 2016 | 0.21 | 1.75 | 1.32 | 0.97 | 0.40 | 1.75 | 1.32 |
| 2017 | -0.18 | -0.20 | -0.72 | -1.06 | -1.90 | -0.20 | -0.72 |
| 2018 | 0.18 | 0.45 | 0.08 | 0.52 | -0.11 | 0.45 | 0.08 |
| 2019 | 0.13 | 2.01 | 1.67 | 1.44 | 0.88 | 2.01 | 1.67 |
| 2020 | 0.07 | 1.88 | 1.57 | 1.97 | 1.56 | 1.88 | 1.57 |
| 2021 | -0.03 | 0.39 | -0.03 | 0.96 | 0.33 | 0.39 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.80

- Top 1% of name-days: 99% of the gross P&L (47% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 5.68% against 6.04%).
- Against the market: long side 2.06% a year (Sharpe 0.33), short side 3.98% (Sharpe 0.71; positive = its names lagged the market); long share 34%. Raw: long 7.93%, short -1.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 2.71% | 0.67 | 0.16 |
| mid | -11% | -0.66% | -0.14 | 0.27 |
| high | 66% | 4.00% | 0.82 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSRO@2012-06-28 |  | 0.459% | 7.6% | 841 |
| ALNY@2004-05-28 | ALNY | 0.417% | 6.9% | 1877 |
| PTLA@2013-05-22 | PTLA | -0.408% | -6.8% | 750 |
| RIMM@2004-01-02 | BB | -0.386% | -6.4% | 1771 |
| MNK@2013-07-01 | MNK | -0.369% | -6.1% | 1075 |
| SNCR@2006-06-15 | SNCR | 0.356% | 5.9% | 598 |
| CLVS@2011-11-16 | CLVS | -0.328% | -5.4% | 1132 |
| SSRI@2004-01-02 | SSRM | 0.314% | 5.2% | 470 |
| SGMO@2004-01-02 | SGMO | 0.310% | 5.1% | 884 |
| RTN@2004-01-02 |  | -0.294% | -4.9% | 1561 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-12-03 | TSRO@2012-06-28 | TSRO | 0.06828 | 58.5% | 3.9926% | 6.6% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.09058 | -41.8% | -3.7874% | -6.3% |  |
| 2018-03-20 | ARNA@2004-01-02 | ARNA | -0.08171 | 28.7% | -2.3437% | -3.9% |  |
| 2017-10-06 | SNCR@2006-06-15 | SNCR | 0.07056 | 32.0% | 2.2577% | 3.7% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.05222 | 43.1% | 2.2489% | 3.7% |  |
| 2017-02-21 | MNTA@2004-06-22 | MNTA | -0.13752 | -15.5% | 2.1352% | 3.5% |  |
| 2021-05-10 | DVAX@2004-02-19 | DVAX | 0.10826 | -19.5% | -2.1078% | -3.5% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.04065 | 51.3% | 2.0846% | 3.5% |  |
| 2019-08-01 | FIVN@2014-04-04 | FIVN | 0.11704 | 16.6% | 1.9463% | 3.2% |  |
| 2021-04-30 | ARDX@2014-06-19 | ARDX | -0.14556 | -13.3% | 1.9339% | 3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.71

- Top 1% of name-days: 58% of the gross P&L (14% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 6.20% against 6.42%).
- Against the market: long side 2.38% a year (Sharpe 0.34), short side 4.02% (Sharpe 0.60; positive = its names lagged the market); long share 37%. Raw: long 7.79%, short -1.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 2.90% | 0.62 | 0.15 |
| mid | -17% | -1.09% | -0.19 | 0.25 |
| high | 72% | 4.62% | 0.80 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSRO@2012-06-28 | TSRO | 0.545% | 8.5% | 83 |
| ALNY@2004-05-28 | ALNY | 0.540% | 8.4% | 253 |
| MNK@2013-07-01 | MNK | -0.501% | -7.8% | 122 |
| AVII@2004-01-02 | SRPT | -0.500% | -7.8% | 86 |
| SNCR@2006-06-15 | SNCR | 0.476% | 7.4% | 40 |
| SGMO@2004-01-02 | SGMO | 0.427% | 6.7% | 59 |
| PTCT@2013-06-20 | PTCT | -0.401% | -6.2% | 96 |
| ADXS@2013-10-17 | ADXS | 0.398% | 6.2% | 65 |
| ISIS@2004-01-02 | IONS | 0.373% | 5.8% | 133 |
| RIMM@2004-01-02 | BB | -0.367% | -5.7% | 288 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.10841 | -41.8% | -4.5332% | -7.1% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | 0.07069 | 58.5% | 4.1334% | 6.4% |  |
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.14539 | 26.3% | -3.8216% | -6.0% |  |
| 2019-08-09 | NKTR@2004-01-02 | NKTR | -0.12886 | -29.3% | 3.7695% | 5.9% |  |
| 2020-12-10 | TGTX@2013-05-30 | TGTX | 0.07266 | 40.9% | 2.9683% | 4.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.02816 | 103.9% | -2.9249% | -4.6% |  |
| 2018-03-20 | ARNA@2004-01-02 | ARNA | -0.09915 | 28.7% | -2.8439% | -4.4% |  |
| 2017-02-21 | MNTA@2004-06-22 | MNTA | -0.16731 | -15.5% | 2.5976% | 4.0% |  |
| 2016-11-03 | PTCT@2013-06-20 | PTCT | 0.07706 | -33.0% | -2.5398% | -4.0% |  |
| 2016-11-02 | XENT@2014-07-24 | XENT | -0.05797 | -43.2% | 2.5043% | 3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.03 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **16,368**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
