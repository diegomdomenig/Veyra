# r2_nw71_busy_day_distraction__tot_small

Post-hoc: as __tot, small half only.

Family NW, catalogue idea NW71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.42 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.22 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -18% / 15% / 58% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 1.93 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 1.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 5.0% |
| cost-model cost a year | 3.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.33.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.32 | 0.41 |
| residual Sharpe after momentum and reversal | 0.42 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.33 |
| rank IC x 100 | 0.10 | 0.15 |
| IC t-stat | 1.93 | 2.92 |
| P&L t-stat, gross, unsmoothed | 0.97 | 1.20 |
| Sharpe, gross, best-net half-life | 0.19 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.10 |
| best-net half-life | 60 | 2 |
| style R² | 0.05 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.32 | **0.42** | 0.04 | -0.35 | 0.02 |
| unsmoothed (h0) | 0.32 | 0.42 | 0.04 | -0.35 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.09 | 0.02 | 0.03 | -0.04 | 0.00 | 0.19 | 0.01 | 0.04 | 0.09 | -0.04 | -0.05 | -0.04 | -0.01 | 0.06 | 0.05 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.32 | -3.36% | 6.54% | 51.9% |
| 2 | -0.19 | 0.26 | -1.59% | 3.55% | 28.1% |
| 5 | -0.22 | 0.17 | -1.44% | 2.26% | 17.9% |
| 10 | -0.29 | 0.05 | -1.51% | 1.50% | 11.9% |
| 20 | -0.22 | 0.07 | -0.95% | 1.00% | 7.9% |
| 40 | -0.08 | 0.17 | -0.32% | 0.72% | 5.7% |
| 60 | -0.06 | 0.19 | -0.20% | 0.62% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.01 | 0.04 | 0.05 | 0.02 | 0.00 | -0.03 | 0.05 | 0.00 | 0.01 | -0.04 | -0.02 | -0.02 | -0.01 | 0.00 | 0.01 | -0.02 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.56 | -0.13 | 0.56 | -0.13 | 0.29 | -0.00 |
| 2013 | 0.08 | 0.77 | -0.12 | 0.77 | -0.12 | 1.28 | 1.02 |
| 2014 | 0.27 | -0.30 | -1.36 | -0.30 | -1.36 | -0.26 | -0.47 |
| 2015 | -0.02 | -1.46 | -2.14 | -1.46 | -2.14 | -1.32 | -1.60 |
| 2016 | 0.12 | 0.48 | -0.19 | 0.48 | -0.19 | 1.79 | 1.51 |
| 2017 | -0.06 | 1.29 | 0.61 | 1.29 | 0.61 | 2.15 | 1.89 |
| 2018 | 0.11 | -1.86 | -2.58 | -1.86 | -2.58 | -0.24 | -0.48 |
| 2019 | 0.02 | 1.19 | 0.58 | 1.19 | 0.58 | 0.46 | 0.24 |
| 2020 | 0.22 | 0.81 | 0.28 | 0.81 | 0.28 | -0.75 | -0.97 |
| 2021 | -0.06 | 0.94 | 0.53 | 0.94 | 0.53 | -0.95 | -1.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.32

- Top 1% of name-days: -18% of the gross P&L (15% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 2.05% against 3.43%).
- Against the market: long side 0.50% a year (Sharpe 0.06), short side 2.98% (Sharpe 0.36; positive = its names lagged the market); long share 14%. Raw: long 8.15%, short -4.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 106% | 3.65% | 0.48 | 0.54 |
| mid | 38% | 1.31% | 0.18 | 0.41 |
| high | -44% | -1.52% | -0.43 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.857% | 25.0% | 83 |
| KRYS@2017-09-20 | KRYS | 0.820% | 23.9% | 117 |
| ARIA@2004-01-02 | ARIA | 0.610% | 17.8% | 349 |
| ITEK@2015-02-18 | RCKT | 0.584% | 17.0% | 109 |
| CCXI@2012-02-08 | CCXI | 0.536% | 15.6% | 43 |
| RVNC@2014-02-06 | RVNC | -0.512% | -14.9% | 231 |
| VVUS@2004-01-02 | VVUS | -0.483% | -14.1% | 187 |
| AVII@2004-01-02 | SRPT | -0.464% | -13.5% | 362 |
| AERI@2013-10-25 | AERI | 0.450% | 13.1% | 316 |
| PTIE@2004-01-02 | SAVA | -0.418% | -12.2% | 57 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.08502 | 121.7% | 10.3430% | 30.1% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.07833 | 77.5% | -6.0736% | -17.7% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.08447 | -61.9% | 5.2330% | 15.3% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.05958 | 83.4% | 4.9683% | 14.5% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.06983 | 57.0% | 3.9797% | 11.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.03097 | 103.9% | 3.2168% | 9.4% |  |
| 2013-10-11 | ARIA@2004-01-02 | ARIA | -0.14412 | -21.3% | 3.0636% | 8.9% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.06037 | -50.7% | -3.0617% | -8.9% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.07514 | -40.7% | 3.0558% | 8.9% |  |
| 2020-03-13 | HSTM@2004-01-02 | HSTM | -0.11910 | 23.0% | -2.7411% | -8.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.12 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **82,063**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
