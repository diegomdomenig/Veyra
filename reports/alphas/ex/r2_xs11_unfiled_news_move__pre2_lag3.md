# r2_xs11_unfiled_news_move__pre2_lag3

As __pre2 but decided at k+3: no 8-K from k-2 through k+2 (before the deadline), held 10 from k+3.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.82 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.75 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 80% / 37% / 21% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.18 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.56 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 2.24% |
| daily turnover | 7.4% |
| cost-model cost a year | 3.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / 2.91% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.93 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.34 | 0.41 |
| residual Sharpe after momentum and reversal | 0.82 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.83 |
| rank IC x 100 | -0.01 | 0.05 |
| IC t-stat | -0.18 | 1.01 |
| P&L t-stat, gross, unsmoothed | 1.16 | 1.36 |
| Sharpe, gross, best-net half-life | 0.85 | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.69 |
| best-net half-life | 20 | 20 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.85 | **0.82** | -0.10 | 0.11 | 0.02 |
| unsmoothed (h0) | 0.34 | 0.21 | 0.02 | 0.39 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.09 | 0.05 | -0.08 | 0.05 | 0.05 | -0.10 | -0.09 | -0.04 | -0.08 | 0.04 | 0.08 | 0.07 | 0.04 | -0.01 | 0.04 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.34 | -3.25% | 6.12% | 48.6% |
| 2 | 0.24 | 0.71 | 1.76% | 3.27% | 25.9% |
| 5 | 0.37 | 0.77 | 2.19% | 2.09% | 16.6% |
| 10 | 0.45 | 0.79 | 2.14% | 1.41% | 11.2% |
| 20 | 0.56 | 0.85 | 2.24% | 0.93% | 7.4% |
| 40 | 0.41 | 0.68 | 1.39% | 0.64% | 5.1% |
| 60 | 0.40 | 0.65 | 1.29% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.02 | 0.01 | 0.10 | 0.11 | 0.14 | 0.09 | 0.09 | 0.11 | 0.08 | 0.09 | 0.04 | 0.08 | 0.05 | -0.00 | 0.07 | 0.05 | 0.07 | 0.03 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | -0.12 | -0.47 | -0.68 | -1.62 | -0.12 | -0.47 |
| 2013 | -0.30 | -0.24 | -0.68 | -1.71 | -2.66 | -0.24 | -0.68 |
| 2014 | 0.31 | 1.55 | 1.15 | 1.55 | 0.70 | 1.55 | 1.15 |
| 2015 | 0.28 | -0.15 | -0.50 | 0.13 | -0.81 | -0.15 | -0.50 |
| 2016 | -0.03 | 1.95 | 1.70 | 0.60 | 0.00 | 1.95 | 1.70 |
| 2017 | -0.20 | -0.35 | -0.66 | -1.91 | -2.78 | -0.35 | -0.66 |
| 2018 | 0.07 | 2.12 | 1.84 | 0.74 | 0.05 | 2.12 | 1.84 |
| 2019 | -0.03 | 1.07 | 0.83 | 1.39 | 0.75 | 1.07 | 0.83 |
| 2020 | 0.09 | 1.60 | 1.37 | 1.42 | 0.99 | 1.60 | 1.37 |
| 2021 | 0.04 | 0.07 | -0.23 | 0.62 | 0.04 | 0.07 | -0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.85

