# r2_nw78_same_article_laggard__pair

Convergence pair: laggard and leader both score (z_partner - z_own) / 2 (main plus the leader faded by the same amount).

Family NW, catalogue idea NW78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.23** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.13 / -0.33 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.25 / -0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 152% / 47% / -91% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.11 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0059 / -0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / -0.45% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.26 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.25 | -0.26 |
| residual Sharpe after momentum and reversal | 0.13 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.29 |
| rank IC x 100 | -0.02 | 0.18 |
| IC t-stat | -0.11 | 1.24 |
| P&L t-stat, gross, unsmoothed | -0.83 | -0.81 |
| Sharpe, gross, best-net half-life | 0.09 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.23 | **0.13** | -0.05 | 0.14 | 0.03 |
| unsmoothed (h0) | -0.25 | -0.33 | -0.02 | 0.21 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.05 | -0.01 | -0.10 | 0.09 | 0.03 | -0.16 | -0.04 | -0.05 | -0.08 | 0.03 | 0.09 | 0.06 | 0.10 | -0.02 | 0.05 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.53 | -0.25 | -12.23% | 9.97% | 79.1% |
| 2 | -0.90 | 0.06 | -4.82% | 4.90% | 38.9% |
| 5 | -0.59 | 0.18 | -2.36% | 2.84% | 22.5% |
| 10 | -0.39 | 0.23 | -1.26% | 1.77% | 14.0% |
| 20 | -0.29 | 0.21 | -0.79% | 1.11% | 8.8% |
| 40 | -0.29 | 0.12 | -0.70% | 0.75% | 6.0% |
| 60 | -0.28 | 0.09 | -0.66% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.04 | -0.23 | -0.17 | -0.14 | 0.02 | 0.08 | 0.14 | 0.55 | 0.30 | -0.22 | -0.00 | 0.07 | 0.04 | -0.19 | -0.23 | -0.25 | -0.51 | -0.53 | -0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.86 | -0.70 | -1.38 | -1.18 | -2.49 | 0.21 | -0.22 |
| 2013 | -0.58 | 0.73 | -0.24 | 0.44 | -1.72 | 0.86 | 0.34 |
| 2014 | -0.67 | 0.56 | -0.25 | -0.52 | -1.86 | 0.33 | -0.14 |
| 2015 | 0.13 | -1.29 | -1.96 | -1.37 | -2.86 | -1.19 | -1.59 |
| 2016 | 0.51 | -0.07 | -0.71 | -1.16 | -2.47 | 0.12 | -0.30 |
| 2017 | 0.75 | 1.80 | 1.06 | 0.56 | -0.69 | 0.62 | 0.21 |
| 2018 | -1.29 | 1.04 | 0.46 | 1.66 | 0.29 | -0.90 | -1.30 |
| 2019 | -0.23 | 0.32 | -0.25 | -1.49 | -2.73 | -0.03 | -0.39 |
| 2020 | 0.18 | -0.36 | -0.84 | 0.99 | 0.03 | 0.58 | 0.28 |
| 2021 | 0.11 | 0.65 | 0.16 | -0.62 | -1.74 | 0.25 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.23

- Top 1% of name-days: 152% of the gross P&L (47% of the absolute contributions); top 10 names: -91%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.76% against 0.76%).
- Against the market: long side 0.59% a year (Sharpe 0.21), short side 0.25% (Sharpe 0.07; positive = its names lagged the market); long share 71%. Raw: long 8.39%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 126% | 0.96% | 0.73 | 0.16 |
| mid | 82% | 0.62% | 0.33 | 0.22 |
| high | -108% | -0.83% | -0.28 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.265% | 34.8% | 985 |
| AAPL@2004-01-02 | AAPL | -0.237% | -31.0% | 2517 |
| BA@2004-01-02 | BA | -0.233% | -30.5% | 2517 |
| ZM@2019-04-18 | ZM | -0.188% | -24.7% | 442 |
| GME@2004-01-02 | GME | 0.187% | 24.5% | 2285 |
| AMC@2013-12-18 | AMC | -0.183% | -24.0% | 1491 |
| AVII@2004-01-02 | SRPT | -0.163% | -21.4% | 2328 |
| JCP@2004-01-02 | JCP | 0.148% | 19.4% | 1385 |
| TCB@2004-01-02 |  | -0.147% | -19.2% | 2390 |
| TSLA@2010-06-29 | TSLA | -0.142% | -18.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.02399 | 95.2% | -2.2849% | -30.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.02586 | 68.6% | 1.7740% | 23.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.01699 | 92.6% | -1.5734% | -20.7% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.01561 | 73.9% | -1.1531% | -15.1% |  |
| 2021-03-04 | VUZI@2015-01-28 | VUZI | -0.04714 | -22.9% | 1.0795% | 14.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00991 | 103.9% | -1.0305% | -13.5% |  |
| 2020-03-18 | UAUA@2006-02-02 | UAL | 0.03082 | -30.3% | -0.9335% | -12.3% |  |
| 2020-09-01 | ZM@2019-04-18 | ZM | -0.02090 | 40.8% | -0.8524% | -11.2% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.02265 | 37.5% | 0.8488% | 11.1% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.02154 | -36.9% | 0.7949% | 10.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: 52% of the gross P&L (62% of the absolute contributions); top 10 names: 72%.
- Returns clipped at ±30%: gross Sharpe -0.27 (return a year -2.02% against -2.02%).
- Against the market: long side 0.93% a year (Sharpe 0.16), short side -2.88% (Sharpe -0.39; positive = its names lagged the market); long share -48%. Raw: long 8.80%, short -10.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | 0.29% | 0.09 | 0.19 |
| mid | -73% | 1.48% | 0.33 | 0.22 |
| high | 187% | -3.79% | -0.56 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BA@2004-01-02 | BA | -0.810% | 40.0% | 2384 |
| TSLA@2010-06-29 | TSLA | -0.808% | 39.9% | 2384 |
| AMZN@2004-01-02 | AMZN | 0.644% | -31.9% | 2384 |
| SGMO@2004-01-02 | SGMO | 0.549% | -27.1% | 1792 |
| SOLR@2008-07-24 |  | 0.541% | -26.8% | 476 |
| UAUA@2006-02-02 | UAL | -0.539% | 26.7% | 2384 |
| AVII@2004-01-02 | SRPT | -0.531% | 26.2% | 2214 |
| TWTR@2013-11-07 | TWTR | -0.507% | 25.1% | 1709 |
| FB@2012-05-18 | FB | 0.486% | -24.0% | 2053 |
| AMC@2013-12-18 | AMC | -0.478% | 23.6% | 1420 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.04998 | 95.2% | -4.7596% | 23.6% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | -0.11950 | -38.4% | 4.5878% | -22.7% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.08084 | 53.0% | 4.2831% | -21.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.05575 | 68.6% | 3.8250% | -18.9% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.05000 | 73.9% | -3.6927% | 18.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.03835 | 92.6% | -3.5517% | 17.6% |  |
| 2019-06-25 | WPI@2004-01-02 | AGN | -0.13563 | 25.4% | -3.4396% | 17.0% |  |
| 2012-08-21 | URBN@2004-01-02 | URBN | -0.18193 | 18.2% | -3.3152% | 16.4% |  |
| 2016-09-23 | TWTR@2013-11-07 | TWTR | -0.15290 | 21.4% | -3.2748% | 16.2% |  |
| 2012-09-24 | QSC@2004-01-02 | QCOR | 0.08415 | -36.7% | -3.0861% | 15.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.09 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **86,599**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
