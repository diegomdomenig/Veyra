# r2_nw2_news_day_continuation__on

As main with x = g[k], the industry-adjusted overnight move of k over its own sigma63.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.00** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.11 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.02 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2059% / 24% / 5420% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.28 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -1.14 |
| annual return, net of 5 bps | -0.88% |
| daily turnover | 5.0% |
| cost-model cost a year | 2.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.26% / 0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.00 | -0.03 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.15 | -0.22 |
| residual Sharpe after momentum and reversal | -0.11 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | -0.06 |
| rank IC x 100 | 0.01 | -0.03 |
| IC t-stat | 0.28 | -0.79 |
| P&L t-stat, gross, unsmoothed | -0.49 | -0.71 |
| Sharpe, gross, best-net half-life | -0.00 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.00 | **-0.11** | 0.13 | 0.00 | 0.07 |
| unsmoothed (h0) | -0.15 | -0.09 | 0.01 | -0.16 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.13 | 0.01 | 0.04 | -0.02 | 0.07 | 0.25 | -0.01 | 0.07 | 0.05 | -0.07 | -0.08 | -0.07 | -0.00 | 0.08 | 0.09 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.55 | -0.15 | -11.38% | 10.02% | 79.5% |
| 2 | -1.13 | -0.11 | -5.58% | 4.79% | 38.0% |
| 5 | -0.95 | -0.14 | -3.51% | 2.76% | 21.9% |
| 10 | -0.81 | -0.15 | -2.40% | 1.70% | 13.5% |
| 20 | -0.67 | -0.14 | -1.67% | 1.06% | 8.4% |
| 40 | -0.47 | -0.03 | -1.05% | 0.73% | 5.8% |
| 60 | -0.40 | -0.00 | -0.88% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.03 | 0.04 | 0.02 | -0.04 | -0.00 | -0.05 | -0.05 | -0.05 | 0.01 | 0.05 | 0.05 | 0.06 | -0.04 | 0.01 | -0.08 | -0.01 | -0.03 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.11 | -0.34 | 0.54 | -1.33 | 0.11 | -0.34 |
| 2013 | -0.23 | 1.61 | 1.14 | -0.01 | -1.88 | 1.61 | 1.14 |
| 2014 | -0.02 | -1.05 | -1.45 | -0.42 | -2.20 | -1.05 | -1.45 |
| 2015 | -0.03 | 0.55 | 0.13 | -0.84 | -2.30 | 0.55 | 0.13 |
| 2016 | 0.06 | -1.57 | -2.02 | -1.44 | -2.80 | -1.57 | -2.02 |
| 2017 | 0.08 | 2.34 | 1.97 | 1.29 | 0.04 | 2.34 | 1.97 |
| 2018 | -0.14 | -0.49 | -0.91 | -0.40 | -1.81 | -0.49 | -0.91 |
| 2019 | -0.10 | 0.40 | -0.00 | -0.91 | -2.23 | 0.40 | -0.00 |
| 2020 | 0.20 | -1.14 | -1.47 | 0.68 | -0.49 | -1.14 | -1.47 |
| 2021 | 0.14 | -0.09 | -0.44 | -0.09 | -1.26 | -0.09 | -0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.00

