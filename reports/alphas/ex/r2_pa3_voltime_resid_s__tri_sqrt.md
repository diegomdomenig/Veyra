# r2_pa3_voltime_resid_s__tri_sqrt

The __tri kernel on returns x (Vbar / dv)^0.5 clipped to [1/3, 3].

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.46** |
| Sharpe, gross, unsmoothed | 1.31 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.25 / 1.05 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.53 / 1.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 12% / 8% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.39 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.17 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | 0.64% |
| daily turnover | 9.0% |
| cost-model cost a year | 2.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 1.21% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.46 | 1.31 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.31 | 1.21 |
| residual Sharpe after momentum and reversal | 1.25 | 1.17 |
| Sharpe, gross, returns clipped at ±30% | 1.53 | 1.38 |
| rank IC x 100 | 0.12 | 0.11 |
| IC t-stat | 1.39 | 1.32 |
| P&L t-stat, gross, unsmoothed | 3.17 | 3.09 |
| Sharpe, gross, best-net half-life | 1.23 | 1.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.42 |
| best-net half-life | 10 | 10 |
| style R² | 0.27 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.46 | **1.25** | -0.01 | 0.25 | 0.31 |
| unsmoothed (h0) | 1.31 | 1.05 | -0.00 | 0.30 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.30 | -0.01 | -0.10 | 0.06 | 0.17 | -0.10 | -0.41 | 0.03 | -0.21 | 0.09 | 0.16 | 0.13 | 0.12 | -0.02 | 0.27 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.09 | 1.31 | -1.96% | 4.08% | 32.4% |
| 2 | 0.17 | 1.46 | 0.28% | 1.89% | 15.0% |
| 5 | 0.38 | 1.39 | 0.61% | 1.37% | 10.8% |
| 10 | 0.39 | 1.23 | 0.64% | 1.13% | 9.0% |
| 20 | 0.35 | 1.06 | 0.61% | 0.98% | 7.8% |
| 40 | 0.30 | 0.88 | 0.56% | 0.86% | 6.9% |
| 60 | 0.25 | 0.77 | 0.52% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.15 | 0.18 | 0.18 | 0.16 | 0.14 | 0.13 | 0.12 | 0.11 | 0.13 | 0.13 | 0.08 | 0.08 | 0.03 | 0.04 | 0.04 | 0.03 | -0.02 | -0.02 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 1.47 | -0.42 | 1.15 | -2.82 | 2.11 | 1.00 |
| 2013 | 0.28 | 1.25 | -1.04 | 1.44 | -3.16 | 0.50 | -0.99 |
| 2014 | 0.34 | 0.94 | -0.80 | 1.01 | -2.39 | -0.18 | -1.23 |
| 2015 | 0.13 | 1.71 | -0.09 | 1.96 | -1.66 | 0.00 | -1.08 |
| 2016 | -0.09 | 0.84 | -0.76 | 0.45 | -2.75 | 1.50 | 0.48 |
| 2017 | 0.40 | 2.36 | 0.32 | 2.28 | -2.09 | 2.88 | 1.64 |
| 2018 | 0.29 | 2.00 | 0.40 | 2.75 | -0.45 | 0.79 | -0.26 |
| 2019 | -0.42 | 0.09 | -1.67 | -0.60 | -4.23 | 0.94 | -0.14 |
| 2020 | 0.11 | 1.73 | 1.11 | 1.62 | 0.56 | 1.50 | 1.08 |
| 2021 | 0.17 | 3.03 | 1.86 | 2.43 | 0.21 | 2.81 | 1.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.46

- Top 1% of name-days: 53% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.53 (return a year 2.43% against 2.41%).
- Against the market: long side 1.14% a year (Sharpe 1.28), short side 1.27% (Sharpe 1.45; positive = its names lagged the market); long share 47%. Raw: long 9.02%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.69% | 0.74 | 0.34 |
| mid | 39% | 0.93% | 1.15 | 0.33 |
| high | 33% | 0.80% | 1.00 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.040% | 1.7% | 2054 |
| TGI@2004-01-02 | TGI | 0.036% | 1.5% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.028% | 1.2% | 2331 |
| ICPT@2012-10-11 | ICPT | -0.028% | -1.2% | 2013 |
| SEDG@2015-03-26 | SEDG | 0.027% | 1.1% | 1449 |
| WATT@2014-03-28 | WATT | 0.027% | 1.1% | 669 |
| HRTX@2014-01-23 | HRTX | 0.027% | 1.1% | 1616 |
| SMTC@2004-01-02 | SMTC | 0.026% | 1.1% | 2517 |
| PRTA@2012-12-21 | PRTA | -0.025% | -1.0% | 1911 |
| WRLD@2004-01-02 | WRLD | 0.025% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00103 | 281.1% | -0.2899% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1508% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00099 | 151.2% | -0.1503% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00105 | 130.4% | 0.1364% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00077 | 168.1% | 0.1294% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00067 | 193.5% | -0.1290% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00106 | 119.6% | 0.1266% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00088 | 140.1% | 0.1234% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00105 | 112.2% | -0.1180% | -0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00114 | 92.6% | -0.1054% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.31

- Top 1% of name-days: 59% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.39 (return a year 2.41% against 2.36%).
- Against the market: long side 1.21% a year (Sharpe 1.26), short side 1.16% (Sharpe 1.23; positive = its names lagged the market); long share 51%. Raw: long 9.09%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.64% | 0.68 | 0.34 |
| mid | 36% | 0.85% | 1.03 | 0.33 |
| high | 37% | 0.87% | 1.03 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.036% | 1.5% | 2050 |
| TGI@2004-01-02 | TGI | 0.034% | 1.4% | 2517 |
| WATT@2014-03-28 | WATT | 0.029% | 1.2% | 669 |
| SPWRA@2008-09-30 | SPWR | 0.029% | 1.2% | 2331 |
| LL@2007-11-09 | LL | 0.026% | 1.1% | 2075 |
| SNTA@2007-02-06 | MDGL | 0.026% | 1.1% | 1319 |
| SNCR@2006-06-15 | SNCR | -0.026% | -1.1% | 1602 |
| TEX@2004-01-02 | TEX | 0.025% | 1.1% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.025% | -1.0% | 2009 |
| SEDG@2015-03-26 | SEDG | 0.025% | 1.0% | 1449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00100 | 281.1% | -0.2822% | -1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00107 | 130.4% | 0.1397% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00080 | 171.6% | 0.1371% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00088 | 151.2% | -0.1335% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00105 | 119.6% | 0.1254% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00072 | 170.8% | 0.1236% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00071 | 168.1% | 0.1185% | 0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00056 | 199.7% | -0.1120% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00073 | 145.0% | 0.1053% | 0.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00094 | 112.2% | -0.1052% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.06 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **11,538**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
