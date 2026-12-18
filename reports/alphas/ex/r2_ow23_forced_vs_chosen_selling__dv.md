# r2_ow23_forced_vs_chosen_selling__dv

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); trades over 63 sessions of dollar volume (variant e).

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.21** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.31 / -0.27 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.17 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -76% / 15% / 12% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.53 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.72 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | -0.74 |
| Sharpe, net of the cost model ($100M) | -1.22 |
| annual return, net of 5 bps | -0.98% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.13% / -0.19% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.21 | -0.23 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.22 | -0.27 |
| residual Sharpe after momentum and reversal | -0.31 | -0.37 |
| Sharpe, gross, returns clipped at ±30% | -0.17 | -0.21 |
| rank IC x 100 | 0.08 | -0.08 |
| IC t-stat | 1.53 | -1.17 |
| P&L t-stat, gross, unsmoothed | -0.72 | -0.82 |
| Sharpe, gross, best-net half-life | -0.24 | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 | -0.59 |
| best-net half-life | 20 | 60 |
| style R² | 0.11 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.21 | **-0.31** | 0.05 | 0.01 | 0.03 |
| unsmoothed (h0) | -0.22 | -0.27 | 0.05 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.04 | -0.07 | 0.07 | -0.08 | 0.07 | 0.18 | -0.07 | 0.07 | 0.13 | -0.06 | 0.03 | 0.02 | 0.14 | 0.05 | 0.11 | -1.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.05 | -0.22 | -1.40% | 0.86% | 6.8% |
| 2 | -0.90 | -0.25 | -1.19% | 0.62% | 4.9% |
| 5 | -0.81 | -0.22 | -1.07% | 0.53% | 4.2% |
| 10 | -0.75 | -0.21 | -0.99% | 0.47% | 3.7% |
| 20 | -0.73 | -0.24 | -0.98% | 0.41% | 3.3% |
| 40 | -0.74 | -0.29 | -0.99% | 0.35% | 2.8% |
| 60 | -0.76 | -0.33 | -1.03% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.07 | 0.08 | 0.09 | 0.09 | 0.10 | 0.11 | 0.12 | 0.13 | 0.14 | 0.14 | 0.15 | 0.15 | 0.14 | 0.14 | 0.13 | 0.12 | 0.14 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | -0.28 | -0.93 | -0.21 | -1.24 | -0.28 | -0.86 |
| 2013 | 0.22 | 0.77 | 0.01 | 1.31 | 0.08 | 0.70 | -0.01 |
| 2014 | 0.04 | 0.02 | -0.61 | -0.46 | -1.40 | -0.02 | -0.59 |
| 2015 | 0.28 | 0.83 | 0.16 | 0.77 | -0.21 | 0.30 | -0.32 |
| 2016 | -0.28 | -1.98 | -2.53 | -1.55 | -2.43 | -1.93 | -2.44 |
| 2017 | 0.33 | 0.17 | -0.40 | 0.25 | -0.64 | 0.22 | -0.31 |
| 2018 | -0.21 | -1.06 | -1.73 | -0.50 | -1.50 | -1.59 | -2.22 |
| 2019 | 0.18 | 0.58 | 0.02 | 0.46 | -0.40 | 0.51 | -0.02 |
| 2020 | 0.06 | -0.23 | -0.59 | -0.81 | -1.36 | 0.02 | -0.31 |
| 2021 | 0.02 | -0.49 | -0.98 | -0.48 | -1.21 | -0.35 | -0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.21

- Top 1% of name-days: -76% of the gross P&L (15% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.21% against -0.28%).
- Against the market: long side -0.08% a year (Sharpe -0.09), short side -0.20% (Sharpe -0.23; positive = its names lagged the market); long share 30%. Raw: long 7.78%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | -0.06% | -0.07 | 0.38 |
| mid | -60% | 0.17% | 0.17 | 0.34 |
| high | 138% | -0.38% | -0.63 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NNBR@2004-02-06 | NNBR | 0.047% | -17.1% | 1153 |
| ZGNX@2010-11-23 | ZGNX | 0.045% | -16.3% | 1574 |
| ICPT@2012-10-11 | ICPT | -0.040% | 14.4% | 2014 |
| DDS@2004-01-02 | DDS | 0.034% | -12.4% | 2517 |
| ATI@2004-01-02 | ATI | -0.033% | 11.8% | 2517 |
| TROX@2012-06-18 | TROX | -0.031% | 11.3% | 1658 |
| STNE@2018-10-25 | STNE | -0.028% | 10.3% | 545 |
| QDEL@2004-01-02 | QDEL | -0.028% | 10.1% | 2517 |
| CAP@2007-05-16 |  | 0.027% | -10.0% | 1027 |
| DRNA@2014-01-30 |  | -0.027% | 9.8% | 756 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00155 | 281.1% | -0.4371% | 15.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00248 | -89.9% | 0.2225% | -8.1% | yes |
| 2012-05-31 | END@2004-06-15 | END | 0.00295 | 70.5% | 0.2080% | -7.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00207 | 99.8% | 0.2065% | -7.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00115 | 172.2% | 0.1983% | -7.2% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00213 | 81.6% | -0.1738% | 6.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00141 | 119.6% | -0.1684% | 6.1% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00230 | 71.5% | 0.1645% | -6.0% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00243 | 65.2% | -0.1582% | 5.8% |  |
| 2020-05-11 | MYOK@2015-10-29 | MYOK | 0.00267 | 58.6% | 0.1566% | -5.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: -71% of the gross P&L (16% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.27% against -0.29%).
- Against the market: long side -0.19% a year (Sharpe -0.19), short side -0.11% (Sharpe -0.12; positive = its names lagged the market); long share 64%. Raw: long 7.67%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | 0.03% | 0.03 | 0.38 |
| mid | -48% | 0.14% | 0.15 | 0.34 |
| high | 158% | -0.46% | -0.76 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NNBR@2004-02-06 | NNBR | 0.046% | -15.9% | 1153 |
| ZGNX@2010-11-23 | ZGNX | 0.041% | -14.3% | 1574 |
| ATRA@2014-10-16 | ATRA | 0.037% | -12.7% | 1574 |
| UCTT@2004-03-25 | UCTT | -0.033% | 11.2% | 1196 |
| MXWL@2004-01-02 | MXWL | -0.032% | 11.1% | 901 |
| ICPT@2012-10-11 | ICPT | -0.032% | 11.0% | 2014 |
| DDS@2004-01-02 | DDS | 0.032% | -10.9% | 2517 |
| BOLD@2016-07-20 |  | 0.032% | -10.9% | 484 |
| BPOP@2004-01-02 | BPOP | 0.030% | -10.4% | 2412 |
| ATI@2004-01-02 | ATI | -0.030% | 10.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00149 | 281.1% | -0.4194% | 14.5% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00251 | -89.9% | 0.2255% | -7.8% | yes |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00210 | 106.0% | 0.2221% | -7.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00217 | 99.8% | 0.2165% | -7.5% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00231 | 81.6% | -0.1881% | 6.5% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00249 | 70.5% | 0.1754% | -6.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00102 | 172.2% | 0.1749% | -6.0% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00243 | 71.5% | 0.1735% | -6.0% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00237 | 72.9% | 0.1728% | -6.0% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00250 | 65.2% | -0.1626% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.08 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **23,774**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
