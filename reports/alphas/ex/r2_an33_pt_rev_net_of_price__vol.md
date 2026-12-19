# r2_an33_pt_rev_net_of_price__vol

As main with e divided by sigma[k] * sqrt(sessions since the broker's previous target).

Family AN, catalogue idea AN33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.04** |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.01 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.04 / 1.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 20% / 10% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 2.51 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 2.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.13 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 1.49% |
| daily turnover | 9.1% |
| cost-model cost a year | 3.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.70% / 1.17% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 1.09 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.04 | 1.09 |
| residual Sharpe after momentum and reversal | 1.01 | 1.07 |
| Sharpe, gross, returns clipped at ±30% | 1.04 | 1.10 |
| rank IC x 100 | 0.12 | 0.13 |
| IC t-stat | 2.51 | 2.57 |
| P&L t-stat, gross, unsmoothed | 3.13 | 3.37 |
| Sharpe, gross, best-net half-life | 0.94 | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.62 |
| best-net half-life | 2 | 20 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.04 | **1.01** | -0.02 | 0.04 | 0.00 |
| unsmoothed (h0) | 1.04 | 1.01 | -0.02 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.09 | 0.02 | 0.04 | -0.01 | -0.00 | -0.02 | -0.05 | -0.00 | -0.05 | -0.01 | 0.06 | 0.03 | 0.02 | -0.03 | 0.02 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.43 | 1.04 | 1.38% | 1.67% | 13.3% |
| 2 | 0.49 | 0.94 | 1.49% | 1.15% | 9.1% |
| 5 | 0.46 | 0.86 | 1.32% | 0.92% | 7.3% |
| 10 | 0.43 | 0.80 | 1.14% | 0.76% | 6.0% |
| 20 | 0.48 | 0.82 | 1.21% | 0.61% | 4.8% |
| 40 | 0.37 | 0.72 | 0.79% | 0.47% | 3.8% |
| 60 | 0.30 | 0.65 | 0.59% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.10 | 0.11 | 0.08 | 0.06 | 0.07 | 0.09 | 0.09 | 0.06 | 0.06 | 0.04 | 0.03 | 0.03 | 0.01 | 0.04 | 0.05 | 0.04 | 0.05 | 0.06 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.71 | 0.05 | 0.71 | 0.05 | 0.75 | 0.26 |
| 2013 | 0.28 | 0.81 | -0.42 | 0.81 | -0.42 | 0.16 | -0.78 |
| 2014 | 0.03 | 1.28 | 0.54 | 1.28 | 0.54 | 0.99 | 0.42 |
| 2015 | 0.36 | 1.87 | 1.38 | 1.87 | 1.38 | 1.47 | 1.08 |
| 2016 | -0.08 | 0.53 | 0.01 | 0.53 | 0.01 | 0.38 | -0.03 |
| 2017 | 0.12 | 1.28 | 0.90 | 1.28 | 0.90 | 1.31 | 1.05 |
| 2018 | 0.02 | 0.42 | -0.24 | 0.42 | -0.24 | 1.26 | 0.80 |
| 2019 | 0.20 | 0.86 | -0.04 | 0.86 | -0.04 | 0.51 | -0.18 |
| 2020 | 0.08 | 1.79 | 1.04 | 1.79 | 1.04 | 1.29 | 0.67 |
| 2021 | 0.10 | 1.33 | 0.39 | 1.33 | 0.39 | 1.22 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.04

- Top 1% of name-days: 74% of the gross P&L (20% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 3.18% against 3.29%).
- Against the market: long side 2.31% a year (Sharpe 0.85), short side 0.98% (Sharpe 0.36; positive = its names lagged the market); long share 70%. Raw: long 9.99%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.37% | 0.24 | 0.13 |
| mid | 20% | 0.65% | 0.28 | 0.28 |
| high | 69% | 2.26% | 1.01 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NKTR@2004-01-02 | NKTR | 0.483% | 14.7% | 687 |
| OMER@2009-10-08 | OMER | -0.272% | -8.3% | 222 |
| NCMI@2007-02-08 | NCMI | 0.232% | 7.1% | 305 |
| NMBL@2013-12-13 | NMBL | 0.167% | 5.1% | 126 |
| P@2011-06-15 | P | 0.163% | 5.0% | 823 |
| CLVS@2011-11-16 | CLVS | 0.152% | 4.6% | 349 |
| ATW@2004-01-02 | ATW | -0.152% | -4.6% | 402 |
| AERI@2013-10-25 | AERI | -0.151% | -4.6% | 425 |
| RSPP@2014-01-17 | RSPP | -0.150% | -4.6% | 278 |
| BKHM@2004-09-20 | OCLR | -0.135% | -4.1% | 42 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-02 | BKHM@2004-09-20 | OCLR | 0.07002 | -25.7% | -1.7986% | -5.5% |  |
| 2017-05-05 | NCMI@2007-02-08 | NCMI | -0.05392 | -26.1% | 1.4055% | 4.3% |  |
| 2018-01-09 | NKTR@2004-01-02 | NKTR | 0.07057 | 18.5% | 1.3068% | 4.0% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.02378 | 50.0% | -1.1900% | -3.6% |  |
| 2017-06-13 | OMER@2009-10-08 | OMER | -0.07643 | 14.5% | -1.1084% | -3.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.01205 | 87.0% | 1.0483% | 3.2% |  |
| 2017-11-10 | FOSL@2004-01-02 | FOSL | 0.06183 | 16.2% | 1.0015% | 3.0% |  |
| 2017-06-14 | OMER@2009-10-08 | OMER | -0.07789 | 12.2% | -0.9507% | -2.9% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.02045 | 44.9% | 0.9181% | 2.8% |  |
| 2015-11-06 | ZSPH@2014-06-18 | ZSPH | -0.02216 | 40.6% | -0.9007% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.09 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **91,779**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
