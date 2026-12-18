# r2_ma21_release_morning_gap__rev21_ctrl

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: control: minus the 21-session log return through t-1 (1-month reversal) on these release days, hold 1.

Family MA, catalogue idea MA21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.43 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.68 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 13% / -1% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.19 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.23 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 11.2% |
| cost-model cost a year | 4.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / 0.92% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.56 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.07 | -0.18 |
| residual Sharpe after momentum and reversal | 0.43 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.56 |
| rank IC x 100 | -0.07 | -0.33 |
| IC t-stat | -0.19 | -0.70 |
| P&L t-stat, gross, unsmoothed | 0.23 | -0.60 |
| Sharpe, gross, best-net half-life | 0.63 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.25 |
| best-net half-life | 5 | 5 |
| style R² | 0.42 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.66 | **0.43** | -0.14 | 0.36 | 0.30 |
| unsmoothed (h0) | 0.07 | -0.13 | -0.05 | 0.14 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.32 | 0.02 | -0.11 | 0.05 | 0.23 | -0.36 | -0.38 | -0.07 | -0.32 | 0.18 | 0.26 | 0.17 | 0.18 | -0.07 | 0.42 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.22 | 0.07 | -3.70% | 3.77% | 29.9% |
| 2 | -0.20 | 0.66 | -0.56% | 2.20% | 17.4% |
| 5 | 0.16 | 0.63 | 0.54% | 1.41% | 11.2% |
| 10 | -0.25 | -0.03 | -1.11% | 0.72% | 5.7% |
| 20 | -0.42 | -0.24 | -2.04% | 0.62% | 4.9% |
| 40 | -0.57 | -0.41 | -2.81% | 0.56% | 4.5% |
| 60 | -0.66 | -0.50 | -3.21% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | 0.17 | -0.23 | 0.38 | -0.07 | -0.37 | -0.33 | 0.07 | -0.36 | -0.25 | 0.07 | -0.59 | -0.10 | -0.11 | -0.09 | 0.36 | 0.02 | 0.36 | -0.38 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.14 | 2.25 | 0.89 | 1.41 | -2.13 | 2.43 | 1.66 |
| 2013 | -0.77 | -0.63 | -2.38 | -1.21 | -5.46 | -0.63 | -1.47 |
| 2014 | -0.21 | -0.37 | -1.44 | -0.30 | -3.50 | -0.98 | -1.51 |
| 2015 | -1.09 | -0.54 | -1.61 | -0.35 | -3.21 | -0.82 | -1.26 |
| 2016 | 0.35 | 2.44 | 1.36 | 0.43 | -2.21 | 2.32 | 1.81 |
| 2017 | -0.23 | 0.44 | -0.90 | -0.15 | -4.17 | 0.18 | -0.60 |
| 2018 | 0.91 | 0.44 | -0.74 | 1.13 | -2.88 | -0.05 | -0.79 |
| 2019 | 0.78 | 1.73 | 0.62 | 1.20 | -1.93 | 1.12 | 0.37 |
| 2020 | -0.28 | 0.47 | 0.01 | -0.16 | -1.31 | 1.12 | 0.86 |
| 2021 | -1.26 | 1.14 | 0.48 | -0.44 | -2.51 | 1.32 | 0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.66

- Top 1% of name-days: 47% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.83% against 1.80%).
- Against the market: long side 1.07% a year (Sharpe 0.68), short side 0.73% (Sharpe 0.50; positive = its names lagged the market); long share 60%. Raw: long 5.07%, short -3.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.24% | 0.25 | 0.22 |
| mid | 43% | 0.78% | 0.71 | 0.22 |
| high | 44% | 0.78% | 0.60 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.043% | 2.4% | 1310 |
| PTCT@2013-06-20 | PTCT | 0.039% | 2.2% | 1150 |
| BOOT@2014-10-30 | BOOT | -0.027% | -1.5% | 911 |
| TDSC@2004-01-02 | DDD | -0.027% | -1.5% | 1534 |
| INGN@2014-02-14 | INGN | -0.025% | -1.4% | 1007 |
| SN@2011-12-14 | SN | -0.024% | -1.4% | 709 |
| MNK@2013-07-01 | MNK | -0.024% | -1.3% | 839 |
| SGMO@2004-01-02 | SGMO | 0.024% | 1.3% | 1209 |
| AXSM@2015-11-19 | AXSM | -0.024% | -1.3% | 447 |
| ITMN@2004-01-02 | ITMN | 0.024% | 1.3% | 427 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00100 | 295.4% | -0.2952% | -1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00114 | 170.8% | 0.1939% | 1.1% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00218 | 78.6% | -0.1716% | -1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00130 | 130.4% | 0.1701% | 0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00137 | 119.6% | 0.1635% | 0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00125 | 130.0% | 0.1622% | 0.9% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00264 | 55.7% | -0.1470% | -0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00100 | 140.1% | 0.1403% | 0.8% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00176 | -68.8% | 0.1209% | 0.7% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00150 | -75.9% | 0.1135% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: 49% of the gross P&L (13% of the absolute contributions); top 10 names: -51%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.17% against 0.12%).
- Against the market: long side 0.14% a year (Sharpe 0.16), short side -0.02% (Sharpe -0.02; positive = its names lagged the market); long share 115%. Raw: long 1.15%, short -1.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -34% | -0.04% | -0.08 | 0.07 |
| mid | 128% | 0.16% | 0.25 | 0.06 |
| high | 5% | 0.01% | 0.01 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.027% | 22.2% | 391 |
| PBYI@2012-10-19 | PBYI | -0.022% | -18.1% | 373 |
| STRP@2013-08-01 | STRP | -0.017% | -14.0% | 96 |
| AG@2010-12-15 | AG | -0.016% | -13.5% | 429 |
| AMC@2013-12-18 | AMC | -0.016% | -13.4% | 279 |
| SA@2004-04-20 | SA | -0.016% | -13.2% | 457 |
| MEOH@2004-01-02 | MEOH | -0.015% | -12.1% | 479 |
| SOLR@2008-07-24 |  | -0.015% | -12.1% | 96 |
| PTCT@2013-06-20 | PTCT | 0.014% | 11.9% | 343 |
| INHX@2004-06-04 |  | 0.014% | 11.7% | 7 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00081 | 295.4% | -0.2396% | -19.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00137 | 119.6% | 0.1635% | 13.5% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00277 | 55.7% | -0.1541% | -12.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00100 | 140.1% | 0.1403% | 11.6% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00150 | -75.9% | 0.1135% | 9.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00067 | 151.2% | -0.1007% | -8.3% |  |
| 2020-03-18 | EXTN@2015-11-04 | EXTN | -0.00418 | -23.8% | 0.0994% | 8.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00104 | 95.1% | -0.0990% | -8.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00088 | 110.5% | 0.0973% | 8.0% |  |
| 2021-03-08 | GME@2004-01-02 | GME | -0.00216 | 41.2% | -0.0888% | -7.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.03 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **42,044**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
