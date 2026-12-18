# r2_nw4_overnight_news_gap_drift__h10

As main, held 10 sessions (longer hold; the event study drifts over 21).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.08** |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.10 / -0.33 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.17 / -0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 120% / 49% / 87% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.15 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0028 / -1.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.60 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -1.03 |
| annual return, net of 5 bps | -1.16% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / -0.42% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.08 | 0.00 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.36 | -0.23 |
| residual Sharpe after momentum and reversal | -0.10 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | -0.17 | -0.09 |
| rank IC x 100 | -0.05 | -0.09 |
| IC t-stat | -1.15 | -1.94 |
| P&L t-stat, gross, unsmoothed | -1.13 | -0.70 |
| Sharpe, gross, best-net half-life | -0.15 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.08 | **-0.10** | 0.08 | -0.01 | 0.01 |
| unsmoothed (h0) | -0.36 | -0.33 | 0.06 | -0.11 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.08 | 0.05 | 0.02 | 0.01 | 0.09 | 0.17 | -0.06 | 0.06 | 0.01 | -0.06 | -0.04 | -0.05 | -0.02 | 0.06 | 0.05 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | -0.36 | -8.23% | 5.44% | 43.2% |
| 2 | -0.70 | -0.10 | -3.99% | 3.15% | 25.0% |
| 5 | -0.60 | -0.08 | -2.73% | 2.12% | 16.8% |
| 10 | -0.62 | -0.16 | -2.26% | 1.41% | 11.2% |
| 20 | -0.63 | -0.24 | -1.88% | 0.92% | 7.3% |
| 40 | -0.52 | -0.18 | -1.35% | 0.63% | 5.0% |
| 60 | -0.47 | -0.15 | -1.16% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.03 | -0.02 | -0.04 | -0.00 | 0.06 | 0.06 | 0.05 | 0.05 | 0.05 | 0.08 | 0.01 | 0.01 | 0.00 | 0.00 | 0.01 | 0.01 | 0.01 | -0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | -0.84 | -1.54 | -1.22 | -2.29 | -0.48 | -0.85 |
| 2013 | -0.02 | 2.09 | 1.45 | 2.20 | 1.24 | 1.18 | 0.81 |
| 2014 | -0.40 | -2.70 | -3.37 | -1.68 | -2.68 | -1.55 | -1.84 |
| 2015 | 0.15 | -0.08 | -0.73 | -1.32 | -2.30 | 0.01 | -0.34 |
| 2016 | -0.26 | -0.86 | -1.34 | -1.53 | -2.20 | -1.57 | -1.90 |
| 2017 | -0.08 | 0.71 | 0.19 | 0.89 | 0.17 | 2.40 | 2.07 |
| 2018 | 0.09 | -0.17 | -0.66 | -0.33 | -1.18 | 0.35 | 0.02 |
| 2019 | -0.14 | -0.51 | -0.98 | -0.21 | -0.94 | -0.09 | -0.40 |
| 2020 | 0.06 | 1.10 | 0.70 | -0.36 | -1.08 | -1.28 | -1.56 |
| 2021 | 0.27 | -0.11 | -0.60 | -0.24 | -0.92 | 0.25 | -0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.08

- Top 1% of name-days: 120% of the gross P&L (49% of the absolute contributions); top 10 names: 87%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.75% against -0.36%).
- Against the market: long side -0.73% a year (Sharpe -0.18), short side 0.37% (Sharpe 0.08; positive = its names lagged the market); long share 201%. Raw: long 7.15%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -231% | 0.83% | 0.30 | 0.27 |
| mid | 101% | -0.36% | -0.12 | 0.34 |
| high | 230% | -0.83% | -0.33 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.289% | 79.9% | 2517 |
| ARIA@2004-01-02 |  | 0.243% | -67.3% | 1232 |
| MCRB@2015-06-26 | MCRB | 0.211% | -58.5% | 518 |
| RETA@2016-05-26 | RETA | 0.201% | -55.6% | 823 |
| AKS@2004-01-02 | AKS | -0.174% | 48.3% | 734 |
| ATRA@2014-10-16 | ATRA | -0.172% | 47.5% | 1455 |
| FSLR@2006-11-17 | FSLR | -0.168% | 46.6% | 2517 |
| ZONA@2004-01-02 | RPRX | -0.167% | 46.2% | 674 |
| ADXS@2013-10-17 | ADXS | -0.156% | 43.1% | 643 |
| ZYNE@2015-08-05 | ZYNE | 0.155% | -42.8% | 363 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.02878 | 51.7% | -1.4880% | 41.3% |  |
| 2016-11-03 | AAC@2014-10-02 | AAC | 0.02523 | -50.9% | -1.2847% | 35.6% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | -0.02989 | -41.8% | 1.2499% | -34.7% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.02589 | 45.5% | 1.1790% | -32.7% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.02576 | -44.4% | 1.1449% | -31.7% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.01624 | 69.6% | 1.1307% | -31.4% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.02719 | -40.7% | 1.1057% | -30.7% |  |
| 2020-11-04 | PRTA@2012-12-21 | PRTA | 0.04743 | 22.7% | 1.0771% | -29.9% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.02318 | 45.9% | -1.0643% | 29.5% |  |
| 2019-10-07 | AKCA@2017-07-14 | AKCA | -0.03054 | 31.3% | -0.9569% | 26.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.36

- Top 1% of name-days: 112% of the gross P&L (14% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe -0.41 (return a year -2.78% against -2.53%).
- Against the market: long side -2.93% a year (Sharpe -0.50), short side 0.38% (Sharpe 0.06; positive = its names lagged the market); long share 115%. Raw: long 5.03%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -44% | 1.12% | 0.25 | 0.27 |
| mid | 51% | -1.29% | -0.27 | 0.34 |
| high | 93% | -2.37% | -0.60 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 | ARIA | 0.515% | -20.3% | 307 |
| ALNY@2004-05-28 | ALNY | -0.436% | 17.2% | 313 |
| AVII@2004-01-02 | SRPT | -0.418% | 16.5% | 414 |
| NVAX@2004-01-02 | NVAX | -0.409% | 16.2% | 224 |
| RETA@2016-05-26 | RETA | 0.372% | -14.7% | 83 |
| ATRA@2014-10-16 | ATRA | -0.305% | 12.0% | 158 |
| ACOR@2006-02-10 | ACOR | -0.304% | 12.0% | 219 |
| PRTA@2012-12-21 | PRTA | 0.296% | -11.7% | 151 |
| GBT@2015-08-12 | GBT | -0.293% | 11.6% | 133 |
| NABI@2004-01-02 | VXRT | 0.281% | -11.1% | 58 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-03 | AAC@2014-10-02 | AAC | 0.04505 | -50.9% | -2.2934% | 9.1% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.04916 | 45.9% | -2.2566% | 8.9% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.03827 | 57.0% | 2.1813% | -8.6% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.03720 | 51.7% | -1.9234% | 7.6% |  |
| 2017-08-25 | ADMS@2014-04-10 | ADMS | 0.04439 | 40.1% | 1.7780% | -7.0% |  |
| 2020-10-30 | TCDA@2018-06-28 | TCDA | -0.06009 | 28.8% | -1.7327% | 6.8% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.03777 | 45.5% | 1.7202% | -6.8% |  |
| 2019-11-05 | EPZM@2013-05-31 | EPZM | 0.09284 | 18.5% | 1.7137% | -6.8% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | 0.03307 | -51.5% | -1.7020% | 6.7% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.02697 | 61.6% | 1.6618% | -6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.14 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **41,526**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
