# r2_xs11_unfiled_news_move__h20

As (ii), held 20 sessions.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.78 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.75 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 97% / 43% / -12% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 2.30 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0070 / 2.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.51 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | 2.54% |
| daily turnover | 16.3% |
| cost-model cost a year | 9.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.47% / 3.38% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.78 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.78 |
| residual Sharpe after momentum and reversal | 0.78 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.75 |
| rank IC x 100 | 0.10 | 0.11 |
| IC t-stat | 2.30 | 2.42 |
| P&L t-stat, gross, unsmoothed | 2.51 | 2.43 |
| Sharpe, gross, best-net half-life | 0.80 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.45 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.80 | **0.78** | -0.11 | 0.12 | 0.01 |
| unsmoothed (h0) | 0.80 | 0.76 | -0.09 | 0.16 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.07 | 0.03 | -0.06 | 0.04 | 0.06 | -0.08 | -0.06 | -0.03 | -0.05 | 0.06 | 0.07 | 0.04 | 0.03 | 0.03 | 0.02 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.28 | 0.80 | 1.92% | 3.34% | 26.5% |
| 2 | 0.42 | 0.80 | 2.54% | 2.05% | 16.3% |
| 5 | 0.25 | 0.59 | 1.36% | 1.53% | 12.1% |
| 10 | 0.08 | 0.40 | 0.38% | 1.13% | 9.0% |
| 20 | -0.03 | 0.26 | -0.10% | 0.80% | 6.4% |
| 40 | -0.02 | 0.25 | -0.06% | 0.58% | 4.6% |
| 60 | -0.01 | 0.25 | -0.02% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.13 | 0.11 | 0.11 | 0.10 | 0.08 | 0.09 | 0.05 | 0.05 | 0.03 | 0.04 | 0.06 | 0.07 | 0.07 | 0.12 | 0.07 | -0.01 | 0.01 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.34 | -0.17 | 0.60 | -0.12 | 0.34 | -0.17 |
| 2013 | -0.09 | -0.99 | -1.56 | -1.60 | -2.43 | -0.99 | -1.56 |
| 2014 | 0.43 | 0.93 | 0.42 | 1.41 | 0.73 | 0.93 | 0.42 |
| 2015 | 0.11 | 0.19 | -0.24 | 0.26 | -0.34 | 0.19 | -0.24 |
| 2016 | 0.32 | 1.19 | 0.86 | 0.47 | 0.01 | 1.19 | 0.86 |
| 2017 | -0.13 | 0.86 | 0.46 | 0.55 | -0.02 | 0.86 | 0.46 |
| 2018 | 0.13 | 0.97 | 0.59 | 0.98 | 0.46 | 0.97 | 0.59 |
| 2019 | 0.21 | 2.22 | 1.87 | 2.67 | 2.20 | 2.22 | 1.87 |
| 2020 | 0.05 | 0.73 | 0.45 | 0.68 | 0.31 | 0.73 | 0.45 |
| 2021 | -0.00 | 0.70 | 0.35 | 0.88 | 0.41 | 0.70 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.80

