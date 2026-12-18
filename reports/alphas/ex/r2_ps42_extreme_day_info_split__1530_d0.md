# r2_ps42_extreme_day_info_split__1530_d0

Every |z| > 3 move of day t to 15:30 followed for one session (age 0 only): the next-day continuation alone.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.90 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.50 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 116% / 29% / 19% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -0.65 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 0.02% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 32% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.36.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.56 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.36 | 0.53 |
| residual Sharpe after momentum and reversal | 0.90 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.55 |
| rank IC x 100 | -0.08 | 0.02 |
| IC t-stat | -0.65 | 0.15 |
| P&L t-stat, gross, unsmoothed | 1.16 | 1.84 |
| Sharpe, gross, best-net half-life | 0.37 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.23 |
| best-net half-life | 60 | 5 |
| style R² | 0.39 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.53 | **0.90** | -0.04 | -0.64 | 0.14 |
| unsmoothed (h0) | 0.36 | 0.51 | -0.07 | -0.41 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.19 | 0.03 | 0.08 | -0.04 | -0.23 | 0.30 | 0.47 | 0.07 | 0.11 | -0.11 | -0.22 | -0.19 | -0.21 | 0.02 | 0.39 | 1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.36 | -4.98% | 7.99% | 63.4% |
| 2 | -0.04 | 0.53 | -0.25% | 3.51% | 27.9% |
| 5 | 0.06 | 0.51 | 0.34% | 2.50% | 19.9% |
| 10 | -0.02 | 0.42 | -0.09% | 1.43% | 11.3% |
| 20 | -0.15 | 0.15 | -0.43% | 0.65% | 5.1% |
| 40 | -0.02 | 0.25 | -0.06% | 0.52% | 4.1% |
| 60 | 0.12 | 0.37 | 0.33% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.03 | -0.07 | 0.06 | 0.01 | 0.07 | 0.19 | 0.07 | 0.08 | -0.05 | 0.25 | 0.15 | 0.11 | -0.07 | 0.11 | 0.11 | 0.11 | 0.02 | 0.02 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 1.44 | 0.72 | 1.27 | 0.11 | 1.69 | 1.26 |
| 2013 | 0.12 | 2.42 | 1.47 | 2.66 | 1.43 | -0.03 | -0.43 |
| 2014 | -0.61 | 0.52 | -0.44 | -1.13 | -2.55 | 0.90 | 0.63 |
| 2015 | 0.16 | 1.37 | 0.58 | 1.07 | -0.10 | 1.08 | 0.76 |
| 2016 | 0.26 | 1.21 | 0.40 | -0.02 | -1.47 | -0.08 | -0.48 |
| 2017 | 0.01 | 0.78 | -0.05 | 0.75 | -0.38 | -0.03 | -0.40 |
| 2018 | -0.45 | -1.05 | -1.82 | -0.47 | -1.66 | 1.30 | 0.94 |
| 2019 | -0.43 | 0.04 | -0.70 | -0.60 | -1.23 | 0.55 | 0.25 |
| 2020 | 0.60 | -0.46 | -0.78 | 0.70 | 0.13 | -0.13 | -0.26 |
| 2021 | -0.49 | 0.79 | 0.51 | 0.12 | -0.40 | 0.07 | -0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.53

