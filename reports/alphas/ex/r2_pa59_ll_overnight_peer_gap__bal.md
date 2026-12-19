# r2_pa59_ll_overnight_peer_gap__bal

PA59 (ON-t) with the two legs at equal weight: robust z of the peer term (b x peers' overnight residual / sd) plus robust z of minus the own overnight residual / sd.

Family PX-A, catalogue idea PA59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.08** |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.05 / 1.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.13 / 1.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 13% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.56 |
| IC t-stat (Newey-West, 10 lags) | 4.60 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 4.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.54 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | -14.26 |
| Sharpe, net, traded one session later | -1.80 |
| Sharpe, net of the cost model ($100M) | -3.75 |
| annual return, net of 5 bps | -2.16% |
| daily turnover | 13.9% |
| cost-model cost a year | 4.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.48% / 0.32% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 0.92 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.08 | 0.92 |
| residual Sharpe after momentum and reversal | 1.05 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 1.13 | 0.98 |
| rank IC x 100 | 0.26 | 0.24 |
| IC t-stat | 4.60 | 4.05 |
| P&L t-stat, gross, unsmoothed | 3.54 | 3.09 |
| Sharpe, gross, best-net half-life | -0.11 | -0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.58 | -1.69 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.08 | **1.05** | 0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 1.08 | 1.05 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.13 | -0.06 | 0.01 | -0.00 | -0.15 | -0.01 | 0.09 | -0.09 | -0.02 | -0.03 | -0.02 | 0.05 | 0.09 | -0.03 | 0.07 | -1.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -14.26 | 1.08 | -15.47% | 16.39% | 130.1% |
| 2 | -8.14 | 0.31 | -9.47% | 9.58% | 76.1% |
| 5 | -5.78 | -0.17 | -6.76% | 6.31% | 50.1% |
| 10 | -4.25 | -0.32 | -5.06% | 4.43% | 35.1% |
| 20 | -2.93 | -0.28 | -3.65% | 3.06% | 24.3% |
| 40 | -1.99 | -0.20 | -2.64% | 2.13% | 16.9% |
| 60 | -1.58 | -0.11 | -2.16% | 1.75% | 13.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.01 | -0.11 | 0.04 | -0.02 | -0.03 | -0.04 | -0.03 | -0.05 | -0.04 | -0.11 | 0.02 | -0.01 | -0.12 | -0.04 | -0.06 | -0.01 | -0.02 | -0.10 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | -0.29 | -18.91 | -0.29 | -18.91 | 0.55 | -1.17 |
| 2013 | 0.35 | 1.27 | -18.24 | 1.27 | -18.24 | 0.77 | -1.25 |
| 2014 | 0.28 | 0.24 | -16.29 | 0.24 | -16.29 | -1.19 | -2.92 |
| 2015 | 0.28 | 0.10 | -14.96 | 0.10 | -14.96 | 0.30 | -1.13 |
| 2016 | 0.15 | 1.38 | -14.85 | 1.38 | -14.85 | 0.02 | -1.64 |
| 2017 | 0.51 | 3.17 | -13.96 | 3.17 | -13.96 | 0.42 | -1.31 |
| 2018 | 0.16 | 1.04 | -15.71 | 1.04 | -15.71 | 0.92 | -0.67 |
| 2019 | 0.52 | 2.52 | -13.93 | 2.52 | -13.93 | 0.77 | -0.91 |
| 2020 | 0.53 | 1.74 | -8.82 | 1.74 | -8.82 | -0.67 | -1.63 |
| 2021 | -0.13 | -0.28 | -14.14 | -0.28 | -14.14 | -2.01 | -3.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.08

- Top 1% of name-days: 13% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 1.18% against 1.17%).
- Against the market: long side 0.42% a year (Sharpe 0.57), short side 0.75% (Sharpe 1.04; positive = its names lagged the market); long share 36%. Raw: long 8.30%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.32% | 0.42 | 0.31 |
| mid | 34% | 0.40% | 0.55 | 0.33 |
| high | 38% | 0.45% | 0.64 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.039% | 3.4% | 542 |
| FD@2004-01-02 | M | 0.033% | 2.8% | 2492 |
| BWS@2004-01-02 | CAL | 0.028% | 2.4% | 2517 |
| KRA@2009-12-17 | KRA | 0.026% | 2.2% | 2517 |
| EXPR@2010-05-13 | EXPR | -0.025% | -2.1% | 1822 |
| OMER@2009-10-08 | OMER | -0.024% | -2.1% | 1614 |
| STMP@2004-01-02 | STMP | 0.024% | 2.0% | 2324 |
| COUP@2016-10-06 | COUP | -0.023% | -2.0% | 942 |
| PBYI@2012-10-19 | PBYI | -0.023% | -2.0% | 1824 |
| TDSC@2004-01-02 | DDD | -0.023% | -2.0% | 2430 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00120 | 172.2% | 0.2060% | 1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00069 | 230.9% | -0.1600% | -1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00102 | 146.0% | -0.1491% | -1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00089 | 168.1% | 0.1491% | 1.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00117 | 124.5% | 0.1454% | 1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00071 | 170.8% | -0.1219% | -1.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00102 | 119.6% | 0.1217% | 1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00059 | 193.5% | -0.1143% | -1.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00095 | 114.4% | 0.1088% | 0.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00102 | 106.0% | -0.1086% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.22 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **88,566**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