- Top 1% of name-days: 97% of the gross P&L (43% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 4.41% against 4.84%).
- Against the market: long side 1.47% a year (Sharpe 0.28), short side 3.38% (Sharpe 0.70; positive = its names lagged the market); long share 30%. Raw: long 8.66%, short -3.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.78% | 0.25 | 0.17 |
| mid | 16% | 0.78% | 0.19 | 0.28 |
| high | 68% | 3.28% | 0.83 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.503% | 10.4% | 586 |
| MNK@2013-07-01 | MNK | -0.478% | -9.9% | 1253 |
| PTLA@2013-05-22 | PTLA | -0.457% | -9.4% | 1190 |
| MDR@2004-01-02 | MDR | 0.369% | 7.6% | 349 |
| PTCT@2013-06-20 | PTCT | 0.308% | 6.4% | 1388 |
| RIMM@2004-01-02 | BB | -0.290% | -6.0% | 2304 |
| EPZM@2013-05-31 | EPZM | 0.288% | 5.9% | 1061 |
| FTCH@2018-09-21 | FTCH | -0.282% | -5.8% | 378 |
| APLS@2017-11-09 | APLS | -0.263% | -5.4% | 154 |
| ENDP@2004-01-02 | ENDP | -0.262% | -5.4% | 1379 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.03594 | 88.3% | 3.1750% | 6.6% |  |
| 2020-06-10 | TCO@2004-01-02 | TCO | 0.13337 | -20.1% | -2.6762% | -5.5% |  |
| 2020-01-10 | PTLA@2013-05-22 | PTLA | 0.05574 | -40.3% | -2.2484% | -4.7% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | 0.03056 | 58.5% | 1.7868% | 3.7% |  |
| 2020-06-23 | MYOV@2016-10-27 | MYOV | -0.11683 | 14.3% | -1.6709% | -3.5% |  |
| 2019-07-30 | MDR@2004-01-02 | MDR | -0.04568 | -35.3% | 1.6133% | 3.3% |  |
| 2020-09-23 | ACB@2018-10-23 | ACB | 0.05161 | -29.4% | -1.5158% | -3.1% |  |
| 2021-06-02 | NVAX@2004-01-02 | NVAX | 0.08141 | 17.8% | 1.4502% | 3.0% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.03436 | -41.8% | -1.4369% | -3.0% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | 0.02541 | 51.9% | 1.3178% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.80

- Top 1% of name-days: 53% of the gross P&L (14% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 5.00% against 5.51%).
- Against the market: long side 1.93% a year (Sharpe 0.34), short side 3.61% (Sharpe 0.68; positive = its names lagged the market); long share 35%. Raw: long 8.75%, short -3.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 1.32% | 0.37 | 0.17 |
| mid | 2% | 0.14% | 0.03 | 0.28 |
| high | 74% | 4.05% | 0.92 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | -0.616% | -11.2% | 235 |
| PTLA@2013-05-22 | PTLA | -0.575% | -10.4% | 140 |
| NVAX@2004-01-02 | NVAX | 0.501% | 9.1% | 144 |
| AVII@2004-01-02 | SRPT | -0.414% | -7.5% | 191 |
| NKTR@2004-01-02 | NKTR | 0.384% | 7.0% | 220 |
| APLS@2017-11-09 | APLS | -0.355% | -6.4% | 20 |
| EPZM@2013-05-31 | EPZM | 0.351% | 6.4% | 172 |
| CSIQ@2006-11-09 | CSIQ | 0.347% | 6.3% | 470 |
| ALDR@2014-05-08 | ALDR | 0.343% | 6.2% | 80 |
| MDR@2004-01-02 | MDR | 0.335% | 6.1% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.03796 | 88.3% | 3.3529% | 6.1% |  |
| 2020-01-10 | PTLA@2013-05-22 | PTLA | 0.08094 | -40.3% | -3.2649% | -5.9% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.03724 | 83.9% | 3.1240% | 5.7% |  |
| 2020-06-10 | TCO@2004-01-02 | TCO | 0.12838 | -20.1% | -2.5761% | -4.7% |  |
| 2019-08-09 | NKTR@2004-01-02 | NKTR | -0.06917 | -29.3% | 2.0233% | 3.7% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | 0.03364 | 58.5% | 1.9669% | 3.6% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.04573 | -41.8% | -1.9121% | -3.5% |  |
| 2021-06-02 | NVAX@2004-01-02 | NVAX | 0.09404 | 17.8% | 1.6752% | 3.0% |  |
| 2019-08-21 | CREE@2004-01-02 | CREE | -0.09877 | -15.8% | 1.5653% | 2.8% |  |
| 2020-09-08 | CODX@2017-07-12 | CODX | -0.03691 | 42.0% | -1.5498% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.03 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **16,676**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
