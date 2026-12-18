# r2_ps62_weekly_lag_cont__net8

Net of neighbours, M = 8 (weekly lags 5 .. 40).

Family PS, catalogue idea PS62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.41 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.31 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 15% / 25% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.56 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.29 |
| Sharpe, net, traded one session later | -2.53 |
| Sharpe, net of the cost model ($100M) | -7.86 |
| annual return, net of 5 bps | -4.19% |
| daily turnover | 35.4% |
| cost-model cost a year | 15.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 0.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.38 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.14 | 0.10 |
| residual Sharpe after momentum and reversal | 0.41 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.34 |
| rank IC x 100 | 0.05 | 0.06 |
| IC t-stat | 0.56 | 0.42 |
| P&L t-stat, gross, unsmoothed | 0.44 | 0.33 |
| Sharpe, gross, best-net half-life | 0.29 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.31 | -1.93 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.37 | **0.41** | -0.05 | 0.01 | 0.02 |
| unsmoothed (h0) | 0.14 | 0.18 | 0.03 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.05 | -0.04 | -0.02 | -0.01 | 0.02 | -0.30 | 0.03 | -0.09 | -0.09 | 0.10 | 0.09 | 0.08 | 0.08 | -0.08 | 0.10 | -2.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.36 | 0.14 | -19.08% | 19.10% | 151.6% |
| 2 | -8.97 | 0.32 | -16.69% | 17.04% | 135.3% |
| 5 | -7.86 | 0.36 | -13.76% | 14.14% | 112.2% |
| 10 | -6.29 | 0.37 | -10.31% | 10.66% | 84.6% |
| 20 | -4.47 | 0.35 | -7.20% | 7.52% | 59.7% |
| 40 | -2.98 | 0.29 | -5.08% | 5.33% | 42.3% |
| 60 | -2.31 | 0.29 | -4.19% | 4.46% | 35.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | -0.00 | 0.11 | -0.14 | -0.01 | 0.00 | 0.01 | 0.09 | -0.04 | -0.06 | -0.09 | -0.00 | 0.18 | 0.01 | -0.09 | -0.17 | 0.07 | 0.15 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 1.00 | -6.07 | 2.01 | -14.27 | 0.04 | -1.88 |
| 2013 | -0.16 | -0.72 | -11.37 | -1.01 | -21.44 | -1.14 | -5.33 |
| 2014 | -0.34 | -0.86 | -9.99 | -0.94 | -14.85 | 0.02 | -3.58 |
| 2015 | 0.09 | 1.69 | -4.70 | 0.42 | -9.32 | 1.78 | -1.51 |
| 2016 | 0.37 | -0.17 | -6.29 | 1.56 | -7.73 | 0.66 | -2.23 |
| 2017 | -0.47 | -1.09 | -10.09 | -1.33 | -15.42 | -0.11 | -3.57 |
| 2018 | -0.05 | 0.40 | -7.58 | 0.25 | -12.40 | -0.32 | -3.40 |
| 2019 | 0.20 | 1.24 | -4.94 | 1.11 | -11.20 | 0.63 | -1.32 |
| 2020 | 0.20 | 1.00 | -3.57 | -0.74 | -7.42 | 1.02 | -1.07 |
| 2021 | 0.12 | -0.10 | -5.80 | 0.11 | -7.63 | -0.25 | -2.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.37

- Top 1% of name-days: 17% of the gross P&L (15% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.49% against 0.60%).
- Against the market: long side 0.31% a year (Sharpe 0.29), short side 0.29% (Sharpe 0.29; positive = its names lagged the market); long share 52%. Raw: long 8.18%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.35% | 0.38 | 0.34 |
| mid | 5% | 0.03% | 0.03 | 0.34 |
| high | 37% | 0.22% | 0.27 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALLK@2018-07-19 | ALLK | 0.111% | 18.5% | 610 |
| INHX@2004-06-04 |  | 0.066% | 11.1% | 40 |
| AVII@2004-01-02 | SRPT | -0.045% | -7.5% | 2328 |
| BODY@2010-10-15 | BODY | -0.038% | -6.4% | 399 |
| DPHC@2019-04-17 | RIDE | 0.036% | 6.0% | 128 |
| AXSM@2015-11-19 | AXSM | -0.035% | -5.9% | 695 |
| WLL@2004-01-02 | WLL | -0.033% | -5.5% | 2077 |
| ZYNE@2015-08-05 | ZYNE | 0.032% | 5.3% | 632 |
| SM@2004-01-02 | SM | 0.030% | 5.0% | 2307 |
| CWH@2016-10-07 | CWH | 0.029% | 4.8% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00889 | 110.5% | 0.9820% | 16.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00489 | 140.1% | 0.6847% | 11.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00303 | 199.7% | -0.6047% | -10.1% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00797 | -48.6% | -0.3869% | -6.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00093 | 295.4% | 0.2739% | 4.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00095 | 281.1% | 0.2667% | 4.4% |  |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | -0.00917 | 27.4% | -0.2512% | -4.2% |  |
| 2021-06-02 | DPHC@2019-04-17 | RIDE | 0.01200 | 19.7% | 0.2370% | 4.0% |  |
| 2017-11-02 | ZAGG@2009-11-10 | ZAGG | 0.01154 | 20.1% | 0.2316% | 3.9% |  |
| 2016-07-06 | CCw@2015-06-19 | CC | -0.00888 | -22.5% | 0.1996% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.14

- Top 1% of name-days: 102% of the gross P&L (11% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.20% against 0.27%).
- Against the market: long side -0.02% a year (Sharpe -0.02), short side 0.30% (Sharpe 0.29; positive = its names lagged the market); long share -7%. Raw: long 7.84%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.12% | 0.13 | 0.34 |
| mid | 108% | 0.29% | 0.31 | 0.34 |
| high | -54% | -0.14% | -0.17 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.034% | 12.9% | 1595 |
| ICPT@2012-10-11 | ICPT | 0.029% | 10.9% | 2014 |
| MTDR@2012-02-02 | MTDR | -0.026% | -9.9% | 1992 |
| WATT@2014-03-28 | WATT | -0.025% | -9.6% | 669 |
| SPN@2004-01-02 | SPN | 0.025% | 9.4% | 1761 |
| ACMR@2017-11-03 | ACMR | 0.024% | 9.0% | 464 |
| ITMN@2004-01-02 |  | 0.023% | 8.7% | 691 |
| GES@2004-01-02 | GES | -0.023% | -8.6% | 2517 |
| KIND@2004-01-02 |  | 0.023% | 8.5% | 1656 |
| AVM@2004-01-02 |  | 0.023% | 8.5% | 2244 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00115 | 193.5% | 0.2222% | 8.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00075 | 295.4% | 0.2215% | 8.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00106 | 170.8% | 0.1805% | 6.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00104 | 172.2% | 0.1792% | 6.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00082 | 171.6% | 0.1415% | 5.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00047 | 281.1% | 0.1310% | 4.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00121 | 106.0% | -0.1278% | -4.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00106 | 114.4% | -0.1210% | -4.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00058 | 199.7% | -0.1154% | -4.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00078 | 134.8% | -0.1053% | -4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.06 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **72,578**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
