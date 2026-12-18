# r2_ma25_release_day_return_seasonality__long_payrolls_ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control: the same score on the eves of sessions with no macro calendar event of any kind (``__long`` on payroll eves only).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.26** |
| Sharpe, gross, unsmoothed | -0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.21 / -0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.28 / -0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 11% / -42% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.10 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.04 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / 0.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.44 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.33 | -0.07 |
| residual Sharpe after momentum and reversal | 0.21 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.44 |
| rank IC x 100 | 0.01 | -0.02 |
| IC t-stat | 0.10 | -0.19 |
| P&L t-stat, gross, unsmoothed | -1.04 | -0.25 |
| Sharpe, gross, best-net half-life | 0.25 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | 0.15 |
| best-net half-life | 40 | 60 |
| style R² | 0.10 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.26 | **0.21** | 0.07 | -0.02 | 0.07 |
| unsmoothed (h0) | -0.33 | -0.27 | 0.04 | -0.05 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.04 | -0.05 | 0.08 | -0.09 | -0.07 | 0.21 | 0.07 | 0.05 | 0.15 | -0.10 | -0.02 | -0.05 | 0.01 | -0.05 | 0.10 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.03 | -0.33 | -5.24% | 4.65% | 36.9% |
| 2 | -0.31 | 0.08 | -0.44% | 0.31% | 2.5% |
| 5 | -0.26 | 0.12 | -0.36% | 0.28% | 2.2% |
| 10 | -0.21 | 0.17 | -0.28% | 0.26% | 2.1% |
| 20 | -0.16 | 0.22 | -0.21% | 0.25% | 2.0% |
| 40 | -0.14 | 0.25 | -0.17% | 0.24% | 1.9% |
| 60 | -0.14 | 0.26 | -0.17% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.14 | 0.12 | 0.06 | 0.05 | -0.00 | 0.07 | -0.02 | -0.00 | 0.09 | 0.02 | 0.04 | -0.00 | 0.09 | 0.06 | 0.07 | 0.14 | -0.01 | 0.11 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 1.59 | 1.14 | 1.38 | -2.69 | 1.67 | 1.23 |
| 2013 | -0.06 | -0.40 | -0.91 | -0.45 | -5.80 | -0.48 | -0.99 |
| 2014 | 0.11 | -0.47 | -0.98 | 0.27 | -5.19 | -0.56 | -1.07 |
| 2015 | -0.42 | -1.09 | -1.57 | -0.91 | -6.14 | -0.97 | -1.45 |
| 2016 | -0.04 | 0.59 | 0.21 | -0.56 | -4.22 | 0.49 | 0.10 |
| 2017 | -0.07 | 0.62 | 0.21 | -0.52 | -4.60 | 0.60 | 0.20 |
| 2018 | -0.03 | -0.13 | -0.53 | -0.93 | -5.50 | -0.13 | -0.54 |
| 2019 | 0.08 | 0.69 | 0.25 | -0.34 | -4.86 | 0.43 | 0.00 |
| 2020 | 0.02 | 0.13 | -0.21 | -0.95 | -3.56 | 0.12 | -0.22 |
| 2021 | 0.29 | 0.68 | 0.36 | -0.10 | -2.61 | 0.84 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.26

- Top 1% of name-days: -8% of the gross P&L (11% of the absolute contributions); top 10 names: -42%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.34% against 0.32%).
- Against the market: long side 0.24% a year (Sharpe 0.35), short side 0.08% (Sharpe 0.12; positive = its names lagged the market); long share 75%. Raw: long 8.11%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -32% | -0.10% | -0.12 | 0.34 |
| mid | 40% | 0.13% | 0.17 | 0.33 |
| high | 92% | 0.29% | 0.43 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CROX@2006-02-08 | CROX | -0.043% | -13.6% | 2517 |
| AMD@2004-01-02 | AMD | -0.036% | -11.2% | 1532 |
| EXAS@2004-01-02 | EXAS | 0.035% | 10.9% | 2517 |
| ABFS@2004-01-02 | ARCB | -0.031% | -10.0% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.031% | -9.7% | 2517 |
| AMAT@2004-01-02 | AMAT | 0.028% | 8.8% | 2517 |
| MARA@2014-07-28 | MARA | -0.028% | -8.8% | 251 |
| WING@2015-06-12 | WING | 0.028% | 8.8% | 1235 |
| PEGA@2004-01-02 | PEGA | -0.028% | -8.7% | 2517 |
| AMED@2004-01-02 | AMED | -0.027% | -8.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00088 | 172.2% | 0.1518% | 4.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00121 | 121.7% | -0.1472% | -4.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00088 | 140.1% | 0.1228% | 3.9% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00153 | 76.2% | -0.1162% | -3.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00129 | -81.2% | -0.1045% | -3.3% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00060 | 170.8% | 0.1020% | 3.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00090 | 112.4% | -0.1007% | -3.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00059 | 168.1% | -0.1000% | -3.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00097 | 95.2% | 0.0924% | 2.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00106 | 87.3% | 0.0922% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.33

- Top 1% of name-days: 116% of the gross P&L (11% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -0.37% against -0.40%).
- Against the market: long side -0.06% a year (Sharpe -0.09), short side -0.34% (Sharpe -0.50; positive = its names lagged the market); long share 14%. Raw: long 5.28%, short -5.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | -0.38% | -0.48 | 0.26 |
| mid | 43% | -0.17% | -0.26 | 0.25 |
| high | -37% | 0.15% | 0.25 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.044% | 10.9% | 1916 |
| CROX@2006-02-08 | CROX | -0.036% | 9.0% | 1916 |
| ABFS@2004-01-02 | ARCB | -0.029% | 7.1% | 1916 |
| FOLD@2007-05-31 | FOLD | -0.026% | 6.5% | 1358 |
| MARA@2014-07-28 | MARA | -0.026% | 6.3% | 189 |
| OVAS@2013-04-30 | OVAS | 0.024% | -5.9% | 357 |
| SEAS@2013-04-19 | SEAS | -0.023% | 5.8% | 1354 |
| SEDG@2015-03-26 | SEDG | -0.023% | 5.7% | 983 |
| PI@2016-07-21 | PI | -0.023% | 5.6% | 721 |
| MAXR@2017-10-10 | MAXR | 0.021% | -5.3% | 477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00058 | 295.4% | 0.1704% | -4.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00098 | 172.2% | 0.1683% | -4.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00109 | 121.7% | -0.1328% | 3.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00086 | 140.1% | 0.1211% | -3.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00124 | 95.2% | 0.1184% | -2.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00060 | 170.8% | 0.1020% | -2.5% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00128 | 76.2% | -0.0973% | 2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00054 | 171.6% | -0.0925% | 2.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00110 | -81.2% | -0.0895% | 2.2% | yes |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00102 | 87.3% | 0.0892% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.00 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **55,288**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
