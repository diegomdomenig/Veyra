# r2_pr37_max_on_vs_id__tot

As the main one, both pieces over the total 63-session std (one scale).

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.45 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.70 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1% / 12% / 0% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 1.85 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 7.6% |
| cost-model cost a year | 2.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 0.65% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.38 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.51 | 0.33 |
| residual Sharpe after momentum and reversal | 0.45 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.41 |
| rank IC x 100 | 0.18 | 0.06 |
| IC t-stat | 1.85 | 0.53 |
| P&L t-stat, gross, unsmoothed | 1.35 | 0.97 |
| Sharpe, gross, best-net half-life | 0.54 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.03 |
| best-net half-life | 10 | 20 |
| style R² | 0.40 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.62 | **0.45** | -0.11 | 0.23 | 0.22 |
| unsmoothed (h0) | 0.51 | 0.07 | -0.05 | 0.42 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.06 | -0.34 | 0.04 | 0.05 | 0.08 | -0.33 | -0.26 | -0.12 | -0.09 | 0.23 | 0.25 | 0.33 | 0.22 | -0.13 | 0.40 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | 0.51 | -1.79% | 2.81% | 22.3% |
| 2 | -0.19 | 0.61 | -0.42% | 1.55% | 12.3% |
| 5 | -0.05 | 0.62 | -0.11% | 1.18% | 9.4% |
| 10 | -0.02 | 0.54 | -0.05% | 0.96% | 7.6% |
| 20 | -0.07 | 0.38 | -0.17% | 0.78% | 6.2% |
| 40 | -0.16 | 0.19 | -0.40% | 0.64% | 5.0% |
| 60 | -0.23 | 0.08 | -0.60% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.18 | 0.20 | 0.21 | 0.21 | 0.18 | 0.15 | 0.15 | 0.15 | 0.11 | 0.12 | 0.06 | 0.04 | 0.06 | 0.08 | 0.08 | 0.04 | 0.02 | -0.01 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 1.86 | 0.78 | 1.27 | -1.10 | 2.05 | 1.19 |
| 2013 | 0.16 | -0.82 | -1.87 | -0.42 | -2.95 | -0.88 | -1.69 |
| 2014 | 0.62 | 1.37 | 0.33 | 1.38 | -0.84 | 1.12 | 0.30 |
| 2015 | 0.10 | 1.55 | 0.59 | 1.04 | -1.05 | 1.56 | 0.78 |
| 2016 | 0.68 | 1.19 | 0.35 | 1.31 | -0.43 | 0.93 | 0.24 |
| 2017 | 0.34 | -0.67 | -1.65 | -0.25 | -2.37 | -0.72 | -1.51 |
| 2018 | -0.66 | -1.03 | -1.74 | -1.46 | -3.16 | -0.87 | -1.42 |
| 2019 | 0.26 | 1.23 | 0.39 | 0.77 | -1.13 | 0.63 | -0.05 |
| 2020 | 0.07 | 0.86 | 0.53 | 1.04 | 0.51 | 0.76 | 0.45 |
| 2021 | -0.02 | 1.08 | 0.47 | 0.47 | -0.73 | 1.21 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.62

- Top 1% of name-days: -1% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.47% against 1.32%).
- Against the market: long side 0.70% a year (Sharpe 0.69), short side 0.68% (Sharpe 0.52; positive = its names lagged the market); long share 51%. Raw: long 8.52%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 0.85% | 0.89 | 0.34 |
| mid | 31% | 0.41% | 0.42 | 0.34 |
| high | 5% | 0.07% | 0.06 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.051% | -3.9% | 2014 |
| TGI@2004-01-02 | TGI | 0.042% | 3.2% | 2517 |
| SRNE@2013-10-25 | SRNE | 0.039% | 3.0% | 885 |
| CODX@2017-07-12 | CODX | 0.035% | 2.6% | 442 |
| PTCT@2013-06-20 | PTCT | 0.034% | 2.6% | 1826 |
| LXU@2004-01-02 | LXU | -0.034% | -2.6% | 1592 |
| STM@2004-01-02 | STM | 0.034% | 2.6% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.034% | -2.5% | 2181 |
| WTW@2004-01-02 | WW | -0.033% | -2.5% | 2411 |
| ADS@2004-01-02 | ADS | -0.028% | -2.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00143 | 281.1% | -0.4007% | -3.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00112 | 172.2% | -0.1935% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00093 | 193.5% | -0.1796% | -1.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00168 | 87.7% | -0.1478% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00081 | 171.6% | 0.1392% | 1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00086 | 151.2% | 0.1296% | 1.0% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00190 | 65.2% | -0.1237% | -0.9% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00199 | 60.8% | -0.1208% | -0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00101 | 110.5% | 0.1120% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00047 | 230.9% | -0.1076% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: -11% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.47% against 1.27%).
- Against the market: long side 0.72% a year (Sharpe 0.59), short side 0.61% (Sharpe 0.42; positive = its names lagged the market); long share 54%. Raw: long 8.55%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.62% | 0.61 | 0.34 |
| mid | 48% | 0.61% | 0.58 | 0.34 |
| high | 3% | 0.03% | 0.03 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.049% | -3.8% | 2014 |
| TGI@2004-01-02 | TGI | 0.039% | 3.0% | 2517 |
| SRNE@2013-10-25 | SRNE | 0.037% | 2.9% | 885 |
| OSTK@2004-01-02 | OSTK | -0.036% | -2.8% | 2181 |
| PTCT@2013-06-20 | PTCT | 0.030% | 2.4% | 1826 |
| CWEI@2004-01-02 |  | -0.028% | -2.2% | 1340 |
| VSTO@2015-02-10 | VSTO | 0.028% | 2.2% | 1491 |
| LXU@2004-01-02 | LXU | -0.028% | -2.2% | 1592 |
| ADS@2004-01-02 | ADS | -0.027% | -2.1% | 2517 |
| STM@2004-01-02 | STM | 0.025% | 2.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00132 | 281.1% | -0.3707% | -2.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00122 | 172.2% | -0.2102% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00095 | 193.5% | -0.1831% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00073 | 230.9% | -0.1680% | -1.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00144 | 87.7% | -0.1264% | -1.0% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00146 | -85.4% | 0.1242% | 1.0% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00039 | 295.4% | -0.1162% | -0.9% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00189 | 60.8% | -0.1149% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00067 | 171.6% | 0.1142% | 0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00118 | 95.2% | -0.1121% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.20 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **18,566**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
