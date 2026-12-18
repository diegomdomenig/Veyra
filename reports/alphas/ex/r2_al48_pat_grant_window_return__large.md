# r2_al48_pat_grant_window_return__large

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 26 weeks; E_pat names in the upper half of the universe by dollar volume only.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.07 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.26 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -122% / 12% / 90% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 3.37 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | 0.0047 / 3.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.35 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.32% / -1.48% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 21% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.14 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.10 | -0.02 |
| residual Sharpe after momentum and reversal | 0.07 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.10 |
| rank IC x 100 | 0.47 | 0.43 |
| IC t-stat | 3.37 | 2.59 |
| P&L t-stat, gross, unsmoothed | 0.35 | -0.06 |
| Sharpe, gross, best-net half-life | 0.29 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | -0.03 |
| best-net half-life | 40 | 40 |
| style R² | 0.45 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.29 | **0.07** | 0.42 | -0.02 | 0.45 |
| unsmoothed (h0) | 0.10 | 0.01 | 0.35 | -0.11 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.11 | 0.13 | 0.06 | -0.04 | -0.02 | 0.63 | 0.02 | 0.24 | 0.15 | -0.30 | -0.21 | -0.25 | -0.16 | 0.18 | 0.45 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.10 | -0.93% | 0.96% | 7.6% |
| 2 | -0.21 | 0.12 | -0.57% | 0.65% | 5.2% |
| 5 | -0.08 | 0.20 | -0.22% | 0.52% | 4.1% |
| 10 | -0.03 | 0.22 | -0.09% | 0.44% | 3.5% |
| 20 | 0.05 | 0.28 | 0.15% | 0.39% | 3.1% |
| 40 | 0.07 | 0.29 | 0.20% | 0.35% | 2.8% |
| 60 | 0.01 | 0.22 | 0.02% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.48 | 0.49 | 0.50 | 0.51 | 0.51 | 0.52 | 0.53 | 0.54 | 0.54 | 0.56 | 0.54 | 0.53 | 0.55 | 0.56 | 0.55 | 0.56 | 0.54 | 0.56 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 0.39 | 0.17 | -0.04 | -0.54 | 0.39 | 0.17 |
| 2013 | 0.76 | 1.69 | 1.38 | 1.25 | 0.64 | 1.69 | 1.38 |
| 2014 | 0.62 | 0.71 | 0.44 | 1.72 | 1.11 | 0.71 | 0.44 |
| 2015 | 0.93 | 0.20 | -0.03 | 1.10 | 0.61 | 0.20 | -0.03 |
| 2016 | -0.39 | -0.10 | -0.36 | -1.23 | -1.80 | -0.10 | -0.36 |
| 2017 | 0.24 | 0.41 | 0.17 | -0.53 | -1.02 | 0.41 | 0.17 |
| 2018 | 1.09 | 0.87 | 0.68 | 0.98 | 0.60 | 0.87 | 0.68 |
| 2019 | 0.42 | -1.49 | -1.68 | -1.75 | -2.19 | -1.49 | -1.68 |
| 2020 | 0.38 | 0.65 | 0.48 | -0.09 | -0.39 | 0.65 | 0.48 |
| 2021 | 0.35 | 0.14 | -0.09 | 0.25 | -0.17 | 0.14 | -0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.29

- Top 1% of name-days: -122% of the gross P&L (12% of the absolute contributions); top 10 names: 90%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.72% against 0.80%).
- Against the market: long side 2.32% a year (Sharpe 0.64), short side -1.48% (Sharpe -0.55; positive = its names lagged the market); long share 275%. Raw: long 10.14%, short -9.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | -0.18% | -0.78 | 0.00 |
| mid | 52% | 0.42% | 0.29 | 0.30 |
| high | 71% | 0.57% | 0.25 | 0.70 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SQ@2015-11-19 | SQ | 0.177% | 22.0% | 1278 |
| AVII@2004-01-02 | SRPT | 0.165% | 20.5% | 2307 |
| MNK@2013-07-01 | MNK | -0.139% | -17.3% | 1301 |
| NVDA@2004-01-02 | NVDA | 0.120% | 14.9% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.116% | 14.4% | 653 |
| MYGN@2004-01-02 | MYGN | -0.114% | -14.1% | 1824 |
| TDSC@2004-01-02 | DDD | 0.106% | 13.2% | 1984 |
| TSLA@2010-06-29 | TSLA | 0.103% | 12.9% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.095% | 11.8% | 1902 |
| AFFY@2006-12-15 | AFFY | 0.095% | 11.8% | 202 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00462 | 199.7% | 0.9232% | 11.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00838 | 68.6% | 0.5752% | 7.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00462 | -85.4% | 0.3947% | 4.9% | yes |
| 2012-10-17 | CYMI@2004-01-02 | CYMI | 0.00757 | 49.4% | 0.3737% | 4.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00322 | 112.2% | -0.3611% | -4.5% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00534 | 62.5% | 0.3338% | 4.2% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | 0.00581 | 55.9% | 0.3249% | 4.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00227 | 140.1% | 0.3182% | 4.0% |  |
| 2019-08-14 | MYGN@2004-01-02 | MYGN | 0.00706 | -42.8% | -0.3017% | -3.8% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | 0.00491 | 59.0% | 0.2893% | 3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: -447% of the gross P&L (11% of the absolute contributions); top 10 names: 101%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.18% against 0.28%).
- Against the market: long side 2.00% a year (Sharpe 0.55), short side -1.71% (Sharpe -0.63; positive = its names lagged the market); long share 684%. Raw: long 9.84%, short -9.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 9% | 0.02% | 0.02 | 0.25 |
| high | 91% | 0.26% | 0.11 | 0.75 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.205% | 73.0% | 2225 |
| MNK@2013-07-01 | MNK | -0.140% | -50.0% | 1284 |
| SQ@2015-11-19 | SQ | 0.134% | 47.7% | 1278 |
| MU@2004-01-02 | MU | 0.110% | 39.2% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.107% | -38.2% | 1250 |
| HZNP@2011-07-28 | HZNP | 0.091% | 32.4% | 1593 |
| QCOM@2004-01-02 | QCOM | -0.085% | -30.2% | 2517 |
| ARRY@2004-01-02 |  | -0.079% | -28.1% | 638 |
| NVDA@2004-01-02 | NVDA | 0.077% | 27.5% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.077% | 27.3% | 1783 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00449 | 199.7% | 0.8975% | 32.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00813 | 68.6% | 0.5580% | 19.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00331 | 112.2% | -0.3708% | -13.2% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | 0.00572 | 59.0% | 0.3373% | 12.0% |  |
| 2019-08-14 | MYGN@2004-01-02 | MYGN | 0.00717 | -42.8% | -0.3067% | -11.0% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00551 | 54.5% | -0.3001% | -10.7% |  |
| 2014-02-11 | BLOX@2012-04-20 | BLOX | -0.00606 | -48.1% | 0.2917% | 10.4% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00430 | 67.6% | -0.2904% | -10.4% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00469 | 57.2% | -0.2685% | -9.6% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00362 | 73.9% | 0.2670% | 9.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.15 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **44,438**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
