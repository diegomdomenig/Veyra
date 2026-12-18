# r2_nw2_news_day_continuation__h21

As main, H = 21.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.26 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 16% / -2% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.59 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.79 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / 0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.23 | 0.27 |
| residual Sharpe after momentum and reversal | 0.53 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.29 |
| rank IC x 100 | 0.07 | 0.09 |
| IC t-stat | 1.59 | 1.80 |
| P&L t-stat, gross, unsmoothed | 0.71 | 0.85 |
| Sharpe, gross, best-net half-life | 0.18 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.23 | **0.53** | 0.05 | -0.33 | 0.14 |
| unsmoothed (h0) | 0.23 | 0.53 | 0.05 | -0.33 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.18 | -0.03 | 0.07 | -0.03 | -0.04 | 0.39 | 0.01 | 0.15 | 0.15 | -0.17 | -0.15 | -0.08 | -0.07 | 0.10 | 0.19 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | 0.23 | -2.67% | 3.20% | 25.4% |
| 2 | -0.62 | 0.16 | -1.84% | 2.05% | 16.3% |
| 5 | -0.71 | -0.03 | -1.85% | 1.51% | 12.0% |
| 10 | -0.70 | -0.11 | -1.63% | 1.12% | 8.9% |
| 20 | -0.52 | -0.02 | -1.08% | 0.79% | 6.3% |
| 40 | -0.29 | 0.14 | -0.56% | 0.58% | 4.6% |
| 60 | -0.21 | 0.18 | -0.41% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.04 | 0.02 | 0.03 | 0.04 | 0.06 | 0.05 | 0.01 | 0.01 | 0.03 | 0.03 | 0.06 | 0.03 | 0.05 | 0.06 | 0.04 | 0.01 | 0.03 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | -0.87 | -2.14 | -0.87 | -2.14 | 0.41 | -0.06 |
| 2013 | 0.12 | 0.75 | -0.69 | 0.75 | -0.69 | 0.15 | -0.31 |
| 2014 | -0.20 | -1.11 | -2.48 | -1.11 | -2.48 | -0.61 | -1.01 |
| 2015 | 0.10 | -0.54 | -1.72 | -0.54 | -1.72 | 0.07 | -0.37 |
| 2016 | -0.11 | -0.20 | -1.22 | -0.20 | -1.22 | -0.99 | -1.44 |
| 2017 | 0.10 | 1.59 | 0.48 | 1.59 | 0.48 | 2.18 | 1.72 |
| 2018 | 0.30 | -0.29 | -1.34 | -0.29 | -1.34 | 1.16 | 0.77 |
| 2019 | -0.03 | 0.28 | -0.71 | 0.28 | -0.71 | 0.52 | 0.09 |
| 2020 | 0.24 | 1.27 | 0.61 | 1.27 | 0.61 | -0.83 | -1.13 |
| 2021 | 0.19 | 0.43 | -0.52 | 0.43 | -0.52 | 0.54 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.23

- Top 1% of name-days: 21% of the gross P&L (16% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.82% against 0.78%).
- Against the market: long side -0.58% a year (Sharpe -0.21), short side 1.35% (Sharpe 0.46; positive = its names lagged the market); long share -75%. Raw: long 7.30%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 106% | 0.82% | 0.44 | 0.25 |
| mid | 47% | 0.37% | 0.16 | 0.32 |
| high | -53% | -0.41% | -0.22 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.280% | 35.8% | 204 |
| SSYS@2004-01-02 | SSYS | 0.132% | 16.9% | 441 |
| PTIE@2004-01-02 | SAVA | -0.128% | -16.4% | 112 |
| MNK@2013-07-01 | MNK | 0.125% | 16.0% | 748 |
| ALDR@2014-05-08 | ALDR | -0.112% | -14.3% | 288 |
| AVII@2004-01-02 | SRPT | -0.109% | -14.0% | 1169 |
| ADXS@2013-10-17 | ADXS | -0.104% | -13.4% | 388 |
| TSLA@2010-06-29 | TSLA | 0.100% | 12.8% | 1987 |
| TLRY@2018-07-19 | TLRY | -0.100% | -12.7% | 105 |
| QEPw@2010-06-16 | QEP | -0.097% | -12.4% | 202 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.01816 | 57.0% | 1.0348% | 13.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01032 | 87.0% | -0.8976% | -11.5% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.01065 | 77.5% | -0.8254% | -10.6% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.01322 | -61.9% | 0.8190% | 10.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00594 | 121.7% | 0.7221% | 9.3% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.01243 | 57.0% | -0.7080% | -9.1% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.01340 | 51.7% | -0.6929% | -8.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00538 | 124.5% | -0.6702% | -8.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00633 | 103.9% | 0.6577% | 8.4% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.01421 | 45.9% | -0.6525% | -8.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.07 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **23,900**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