- Top 1% of name-days: 2059% of the gross P&L (24% of the absolute contributions); top 10 names: 5420%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.05% against -0.01%).
- Against the market: long side -0.26% a year (Sharpe -0.11), short side 0.27% (Sharpe 0.12; positive = its names lagged the market); long share -1786%. Raw: long 7.59%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8083% | 0.43% | 0.32 | 0.27 |
| mid | -1899% | 0.10% | 0.07 | 0.34 |
| high | 10082% | -0.54% | -0.43 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.200% | 3766.3% | 1847 |
| DVAX@2004-02-19 | DVAX | 0.168% | -3148.8% | 915 |
| FCEL@2004-01-02 | FCEL | -0.129% | 2427.6% | 271 |
| AVRO@2018-06-21 | AVRO | -0.113% | 2130.1% | 336 |
| CLVS@2011-11-16 | CLVS | -0.094% | 1771.4% | 1852 |
| VRX@2004-01-02 | BHC | 0.085% | -1603.9% | 2517 |
| WFR@2004-01-02 | SUNE | -0.085% | 1592.0% | 578 |
| CLNE@2007-05-25 | CLNE | -0.083% | 1561.1% | 1130 |
| PRTA@2012-12-21 | PRTA | 0.082% | -1541.4% | 1893 |
| SAGE@2014-07-18 | SAGE | 0.082% | -1534.8% | 1581 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00322 | 295.4% | -0.9501% | 1787.2% |  |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | 0.06383 | 11.2% | 0.7135% | -1342.2% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | 0.02217 | -30.0% | -0.6648% | 1250.5% |  |
| 2019-09-23 | CPRX@2006-11-08 | CPRX | -0.03788 | -16.8% | 0.6351% | -1194.7% |  |
| 2020-04-02 | AVRO@2018-06-21 | AVRO | -0.06436 | 9.4% | -0.6072% | 1142.2% |  |
| 2020-04-06 | AVRO@2018-06-21 | AVRO | -0.05322 | 10.9% | -0.5791% | 1089.4% |  |
| 2020-11-05 | ACTY@2004-02-05 | PEIX | 0.01972 | 26.4% | 0.5209% | -979.9% |  |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | 0.01802 | 27.4% | 0.4937% | -928.7% |  |
| 2020-04-07 | AVRO@2018-06-21 | AVRO | -0.04586 | -10.2% | 0.4684% | -881.1% |  |
| 2020-04-06 | MX@2011-03-11 | MX | 0.06790 | 6.8% | 0.4597% | -864.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.15

- Top 1% of name-days: 110% of the gross P&L (19% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.78% against -1.11%).
- Against the market: long side -2.41% a year (Sharpe -0.40), short side 1.30% (Sharpe 0.23; positive = its names lagged the market); long share 217%. Raw: long 5.56%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -46% | 0.51% | 0.11 | 0.24 |
| mid | 113% | -1.25% | -0.25 | 0.31 |
| high | 33% | -0.36% | -0.09 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.694% | -62.6% | 56 |
| TSLA@2010-06-29 | TSLA | 0.455% | -41.0% | 899 |
| ACOR@2006-02-10 | ACOR | -0.401% | 36.2% | 217 |
| NABI@2004-01-02 | VXRT | 0.369% | -33.3% | 39 |
| ARCT@2017-11-16 | ARCT | -0.322% | 29.0% | 31 |
| ZFGN@2014-06-19 | ZFGN | -0.312% | 28.1% | 23 |
| SNTA@2007-02-06 | MDGL | 0.282% | -25.4% | 63 |
| NLNK@2011-11-11 | NLNK | 0.275% | -24.8% | 81 |
| ALLK@2018-07-19 | ALLK | -0.263% | 23.7% | 34 |
| HRTX@2014-01-23 | HRTX | -0.260% | 23.5% | 162 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.06820 | 57.0% | 3.8872% | -35.1% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.06315 | 45.9% | -2.8992% | 26.2% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.05057 | -50.7% | -2.5644% | 23.2% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.03259 | 73.9% | -2.4071% | 21.7% |  |
| 2019-08-02 | FLR@2004-01-02 | FLR | 0.07858 | -26.7% | -2.0949% | 18.9% |  |
| 2021-10-18 | RVNC@2014-02-06 | RVNC | 0.05103 | -39.2% | -1.9999% | 18.1% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | -0.08040 | 24.4% | -1.9589% | 17.7% |  |
| 2015-09-28 | HRTX@2014-01-23 | HRTX | 0.08209 | -23.5% | -1.9285% | 17.4% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | -0.09078 | 21.2% | -1.9255% | 17.4% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.03342 | 53.6% | 1.7919% | -16.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.04 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **24,110**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
