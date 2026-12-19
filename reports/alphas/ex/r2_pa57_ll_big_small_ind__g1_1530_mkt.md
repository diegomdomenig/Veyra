# r2_pa57_ll_big_small_ind__g1_1530_mkt

PA57 at 15:30 with gamma = 1: the leaders' residual of t-1 plus close of t-1 to 15:30 of t / the follower's sd, market + style.

Family PX-A, catalogue idea PA57; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.74 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.53 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 83% / 11% / 11% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.40 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.54 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.70 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 12.5% |
| cost-model cost a year | 4.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / 0.52% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 60% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.82.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.54 | 0.69 |
| residual Sharpe after momentum and reversal | 0.74 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.70 |
| rank IC x 100 | 0.07 | 0.18 |
| IC t-stat | 0.40 | 0.83 |
| P&L t-stat, gross, unsmoothed | 1.54 | 1.99 |
| Sharpe, gross, best-net half-life | 0.43 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.54 | **0.74** | -0.04 | -0.17 | 0.05 |
| unsmoothed (h0) | 0.54 | 0.74 | -0.04 | -0.17 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.26 | 0.07 | 0.04 | -0.04 | -0.03 | 0.49 | 0.21 | 0.25 | 0.16 | -0.31 | -0.35 | -0.24 | -0.23 | 0.24 | 0.39 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.70 | 0.54 | -9.90% | 11.62% | 92.2% |
| 2 | -1.89 | 0.14 | -7.11% | 7.38% | 58.6% |
| 5 | -1.31 | 0.11 | -4.97% | 5.12% | 40.6% |
| 10 | -0.89 | 0.17 | -3.36% | 3.75% | 29.8% |
| 20 | -0.50 | 0.29 | -1.87% | 2.70% | 21.4% |
| 40 | -0.16 | 0.41 | -0.61% | 1.92% | 15.2% |
| 60 | -0.06 | 0.43 | -0.21% | 1.58% | 12.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | -0.12 | -0.25 | -0.08 | 0.10 | -0.26 | -0.00 | 0.14 | 0.06 | 0.21 | -0.01 | -0.11 | 0.01 | -0.16 | 0.12 | -0.07 | 0.20 | 0.19 | -0.39 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 0.35 | -5.50 | 0.35 | -5.50 | 0.87 | 0.19 |
| 2013 | 0.17 | 0.28 | -6.31 | 0.28 | -6.31 | 2.22 | 1.26 |
| 2014 | 0.18 | 1.62 | -2.46 | 1.62 | -2.46 | -0.01 | -0.67 |
| 2015 | -0.50 | -0.32 | -4.13 | -0.32 | -4.13 | 0.32 | -0.16 |
| 2016 | -0.60 | -1.09 | -4.12 | -1.09 | -4.12 | -1.10 | -1.71 |
| 2017 | 0.58 | 1.21 | -2.21 | 1.21 | -2.21 | 0.32 | -0.21 |
| 2018 | 0.34 | 0.74 | -3.25 | 0.74 | -3.25 | 1.49 | 0.94 |
| 2019 | 0.54 | 1.37 | -2.48 | 1.37 | -2.48 | 0.21 | -0.42 |
| 2020 | 0.40 | 1.37 | -0.30 | 1.37 | -0.30 | 0.78 | 0.57 |
| 2021 | -0.66 | -0.35 | -3.78 | -0.35 | -3.78 | -0.04 | -0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.54

- Top 1% of name-days: 83% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.93% against 1.97%).
- Against the market: long side 0.87% a year (Sharpe 0.39), short side 1.11% (Sharpe 0.49; positive = its names lagged the market); long share 44%. Raw: long 8.75%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.19% | 0.61 | 0.48 |
| mid | 32% | 0.64% | 0.37 | 0.43 |
| high | 8% | 0.15% | 0.18 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KOP@2006-02-01 | KOP | 0.038% | 1.9% | 1594 |
| LE@2014-04-07 | LE | 0.037% | 1.9% | 1700 |
| ERI@2014-09-22 | CZR | 0.037% | 1.9% | 809 |
| AAWW@2006-05-31 | AAWW | -0.036% | -1.8% | 2517 |
| HI@2008-04-01 | HI | 0.036% | 1.8% | 2161 |
| ELY@2004-01-02 | ELY | 0.035% | 1.8% | 2098 |
| PATK@2004-01-02 | PATK | 0.035% | 1.8% | 1484 |
| GES@2004-01-02 | GES | 0.035% | 1.7% | 2517 |
| VECO@2004-01-02 | VECO | -0.034% | -1.7% | 2517 |
| ANF@2004-01-02 | ANF | 0.033% | 1.7% | 1741 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00086 | 295.4% | -0.2549% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00127 | 171.6% | -0.2186% | -1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00130 | 168.1% | -0.2185% | -1.1% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00146 | 92.6% | 0.1350% | 0.7% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00206 | -64.1% | 0.1322% | 0.7% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00205 | -61.3% | 0.1256% | 0.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00109 | 114.4% | 0.1248% | 0.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00139 | -89.9% | 0.1245% | 0.6% | yes |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00136 | 86.9% | -0.1183% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00114 | 99.8% | 0.1141% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.13 | -0.36 |

## Trials

Trials in this window, every evaluation counted: **86,585**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
