# r2_fq29_cash_backing_3y__q16

As the main score over 16 quarters (at least 8; variant c).

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.55 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.52 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 92% / 13% / 18% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.18 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.29 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 0.55% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 62% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.51 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.40 | 0.42 |
| residual Sharpe after momentum and reversal | 0.55 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.41 |
| rank IC x 100 | -0.02 | -0.14 |
| IC t-stat | -0.18 | -1.20 |
| P&L t-stat, gross, unsmoothed | 1.29 | 1.35 |
| Sharpe, gross, best-net half-life | 0.55 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.25 |
| best-net half-life | 20 | 20 |
| style R² | 0.31 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.57 | **0.55** | 0.14 | -0.04 | 0.12 |
| unsmoothed (h0) | 0.40 | 0.39 | 0.14 | -0.05 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.04 | 0.25 | -0.03 | -0.01 | 0.12 | 0.28 | 0.05 | 0.14 | -0.05 | -0.27 | -0.33 | -0.45 | -0.24 | 0.23 | 0.31 | 0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.40 | -0.49% | 1.06% | 8.4% |
| 2 | -0.21 | 0.39 | -0.41% | 0.93% | 7.4% |
| 5 | -0.02 | 0.52 | -0.04% | 0.77% | 6.1% |
| 10 | 0.23 | 0.57 | 0.42% | 0.40% | 3.2% |
| 20 | 0.26 | 0.55 | 0.48% | 0.28% | 2.2% |
| 40 | 0.24 | 0.52 | 0.43% | 0.27% | 2.1% |
| 60 | 0.21 | 0.50 | 0.37% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.04 | -0.05 | -0.06 | -0.05 | -0.06 | -0.07 | -0.05 | -0.04 | -0.03 | -0.02 | -0.01 | -0.00 | -0.01 | -0.01 | -0.02 | -0.04 | -0.03 | -0.01 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 1.02 | 0.57 | 1.09 | 0.60 | 1.02 | 0.58 |
| 2013 | -0.16 | -0.08 | -0.53 | -0.08 | -0.60 | -0.07 | -0.49 |
| 2014 | 0.40 | 1.97 | 1.59 | 1.78 | 1.27 | 1.98 | 1.65 |
| 2015 | 0.18 | 1.48 | 1.11 | 0.77 | 0.10 | 1.41 | 1.12 |
| 2016 | -0.16 | -0.27 | -0.60 | -1.12 | -1.79 | -0.40 | -0.64 |
| 2017 | 0.12 | 0.53 | 0.16 | 1.27 | 0.45 | 0.63 | 0.35 |
| 2018 | 0.20 | 1.20 | 0.84 | 0.94 | 0.17 | 1.22 | 0.94 |
| 2019 | -0.40 | -0.49 | -0.91 | -0.47 | -1.35 | -0.61 | -0.94 |
| 2020 | -0.36 | 0.25 | -0.01 | 0.30 | -0.20 | 0.25 | 0.03 |
| 2021 | -0.11 | 0.76 | 0.37 | 0.33 | -0.49 | 0.72 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.57

- Top 1% of name-days: 92% of the gross P&L (13% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.94% against 1.07%).
- Against the market: long side 0.50% a year (Sharpe 0.29), short side 0.59% (Sharpe 0.41; positive = its names lagged the market); long share 46%. Raw: long 8.36%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.18% | -0.17 | 0.33 |
| mid | 57% | 0.61% | 0.63 | 0.34 |
| high | 60% | 0.64% | 0.82 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.074% | 6.9% | 2517 |
| TTD@2016-09-21 | TTD | -0.069% | -6.4% | 1039 |
| ZGNX@2010-11-23 | ZGNX | -0.064% | -6.0% | 1574 |
| ADPT@2014-06-25 | ADPT | 0.055% | 5.1% | 420 |
| SPWRA@2008-09-30 | SPWR | 0.054% | 5.0% | 2322 |
| IMMU@2004-01-02 |  | 0.052% | 4.9% | 909 |
| PANW@2012-07-20 | PANW | 0.048% | 4.5% | 2081 |
| W@2014-10-02 | W | 0.046% | 4.3% | 1543 |
| ITMN@2004-01-02 |  | -0.043% | -4.0% | 538 |
| BCEI@2011-12-15 |  | 0.043% | 4.0% | 1515 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00133 | 281.1% | 0.3751% | 3.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00203 | 172.2% | -0.3499% | -3.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00153 | 199.7% | -0.3056% | -2.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00145 | 170.8% | -0.2482% | -2.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00142 | 168.1% | 0.2392% | 2.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00078 | 295.4% | 0.2318% | 2.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00154 | 130.4% | -0.2008% | -1.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00184 | 97.6% | -0.1798% | -1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00115 | 151.2% | 0.1746% | 1.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00186 | -92.8% | 0.1728% | 1.6% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: 88% of the gross P&L (14% of the absolute contributions); top 10 names: -44%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.69% against 0.82%).
- Against the market: long side 0.15% a year (Sharpe 0.07), short side 0.69% (Sharpe 0.41; positive = its names lagged the market); long share 18%. Raw: long 8.00%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -37% | -0.30% | -0.25 | 0.34 |
| mid | 60% | 0.49% | 0.45 | 0.34 |
| high | 77% | 0.63% | 0.72 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TTD@2016-09-21 | TTD | -0.093% | -11.4% | 972 |
| ADPT@2014-06-25 | ADPT | 0.093% | 11.3% | 420 |
| BOOT@2014-10-30 | BOOT | -0.067% | -8.1% | 1311 |
| ZGNX@2010-11-23 | ZGNX | -0.066% | -8.0% | 1239 |
| RUN@2015-08-05 | RUN | -0.065% | -7.9% | 1202 |
| STRP@2013-08-01 | STRP | 0.060% | 7.3% | 551 |
| LTHM@2018-10-11 | LTHM | -0.060% | -7.3% | 541 |
| FLGT@2016-09-29 | FLGT | -0.058% | -7.0% | 355 |
| ACMR@2017-11-03 | ACMR | -0.056% | -6.8% | 464 |
| RETA@2016-05-26 | RETA | -0.053% | -6.5% | 768 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00352 | 130.4% | -0.4584% | -5.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00149 | 281.1% | 0.4197% | 5.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00141 | 295.4% | 0.4154% | 5.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00227 | 172.2% | -0.3906% | -4.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00213 | 146.0% | -0.3106% | -3.8% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | -0.00459 | 65.4% | -0.3002% | -3.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00150 | 199.7% | -0.2992% | -3.7% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00402 | -68.0% | 0.2732% | 3.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00178 | 151.2% | 0.2690% | 3.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00157 | 170.8% | -0.2680% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | 0.06 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **51,830**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
