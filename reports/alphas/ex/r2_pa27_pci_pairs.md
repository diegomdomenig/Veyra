# r2_pa27_pci_pairs

Minus the mean signed z of the Kalman-filtered AR(1) state M^ (/ its in-window sd) of the stock's 5 best same-sic2 pairs by R2_MR (random walk + AR(1) spread, Whittle ML fit every 21 sessions on 252, R2_MR >= 0.5, half-life 2-20); bars to t-1.

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.08 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 89% / 11% / 10% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.57 |
| IC t-stat (Newey-West, 10 lags) | -1.58 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0019 / -1.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.25 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.72 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / -0.46% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.81 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.81 | 0.81 |
| residual Sharpe after momentum and reversal | 1.08 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.78 |
| rank IC x 100 | -0.19 | -0.24 |
| IC t-stat | -1.58 | -1.69 |
| P&L t-stat, gross, unsmoothed | 2.25 | 2.34 |
| Sharpe, gross, best-net half-life | 0.29 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.21 |
| best-net half-life | 40 | 40 |
| style R² | 0.73 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.81 | **1.08** | -0.32 | 0.28 | 0.60 |
| unsmoothed (h0) | 0.81 | 1.08 | -0.32 | 0.28 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.19 | -0.15 | -0.02 | 0.03 | 0.06 | -0.80 | -0.01 | -0.34 | -0.24 | 0.32 | 0.34 | 0.23 | 0.26 | -0.28 | 0.73 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | 0.81 | -1.67% | 3.28% | 26.0% |
| 2 | -0.15 | 0.63 | -0.36% | 1.58% | 12.5% |
| 5 | -0.12 | 0.47 | -0.28% | 1.13% | 9.0% |
| 10 | -0.08 | 0.38 | -0.20% | 0.89% | 7.0% |
| 20 | -0.03 | 0.32 | -0.08% | 0.66% | 5.2% |
| 40 | 0.01 | 0.29 | 0.04% | 0.51% | 4.0% |
| 60 | -0.00 | 0.24 | -0.00% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.20 | -0.21 | -0.26 | -0.25 | -0.23 | -0.23 | -0.23 | -0.26 | -0.26 | -0.25 | -0.28 | -0.28 | -0.31 | -0.32 | -0.30 | -0.32 | -0.29 | -0.32 | -0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 1.82 | 0.16 | 1.82 | 0.16 | 0.90 | 0.63 |
| 2013 | -0.11 | 0.96 | -2.28 | 0.96 | -2.28 | 0.68 | 0.15 |
| 2014 | -0.20 | 0.21 | -2.78 | 0.21 | -2.78 | 0.81 | 0.32 |
| 2015 | -0.92 | -1.21 | -3.29 | -1.21 | -3.29 | -1.37 | -1.72 |
| 2016 | 0.15 | 1.41 | -0.63 | 1.41 | -0.63 | 1.17 | 0.83 |
| 2017 | 0.20 | 2.27 | -0.45 | 2.27 | -0.45 | 0.56 | 0.11 |
| 2018 | -0.90 | -1.39 | -3.88 | -1.39 | -3.88 | -0.93 | -1.37 |
| 2019 | -0.10 | 0.55 | -1.17 | 0.55 | -1.17 | 1.17 | 0.88 |
| 2020 | 0.13 | 1.84 | 1.10 | 1.84 | 1.10 | 0.42 | 0.27 |
| 2021 | -0.27 | 0.81 | -0.81 | 0.81 | -0.81 | -0.21 | -0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.81

- Top 1% of name-days: 89% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.80% against 1.86%).
- Against the market: long side 1.38% a year (Sharpe 0.82), short side 0.48% (Sharpe 0.32; positive = its names lagged the market); long share 74%. Raw: long 9.26%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.85% | 0.92 | 0.29 |
| mid | 22% | 0.40% | 0.39 | 0.33 |
| high | 33% | 0.61% | 0.52 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.067% | 3.6% | 1260 |
| PVAC@2016-12-28 | PVAC | 0.045% | 2.4% | 366 |
| SAH@2004-01-02 | SAH | 0.045% | 2.4% | 2310 |
| X@2004-01-02 | X | -0.037% | -2.0% | 2461 |
| CLVS@2011-11-16 | CLVS | 0.037% | 2.0% | 911 |
| RRR@2016-04-27 | RRR | -0.036% | -2.0% | 960 |
| CNO@2004-01-02 | CNO | 0.036% | 1.9% | 2475 |
| PDC@2004-01-05 | PES | 0.035% | 1.9% | 815 |
| CENX@2004-01-02 | CENX | 0.034% | 1.8% | 1254 |
| ENPH@2012-03-30 | ENPH | -0.033% | -1.8% | 536 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00121 | 295.4% | 0.3567% | 1.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00205 | 146.0% | 0.2988% | 1.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00219 | 119.6% | 0.2619% | 1.4% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00197 | -82.8% | 0.1632% | 0.9% | yes |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00162 | 92.6% | -0.1503% | -0.8% |  |
| 2020-04-06 | SSP@2004-01-02 | SSP | 0.00420 | 35.1% | 0.1477% | 0.8% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | -0.00224 | 66.0% | -0.1477% | -0.8% |  |
| 2020-04-06 | ERI@2014-09-22 | ERI | -0.00387 | 38.1% | -0.1473% | -0.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00171 | 83.0% | 0.1418% | 0.8% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.00192 | 72.0% | 0.1386% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.11 | -0.23 |

## Trials

Trials in this window, every evaluation counted: **67,433**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
