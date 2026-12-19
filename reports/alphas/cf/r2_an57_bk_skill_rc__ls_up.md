# r2_an57_bk_skill_rc__ls_up

As ls on upgrades only: long the good brokers' upgrades, short the poor brokers' upgrades.

Family AN, catalogue idea AN57; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.37 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 150% / 20% / 59% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.20 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 0.34% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.46.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.27 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | 0.13 | 0.26 |
| residual Sharpe after momentum and reversal | 0.37 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.37 |
| rank IC x 100 | 0.02 | 0.03 |
| IC t-stat | 0.20 | 0.30 |
| P&L t-stat, gross, unsmoothed | 0.18 | 0.39 |
| Sharpe, gross, best-net half-life | 0.39 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | -0.17 |
| best-net half-life | 60 | 2 |
| style R² | 0.08 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.39 | **0.37** | 0.04 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.13 | 0.11 | 0.04 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.01 | 0.12 | 0.02 | -0.03 | 0.06 | 0.12 | 0.01 | -0.07 | 0.00 | -0.03 | 0.06 | 0.07 | 0.02 | 0.05 | 0.08 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | 0.13 | -1.69% | 1.86% | 14.7% |
| 2 | -0.25 | 0.25 | -0.77% | 1.30% | 10.3% |
| 5 | -0.35 | 0.10 | -1.01% | 1.04% | 8.2% |
| 10 | -0.37 | 0.04 | -0.97% | 0.83% | 6.6% |
| 20 | -0.35 | 0.04 | -0.79% | 0.64% | 5.1% |
| 40 | -0.18 | 0.20 | -0.35% | 0.50% | 3.9% |
| 60 | 0.01 | 0.39 | 0.03% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.07 | 0.06 | 0.05 | 0.03 | 0.07 | 0.00 | -0.05 | -0.02 | -0.04 | -0.01 | -0.02 | 0.04 | -0.02 | 0.02 | -0.02 | -0.02 | 0.09 | 0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.05 | 1.00 | 0.63 | 0.38 | -0.26 | 1.00 | 0.63 |
| 2023 | -0.01 | -0.27 | -0.64 | -0.14 | -0.82 | -0.27 | -0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.39

- Top 1% of name-days: 150% of the gross P&L (20% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.84% against 0.72%).
- Against the market: long side 0.40% a year (Sharpe 0.26), short side 0.34% (Sharpe 0.21; positive = its names lagged the market); long share 54%. Raw: long 1.31%, short -0.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 0.62% | 0.61 | 0.18 |
| mid | 73% | 0.52% | 0.44 | 0.31 |
| high | -59% | -0.42% | -0.32 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MAXN@2020-08-27 | MAXN | 0.238% | 33.2% | 272 |
| GOEV@2020-12-22 | GOEV | 0.229% | 32.0% | 82 |
| ENPH@2012-03-30 | ENPH | 0.223% | 31.1% | 501 |
| FRC@2010-12-09 |  | -0.213% | -29.7% | 333 |
| DASH@2020-12-09 | DASH | -0.211% | -29.5% | 501 |
| HCAT@2019-07-25 | HCAT | -0.206% | -28.8% | 449 |
| HMST@2012-02-10 | HMST | 0.181% | 25.3% | 461 |
| CUTR@2004-03-31 | CUTR | 0.175% | 24.4% | 461 |
| SEDG@2015-03-26 | SEDG | 0.173% | 24.1% | 501 |
| FATE@2013-10-01 | FATE | -0.168% | -23.5% | 376 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-07 | VERV@2021-06-17 | VERV | -0.00699 | -30.5% | 0.2132% | 15.0% |  |
| 2023-07-28 | RETA@2016-05-26 | RETA | -0.00360 | 54.0% | -0.1947% | -13.7% |  |
| 2023-09-13 | AAOI@2013-09-26 | AAOI | -0.00963 | -19.7% | 0.1899% | 13.3% |  |
| 2022-10-03 | MYOV@2016-10-27 | MYOV | 0.00499 | 36.1% | 0.1799% | 12.6% |  |
| 2022-01-31 | GOEV@2020-12-22 | GOEV | -0.01313 | 13.5% | -0.1779% | -12.5% |  |
| 2022-07-07 | NE@2021-06-09 | NE | -0.01353 | 12.8% | -0.1727% | -12.1% |  |
| 2022-12-13 | MRNA@2018-12-07 | MRNA | -0.00844 | 19.6% | -0.1656% | -11.6% |  |
| 2022-09-16 | VERV@2021-06-17 | VERV | -0.01342 | -11.9% | 0.1597% | 11.2% |  |
| 2022-01-27 | LC@2014-12-11 | LC | -0.00544 | -29.2% | 0.1590% | 11.2% |  |
| 2022-09-07 | VERV@2021-06-17 | VERV | -0.01553 | 9.9% | -0.1538% | -10.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: 49% of the gross P&L (13% of the absolute contributions); top 10 names: 62%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.70% against 0.42%).
- Against the market: long side 2.56% a year (Sharpe 0.96), short side -2.12% (Sharpe -0.78; positive = its names lagged the market); long share 571%. Raw: long 3.49%, short -3.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.00% | 0.00 | 0.15 |
| mid | -189% | -0.80% | -0.41 | 0.30 |
| high | 288% | 1.21% | 0.57 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.563% | 133.8% | 184 |
| ARRY@2020-10-15 | ARRY | -0.362% | -85.9% | 144 |
| ROKU@2017-09-28 | ROKU | 0.333% | 79.1% | 193 |
| PKw@2016-12-13 | PK | -0.310% | -73.6% | 110 |
| RETA@2016-05-26 | RETA | -0.308% | -73.1% | 84 |
| AGIO@2013-07-24 | AGIO | 0.307% | 73.0% | 84 |
| VTIQ@2018-06-11 | NKLA | 0.300% | 71.3% | 13 |
| FWRD@2004-01-02 | FWRD | -0.277% | -65.7% | 155 |
| CUTR@2004-03-31 | CUTR | 0.268% | 63.7% | 45 |
| LPSN@2004-01-02 | LPSN | -0.256% | -60.7% | 63 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-07-21 | ONEM@2020-01-31 | ONEM | -0.00894 | 69.4% | -0.6209% | -74.2% |  |
| 2023-03-16 | LPSN@2004-01-02 | LPSN | 0.01003 | -57.7% | -0.5792% | -69.2% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00809 | -60.9% | 0.4923% | 58.8% |  |
| 2022-08-05 | CVNA@2017-04-28 | CVNA | 0.00992 | 40.1% | 0.3975% | 47.5% |  |
| 2023-03-30 | SMTC@2004-01-02 | SMTC | -0.01567 | -21.4% | 0.3348% | 40.0% |  |
| 2022-11-10 | TWOU@2014-03-28 | TWOU | -0.01094 | 29.8% | -0.3256% | -38.9% |  |
| 2022-11-10 | U@2020-09-18 | U | -0.01103 | 29.4% | -0.3243% | -38.7% |  |
| 2022-05-11 | DISH@2004-01-02 | DISH | -0.01557 | -19.7% | 0.3070% | 36.7% |  |
| 2023-07-28 | RETA@2016-05-26 | RETA | -0.00554 | 54.0% | -0.2995% | -35.8% |  |
| 2022-12-21 | ZYME@2017-04-28 | ZYME | 0.01242 | 23.6% | 0.2929% | 35.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.15 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **7,386**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