- Top 1% of name-days: 116% of the gross P&L (29% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 2.72% against 3.40%).
- Against the market: long side 1.69% a year (Sharpe 0.32), short side 1.70% (Sharpe 0.40; positive = its names lagged the market); long share 50%. Raw: long 4.37%, short -0.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 1.02% | 0.34 | 0.18 |
| mid | 34% | 1.15% | 0.34 | 0.19 |
| high | 36% | 1.23% | 0.37 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.517% | 15.2% | 89 |
| FIZ@2004-01-02 | FIZZ | 0.333% | 9.8% | 157 |
| OMER@2009-10-08 | OMER | 0.328% | 9.7% | 214 |
| APLS@2017-11-09 | APLS | 0.295% | 8.7% | 21 |
| DPII@2004-01-02 | INFI | -0.266% | -7.8% | 122 |
| RTRX@2014-01-10 | TVTX | 0.265% | 7.8% | 149 |
| SPPI@2004-01-02 | SPPI | -0.249% | -7.3% | 86 |
| BBBY@2004-01-02 | BBBY | -0.201% | -5.9% | 183 |
| AVII@2004-01-02 | SRPT | -0.193% | -5.7% | 219 |
| TLRY@2018-07-19 | TLRY | -0.173% | -5.1% | 102 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.04653 | 134.8% | 6.2734% | 18.5% |  |
| 2021-01-27 | FIZ@2004-01-02 | FIZZ | 0.09190 | 40.2% | 3.6919% | 10.9% |  |
| 2021-06-03 | BBBY@2004-01-02 | BBBY | 0.09815 | -27.8% | -2.7297% | -8.0% |  |
| 2021-09-10 | APLS@2017-11-09 | APLS | -0.06754 | -37.2% | 2.5115% | 7.4% |  |
| 2021-10-01 | OMER@2009-10-08 | OMER | -0.05989 | -38.1% | 2.2800% | 6.7% |  |
| 2012-07-13 | SVU@2004-01-02 | SVU | -0.11952 | -13.8% | 1.6439% | 4.8% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.03297 | -49.7% | -1.6378% | -4.8% |  |
| 2015-12-17 | TK@2004-01-02 | TK | -0.02454 | -58.4% | 1.4341% | 4.2% |  |
| 2020-09-23 | WVE@2015-11-11 | WVE | -0.03791 | -36.7% | 1.3928% | 4.1% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | -0.03832 | 35.7% | -1.3667% | -4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: 112% of the gross P&L (15% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 2.95% against 3.09%).
- Against the market: long side 0.56% a year (Sharpe 0.09), short side 2.53% (Sharpe 0.41; positive = its names lagged the market); long share 18%. Raw: long 1.95%, short 1.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.13% | 0.03 | 0.11 |
| mid | 80% | 2.46% | 0.53 | 0.11 |
| high | 16% | 0.50% | 0.13 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DCPH@2017-09-28 | DCPH | -0.902% | -29.2% | 6 |
| GME@2004-01-02 | GME | 0.481% | 15.6% | 9 |
| BSFT@2010-06-16 | BSFT | 0.415% | 13.4% | 16 |
| FIZ@2004-01-02 | FIZZ | 0.361% | 11.7% | 12 |
| BBBY@2004-01-02 | BBBY | -0.330% | -10.7% | 12 |
| ICPT@2012-10-11 | ICPT | 0.307% | 9.9% | 16 |
| LJPC@2004-01-02 | LJPC | 0.302% | 9.8% | 6 |
| GSM@2009-07-30 | GSM | -0.264% | -8.6% | 5 |
| BLUE@2013-06-19 | BLUE | 0.235% | 7.6% | 13 |
| SHLM@2004-01-02 | SHLM | -0.232% | -7.5% | 14 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.11447 | 79.9% | -9.1518% | -29.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.04653 | 134.8% | 6.2734% | 20.3% |  |
| 2021-01-27 | FIZ@2004-01-02 | FIZZ | 0.09190 | 40.2% | 3.6919% | 12.0% |  |
| 2013-02-28 | BSFT@2010-06-16 | BSFT | -0.11176 | -32.1% | 3.5833% | 11.6% |  |
| 2019-06-07 | LJPC@2004-01-02 | LJPC | 0.13007 | 25.6% | 3.3281% | 10.8% |  |
| 2021-06-03 | BBBY@2004-01-02 | BBBY | 0.09815 | -27.8% | -2.7297% | -8.8% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | 0.03606 | 72.4% | 2.6099% | 8.5% |  |
| 2018-11-28 | GSM@2009-07-30 | GSM | -0.09916 | 25.6% | -2.5341% | -8.2% |  |
| 2015-07-21 | THOR@2004-01-02 | THOR | 0.11857 | 18.0% | 2.1304% | 6.9% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.03245 | 61.6% | 1.9994% | 6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.20 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **37,536**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
