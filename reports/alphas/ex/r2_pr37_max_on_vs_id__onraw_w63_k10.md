# r2_pr37_max_on_vs_id__onraw_w63_k10

Minus overnight MAX, 10 largest in 63 sessions.

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.68 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.50 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 82% / 12% / -25% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.39 |
| IC t-stat (Newey-West, 10 lags) | -1.25 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -1.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.27 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.00% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 0.31% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.04 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.41 | 0.00 |
| residual Sharpe after momentum and reversal | 0.68 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | -0.01 |
| rank IC x 100 | -0.09 | -0.29 |
| IC t-stat | -1.25 | -3.24 |
| P&L t-stat, gross, unsmoothed | 1.27 | 0.01 |
| Sharpe, gross, best-net half-life | 0.47 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | -0.38 |
| best-net half-life | 10 | 5 |
| style R² | 0.35 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.49 | **0.68** | -0.15 | 0.01 | 0.17 |
| unsmoothed (h0) | 0.41 | 0.51 | -0.13 | 0.04 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.12 | -0.30 | 0.14 | -0.00 | -0.05 | -0.47 | 0.06 | -0.02 | -0.07 | 0.08 | 0.09 | 0.16 | 0.08 | -0.06 | 0.35 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | 0.41 | -0.92% | 1.32% | 10.4% |
| 2 | -0.19 | 0.45 | -0.30% | 0.77% | 6.1% |
| 5 | -0.05 | 0.49 | -0.08% | 0.61% | 4.8% |
| 10 | -0.00 | 0.47 | -0.00% | 0.52% | 4.1% |
| 20 | -0.01 | 0.41 | -0.01% | 0.45% | 3.6% |
| 40 | -0.02 | 0.34 | -0.03% | 0.39% | 3.1% |
| 60 | -0.04 | 0.29 | -0.07% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.09 | -0.08 | -0.08 | -0.08 | -0.05 | -0.05 | -0.04 | -0.04 | -0.06 | -0.05 | -0.06 | -0.06 | -0.07 | -0.05 | -0.04 | -0.05 | -0.05 | -0.07 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 0.15 | -0.50 | 0.13 | -1.07 | 0.32 | -0.25 |
| 2013 | -0.20 | 0.16 | -0.49 | -0.43 | -1.61 | 0.30 | -0.27 |
| 2014 | -0.14 | 1.20 | 0.58 | 0.94 | -0.20 | 1.37 | 0.83 |
| 2015 | -0.43 | 0.76 | 0.15 | 0.38 | -0.75 | 0.79 | 0.26 |
| 2016 | -0.07 | 1.54 | 0.97 | 1.43 | 0.35 | 1.63 | 1.14 |
| 2017 | -0.29 | -0.53 | -1.10 | -0.57 | -1.61 | -0.58 | -1.07 |
| 2018 | 0.39 | 2.54 | 1.99 | 2.70 | 1.67 | 2.54 | 2.06 |
| 2019 | 0.20 | 1.04 | 0.43 | 0.61 | -0.54 | 1.26 | 0.73 |
| 2020 | 0.21 | 0.35 | -0.06 | 0.79 | 0.03 | 0.09 | -0.28 |
| 2021 | -0.48 | -1.53 | -1.98 | -1.46 | -2.30 | -1.95 | -2.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.49

- Top 1% of name-days: 82% of the gross P&L (12% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 0.77% against 0.78%).
- Against the market: long side 0.48% a year (Sharpe 0.56), short side 0.32% (Sharpe 0.30; positive = its names lagged the market); long share 60%. Raw: long 8.33%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.13% | 0.16 | 0.34 |
| mid | 52% | 0.41% | 0.48 | 0.34 |
| high | 31% | 0.24% | 0.29 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.080% | -10.2% | 2285 |
| TDSC@2004-01-02 | DDD | -0.042% | -5.3% | 2434 |
| OSTK@2004-01-02 | OSTK | -0.041% | -5.2% | 2181 |
| RUBI@2014-04-02 | MGNI | -0.034% | -4.4% | 944 |
| PBYI@2012-10-19 | PBYI | 0.033% | 4.3% | 1951 |
| CLB@2004-01-02 | CLB | -0.033% | -4.3% | 2517 |
| HIBB@2004-01-02 | HIBB | -0.032% | -4.1% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.030% | 3.9% | 1742 |
| STMP@2004-01-02 |  | 0.028% | 3.7% | 2475 |
| BWS@2004-01-02 | CAL | -0.027% | -3.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00087 | 295.4% | 0.2571% | 3.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00143 | 145.0% | -0.2069% | -2.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00144 | 134.8% | -0.1937% | -2.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00111 | 172.2% | -0.1918% | -2.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00105 | 171.6% | -0.1797% | -2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00073 | 230.9% | 0.1685% | 2.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00161 | 95.2% | -0.1536% | -2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00073 | 193.5% | -0.1414% | -1.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00114 | 121.7% | -0.1390% | -1.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00114 | 119.6% | -0.1364% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: 55% of the gross P&L (12% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.68% against 0.65%).
- Against the market: long side 0.37% a year (Sharpe 0.43), short side 0.31% (Sharpe 0.29; positive = its names lagged the market); long share 55%. Raw: long 8.22%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.07% | 0.08 | 0.34 |
| mid | 60% | 0.38% | 0.45 | 0.34 |
| high | 30% | 0.20% | 0.24 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.093% | -14.3% | 2285 |
| TDSC@2004-01-02 | DDD | -0.041% | -6.4% | 2434 |
| OSTK@2004-01-02 | OSTK | -0.038% | -5.9% | 2181 |
| PBYI@2012-10-19 | PBYI | 0.035% | 5.4% | 1951 |
| HIBB@2004-01-02 | HIBB | -0.035% | -5.4% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.034% | 5.2% | 1742 |
| AVII@2004-01-02 | SRPT | 0.030% | 4.7% | 2328 |
| RUBI@2014-04-02 | MGNI | -0.030% | -4.7% | 944 |
| TLRY@2018-07-19 | TLRY | -0.030% | -4.7% | 588 |
| CLB@2004-01-02 | CLB | -0.028% | -4.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00134 | 193.5% | -0.2600% | -4.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00085 | 295.4% | 0.2523% | 3.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00147 | 134.8% | -0.1976% | -3.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00135 | 145.0% | -0.1957% | -3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00104 | 171.6% | -0.1784% | -2.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00097 | 172.2% | -0.1663% | -2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00070 | 230.9% | 0.1607% | 2.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00172 | 92.7% | -0.1598% | -2.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00158 | 95.2% | -0.1504% | -2.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00118 | 121.7% | -0.1441% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.19 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **19,098**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
