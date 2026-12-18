# r2_nw4_overnight_news_gap_drift__h5

As main, held 5 sessions (variant e).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.20** |
| Sharpe, gross, unsmoothed | -0.34 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.22 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.32 / -0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 166% / 40% / -121% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -1.19 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0043 / -1.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.04 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.63 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -1.43 |
| annual return, net of 5 bps | -1.89% |
| daily turnover | 7.4% |
| cost-model cost a year | 3.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.03% / -0.66% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.20 | -0.05 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | -0.34 | -0.30 |
| residual Sharpe after momentum and reversal | -0.22 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | -0.32 | -0.14 |
| rank IC x 100 | -0.06 | -0.05 |
| IC t-stat | -1.19 | -1.01 |
| P&L t-stat, gross, unsmoothed | -1.04 | -0.91 |
| Sharpe, gross, best-net half-life | -0.21 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 | -0.40 |
| best-net half-life | 20 | 60 |
| style R² | 0.03 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.20 | **-0.22** | 0.06 | -0.02 | 0.00 |
| unsmoothed (h0) | -0.34 | -0.28 | -0.01 | -0.21 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | 0.04 | 0.02 | -0.00 | 0.06 | 0.10 | 0.02 | 0.04 | 0.03 | -0.03 | -0.05 | -0.02 | -0.02 | 0.02 | 0.03 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.19 | -0.34 | -12.14% | 8.49% | 67.4% |
| 2 | -0.82 | -0.20 | -5.97% | 4.25% | 33.7% |
| 5 | -0.72 | -0.21 | -3.77% | 2.40% | 19.0% |
| 10 | -0.63 | -0.20 | -2.52% | 1.46% | 11.6% |
| 20 | -0.57 | -0.21 | -1.89% | 0.93% | 7.4% |
| 40 | -0.57 | -0.25 | -1.60% | 0.65% | 5.1% |
| 60 | -0.60 | -0.30 | -1.62% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.03 | -0.02 | -0.01 | 0.00 | -0.09 | -0.06 | -0.01 | -0.04 | 0.02 | 0.10 | 0.06 | 0.00 | 0.01 | 0.00 | -0.04 | -0.03 | -0.01 | -0.04 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -0.70 | -1.24 | -1.22 | -2.39 | -0.62 | -1.07 |
| 2013 | 0.17 | 1.91 | 1.37 | 1.92 | 0.77 | 1.92 | 1.45 |
| 2014 | -0.49 | -1.84 | -2.32 | -2.07 | -3.20 | -1.62 | -1.98 |
| 2015 | 0.06 | -0.06 | -0.56 | -0.57 | -1.55 | -0.10 | -0.52 |
| 2016 | -0.13 | -1.28 | -1.69 | -1.12 | -1.80 | -1.43 | -1.80 |
| 2017 | -0.01 | 0.65 | 0.24 | -0.10 | -0.86 | 1.20 | 0.85 |
| 2018 | 0.02 | -0.08 | -0.50 | -0.35 | -1.26 | -0.22 | -0.58 |
| 2019 | -0.21 | -0.60 | -0.93 | 1.23 | 0.52 | -0.55 | -0.83 |
| 2020 | 0.11 | 0.67 | 0.35 | -0.25 | -0.99 | 0.08 | -0.20 |
| 2021 | 0.03 | -0.52 | -0.93 | -0.34 | -1.05 | -0.20 | -0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.20

- Top 1% of name-days: 166% of the gross P&L (40% of the absolute contributions); top 10 names: -121%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -1.23% against -0.82%).
- Against the market: long side -0.39% a year (Sharpe -0.10), short side -0.42% (Sharpe -0.10; positive = its names lagged the market); long share 48%. Raw: long 7.58%, short -8.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -84% | 0.68% | 0.29 | 0.26 |
| mid | 83% | -0.68% | -0.25 | 0.34 |
| high | 101% | -0.82% | -0.35 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | 0.318% | -38.9% | 1232 |
| ARRY@2004-01-02 |  | 0.217% | -26.6% | 623 |
| MCRB@2015-06-26 | MCRB | 0.214% | -26.3% | 518 |
| RETA@2016-05-26 | RETA | 0.182% | -22.3% | 439 |
| PRTA@2012-12-21 | PRTA | 0.179% | -21.9% | 1656 |
| KPTI@2013-11-06 | KPTI | 0.173% | -21.2% | 1514 |
| TXMD@2013-04-23 | TXMD | 0.166% | -20.3% | 662 |
| NVAX@2004-01-02 | NVAX | -0.166% | 20.3% | 901 |
| RTRX@2014-01-10 | TVTX | -0.150% | 18.4% | 1261 |
| ONXX@2004-01-02 |  | -0.146% | 17.8% | 462 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.02742 | 45.5% | 1.2485% | -15.3% |  |
| 2019-12-02 | ROKU@2017-09-28 | ROKU | -0.07574 | -15.2% | 1.1477% | -14.1% |  |
| 2017-06-30 | CARA@2014-01-31 | CARA | 0.02779 | -39.7% | -1.1024% | 13.5% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.01878 | 56.9% | 1.0697% | -13.1% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | -0.02466 | 43.1% | -1.0623% | 13.0% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.01698 | -61.8% | 1.0501% | -12.9% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.02262 | 45.9% | -1.0386% | 12.7% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.02336 | -44.4% | 1.0383% | -12.7% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.01409 | 69.6% | 0.9810% | -12.0% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.02387 | -40.7% | 0.9708% | -11.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.34

- Top 1% of name-days: 45% of the gross P&L (14% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe -0.38 (return a year -3.65% against -3.44%).
- Against the market: long side -4.63% a year (Sharpe -0.62), short side 1.17% (Sharpe 0.14; positive = its names lagged the market); long share 134%. Raw: long 1.01%, short -4.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -68% | 2.33% | 0.37 | 0.21 |
| mid | 75% | -2.59% | -0.38 | 0.27 |
| high | 92% | -3.19% | -0.59 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NABI@2004-01-02 | VXRT | 1.031% | -29.9% | 31 |
| AVII@2004-01-02 | SRPT | -0.701% | 20.3% | 207 |
| RETA@2016-05-26 | RETA | 0.671% | -19.5% | 33 |
| NVAX@2004-01-02 | NVAX | -0.611% | 17.7% | 104 |
| NLNK@2011-11-11 | NLNK | 0.564% | -16.4% | 35 |
| GBT@2015-08-12 | GBT | -0.516% | 15.0% | 62 |
| ESPR@2013-06-26 | ESPR | -0.444% | 12.9% | 38 |
| PTCT@2013-06-20 | PTCT | 0.442% | -12.8% | 101 |
| SRNE@2013-10-25 | SRNE | -0.414% | 12.0% | 90 |
| SAGE@2014-07-18 | SAGE | -0.408% | 11.8% | 87 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.11770 | 45.9% | -5.4033% | 15.7% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.07925 | 57.0% | 4.5167% | -13.1% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | -0.11292 | 35.7% | -4.0271% | 11.7% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | 0.06831 | -51.5% | -3.5154% | 10.2% |  |
| 2016-02-26 | PTCT@2013-06-20 | PTCT | -0.11899 | -29.4% | 3.5004% | -10.2% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | -0.06761 | 43.1% | -2.9120% | 8.5% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.05348 | 53.6% | 2.8679% | -8.3% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | -0.11746 | 24.4% | -2.8616% | 8.3% |  |
| 2020-06-22 | SONO@2018-08-02 | SONO | -0.15966 | 17.8% | -2.8415% | 8.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.03700 | 73.9% | -2.7327% | 7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.10 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **41,484**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
