# r2_fq83_knn_peer_value_gap__ctrl_y

Control: minus ln(EV / gross profit), plain value with no peer adjustment.

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.11** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.11 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 207% / 12% / -205% |
| rank IC (1 session ahead), mean | -0.0043 |
| IC information ratio, annualised | -0.74 |
| IC t-stat (Newey-West, 10 lags) | -2.12 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0043 / -2.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.33 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.52% / -1.09% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.11 | 0.18 |
| residual Sharpe after momentum and reversal | 0.46 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.16 |
| rank IC x 100 | -0.43 | -0.57 |
| IC t-stat | -2.12 | -2.35 |
| P&L t-stat, gross, unsmoothed | 0.33 | 0.56 |
| Sharpe, gross, best-net half-life | 0.11 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.04 |
| best-net half-life | 0 | 0 |
| style R² | 0.73 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.11 | **0.46** | -0.58 | 0.04 | 0.47 |
| unsmoothed (h0) | 0.11 | 0.46 | -0.58 | 0.04 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.07 | -0.39 | -0.06 | 0.10 | -0.10 | -0.66 | -0.02 | -0.51 | -0.01 | 0.41 | 0.42 | 0.50 | 0.40 | -0.38 | 0.73 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.11 | -0.31% | 0.49% | 3.9% |
| 2 | -0.12 | 0.03 | -0.46% | 0.34% | 2.7% |
| 5 | -0.16 | -0.02 | -0.62% | 0.31% | 2.5% |
| 10 | -0.19 | -0.05 | -0.74% | 0.30% | 2.4% |
| 20 | -0.21 | -0.06 | -0.78% | 0.29% | 2.3% |
| 40 | -0.23 | -0.08 | -0.83% | 0.29% | 2.3% |
| 60 | -0.24 | -0.09 | -0.86% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.43 | -0.45 | -0.46 | -0.48 | -0.49 | -0.49 | -0.50 | -0.50 | -0.52 | -0.51 | -0.51 | -0.52 | -0.53 | -0.54 | -0.54 | -0.54 | -0.55 | -0.55 | -0.55 | -0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.93 | 0.60 | 0.93 | 0.60 | 0.93 | 0.60 |
| 2013 | 0.41 | 1.09 | 0.74 | 1.09 | 0.74 | 1.09 | 0.74 |
| 2014 | 0.54 | 1.33 | 1.01 | 1.33 | 1.01 | 1.33 | 1.01 |
| 2015 | -0.98 | -0.36 | -0.61 | -0.36 | -0.61 | -0.36 | -0.61 |
| 2016 | 0.75 | 2.27 | 2.00 | 2.27 | 2.00 | 2.27 | 2.00 |
| 2017 | -0.98 | -1.36 | -1.61 | -1.36 | -1.61 | -1.36 | -1.61 |
| 2018 | -1.27 | -1.22 | -1.43 | -1.22 | -1.43 | -1.22 | -1.43 |
| 2019 | -1.21 | 0.00 | -0.18 | 0.00 | -0.18 | 0.00 | -0.18 |
| 2020 | -1.95 | -1.34 | -1.47 | -1.34 | -1.47 | -1.34 | -1.47 |
| 2021 | 0.35 | 1.59 | 1.46 | 1.59 | 1.46 | 1.59 | 1.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.11

- Top 1% of name-days: 207% of the gross P&L (12% of the absolute contributions); top 10 names: -205%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.41% against 0.42%).
- Against the market: long side 1.52% a year (Sharpe 0.89), short side -1.09% (Sharpe -0.36; positive = its names lagged the market); long share 353%. Raw: long 9.40%, short -8.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 310% | 1.32% | 1.04 | 0.33 |
| mid | -57% | -0.24% | -0.13 | 0.34 |
| high | -153% | -0.65% | -0.36 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.154% | -36.2% | 565 |
| CVNA@2017-04-28 | CVNA | -0.100% | -23.5% | 903 |
| ENPH@2012-03-30 | ENPH | -0.084% | -19.7% | 989 |
| DPZ@2004-07-13 | DPZ | -0.083% | -19.6% | 2477 |
| TSLA@2010-06-29 | TSLA | -0.078% | -18.4% | 2478 |
| EXAS@2004-01-02 | EXAS | -0.075% | -17.7% | 1882 |
| DXCM@2005-04-14 | DXCM | -0.075% | -17.7% | 2479 |
| WING@2015-06-12 | WING | -0.075% | -17.6% | 1407 |
| UBNT@2011-10-14 | UI | -0.074% | -17.5% | 2307 |
| TWP@2004-01-02 | TREX | -0.074% | -17.3% | 2471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00362 | 151.2% | -0.5469% | -12.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00238 | 172.2% | -0.4093% | -9.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00240 | 99.8% | -0.2392% | -5.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00244 | 87.7% | 0.2142% | 5.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00210 | 97.6% | -0.2046% | -4.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00116 | 170.8% | -0.1982% | -4.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00209 | 92.5% | 0.1933% | 4.6% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00251 | -73.9% | 0.1853% | 4.4% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.00444 | 38.4% | -0.1707% | -4.0% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | -0.00230 | -73.5% | 0.1690% | 4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.46 | -0.86 |

## Trials

Trials in this window, every evaluation counted: **80,628**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