- Top 1% of name-days: 80% of the gross P&L (37% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 2.86% against 3.42%).
- Against the market: long side 0.51% a year (Sharpe 0.14), short side 2.91% (Sharpe 0.82; positive = its names lagged the market); long share 15%. Raw: long 8.23%, short -4.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.55% | 0.25 | 0.19 |
| mid | 23% | 0.80% | 0.28 | 0.30 |
| high | 61% | 2.07% | 0.86 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | -0.432% | -12.6% | 1255 |
| CRBP@2015-04-16 | CRBP | 0.276% | 8.1% | 732 |
| GERN@2004-01-02 | GERN | 0.275% | 8.0% | 19 |
| PTLA@2013-05-22 | PTLA | -0.259% | -7.6% | 1369 |
| PTCT@2013-06-20 | PTCT | 0.245% | 7.2% | 1547 |
| SWAV@2019-03-07 | SWAV | 0.227% | 6.6% | 367 |
| ARWR@2004-09-03 | ARWR | 0.186% | 5.4% | 1058 |
| AUPH@2014-09-02 | AUPH | 0.177% | 5.2% | 361 |
| ISIS@2004-01-02 | IONS | 0.177% | 5.2% | 2132 |
| RIMM@2004-01-02 | BB | -0.170% | -5.0% | 2306 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.04350 | 51.3% | 2.2308% | 6.5% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.02875 | -62.9% | 1.8089% | 5.3% |  |
| 2020-01-10 | PTLA@2013-05-22 | PTLA | 0.02809 | -40.3% | -1.1330% | -3.3% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.01783 | 63.2% | 1.1277% | 3.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.01109 | 101.1% | 1.1215% | 3.3% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.02580 | 43.1% | 1.1110% | 3.3% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.01170 | 88.3% | 1.0339% | 3.0% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.02313 | -41.8% | -0.9672% | -2.8% |  |
| 2019-08-28 | LCI@2004-01-02 | LCI | -0.02780 | 34.3% | -0.9543% | -2.8% |  |
| 2020-09-23 | ACB@2018-10-23 | ACB | 0.03081 | -29.4% | -0.9051% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: 79% of the gross P&L (14% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 2.62% against 3.10%).
- Against the market: long side 0.05% a year (Sharpe 0.01), short side 2.97% (Sharpe 0.43; positive = its names lagged the market); long share 2%. Raw: long 6.26%, short -3.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 1.82% | 0.38 | 0.16 |
| mid | -34% | -1.06% | -0.18 | 0.26 |
| high | 75% | 2.34% | 0.42 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMO@2004-01-02 | SGMO | 0.519% | 16.7% | 78 |
| MRNA@2018-12-07 | MRNA | -0.493% | -15.9% | 106 |
| PTCT@2013-06-20 | PTCT | -0.487% | -15.7% | 118 |
| ACAD@2004-05-27 | ACAD | 0.436% | 14.1% | 85 |
| TSRO@2012-06-28 | TSRO | 0.401% | 12.9% | 98 |
| MNK@2013-07-01 | MNK | -0.381% | -12.3% | 143 |
| SNCR@2006-06-15 | SNCR | 0.355% | 11.4% | 30 |
| EBIX@2004-01-02 | EBIX | -0.352% | -11.3% | 86 |
| ALXN@2004-01-02 | ALXN | 0.351% | 11.3% | 166 |
| SSYS@2004-01-02 | SSYS | -0.346% | -11.1% | 119 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.04205 | -89.9% | 3.7794% | 12.2% | yes |
| 2020-02-10 | ENR@2004-01-02 | EPC | -0.12019 | 27.5% | -3.3083% | -10.7% |  |
| 2019-08-09 | NKTR@2004-01-02 | NKTR | -0.10657 | -29.3% | 3.1175% | 10.1% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.04779 | -59.5% | -2.8444% | -9.2% |  |
| 2018-11-16 | TSRO@2012-06-28 | TSRO | 0.08727 | 31.5% | 2.7471% | 8.9% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.06081 | 43.1% | 2.6190% | 8.4% |  |
| 2014-05-13 | RDEN@2004-01-02 | RDEN | -0.11182 | -22.8% | 2.5516% | 8.2% |  |
| 2016-11-02 | XENT@2014-07-24 | XENT | -0.05867 | -43.2% | 2.5342% | 8.2% |  |
| 2021-07-02 | ARWR@2004-09-03 | ARWR | 0.09834 | -25.7% | -2.5267% | -8.2% |  |
| 2018-01-04 | INSY@2013-05-02 | INSY | -0.09265 | -26.3% | 2.4375% | 7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.10 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **17,446**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
