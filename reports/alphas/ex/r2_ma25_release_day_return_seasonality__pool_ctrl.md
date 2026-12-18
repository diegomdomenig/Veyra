# r2_ma25_release_day_return_seasonality__pool_ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control: the same score on the eves of sessions with no macro calendar event of any kind (one pooled t-statistic over the last 72 A-day events of any kind (at least 48), on every A-day eve).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.30 / -0.54 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.05 / -0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1126% / 12% / -159% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.45 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / -0.59% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | -0.09 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.33 | -0.36 |
| residual Sharpe after momentum and reversal | -0.30 | -0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | -0.02 |
| rank IC x 100 | 0.11 | 0.15 |
| IC t-stat | 1.45 | 1.68 |
| P&L t-stat, gross, unsmoothed | -1.09 | -1.23 |
| Sharpe, gross, best-net half-life | -0.03 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.03 | **-0.30** | 0.17 | 0.01 | 0.31 |
| unsmoothed (h0) | -0.33 | -0.54 | 0.15 | -0.03 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | 0.17 | 0.11 | -0.08 | 0.10 | 0.50 | -0.04 | 0.36 | 0.12 | -0.26 | -0.26 | -0.19 | -0.23 | 0.22 | 0.35 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.91 | -0.33 | -5.28% | 4.66% | 37.0% |
| 2 | -0.52 | -0.11 | -0.75% | 0.34% | 2.7% |
| 5 | -0.47 | -0.10 | -0.68% | 0.30% | 2.4% |
| 10 | -0.44 | -0.08 | -0.63% | 0.27% | 2.2% |
| 20 | -0.41 | -0.06 | -0.58% | 0.25% | 2.0% |
| 40 | -0.39 | -0.04 | -0.55% | 0.24% | 1.9% |
| 60 | -0.38 | -0.03 | -0.52% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.12 | 0.12 | 0.10 | 0.12 | 0.15 | 0.16 | 0.08 | 0.10 | 0.14 | 0.09 | 0.16 | 0.13 | 0.17 | 0.06 | 0.10 | 0.15 | 0.14 | 0.14 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.28 | -0.10 | 0.38 | -3.57 | 0.28 | -0.10 |
| 2013 | -0.16 | -1.51 | -1.99 | -0.51 | -5.64 | -1.51 | -1.99 |
| 2014 | 0.05 | -0.76 | -1.21 | -0.85 | -5.47 | -0.76 | -1.21 |
| 2015 | 0.12 | -0.17 | -0.64 | 0.06 | -4.86 | -0.17 | -0.64 |
| 2016 | -0.20 | -1.27 | -1.67 | -1.73 | -5.46 | -1.27 | -1.67 |
| 2017 | 0.27 | 0.28 | -0.11 | -0.29 | -3.97 | 0.28 | -0.11 |
| 2018 | 0.40 | 0.64 | 0.27 | 0.57 | -3.27 | 0.64 | 0.27 |
| 2019 | -0.01 | 0.86 | 0.58 | -0.41 | -3.33 | 0.86 | 0.58 |
| 2020 | 0.27 | 0.18 | -0.08 | -0.96 | -3.25 | 0.18 | -0.08 |
| 2021 | 0.22 | 0.10 | -0.27 | 0.76 | -3.51 | 0.10 | -0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.03

- Top 1% of name-days: 1126% of the gross P&L (12% of the absolute contributions); top 10 names: -159%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.07% against -0.04%).
- Against the market: long side 0.56% a year (Sharpe 0.69), short side -0.59% (Sharpe -0.54; positive = its names lagged the market); long share -1926%. Raw: long 8.42%, short -8.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 994% | -0.37% | -0.51 | 0.31 |
| mid | 219% | -0.08% | -0.11 | 0.33 |
| high | -1114% | 0.42% | 0.51 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.043% | 115.2% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.038% | -101.4% | 758 |
| EXAS@2004-01-02 | EXAS | 0.035% | -93.9% | 2423 |
| SPWRA@2008-09-30 | SPWR | -0.034% | 90.4% | 2331 |
| TEN@2004-01-02 | TEN | 0.032% | -86.2% | 2181 |
| ITCI@2014-01-31 | ITCI | 0.032% | -85.6% | 1209 |
| CGNX@2004-01-02 | CGNX | -0.032% | 85.2% | 2517 |
| SIG@2004-11-16 | SIG | 0.031% | -81.1% | 2517 |
| MNK@2013-07-01 | MNK | 0.030% | -79.5% | 910 |
| CDIS@2004-01-02 | HLX | -0.029% | 78.3% | 1968 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00149 | 120.1% | -0.1788% | 47.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00104 | 171.6% | -0.1782% | 47.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00088 | 172.2% | 0.1510% | -40.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00083 | 170.8% | -0.1415% | 37.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00107 | 121.7% | -0.1301% | 34.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00051 | 230.9% | 0.1184% | -31.5% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00122 | 89.7% | -0.1094% | 29.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00056 | 193.5% | 0.1093% | -29.1% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00143 | 76.3% | 0.1091% | -29.0% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00136 | 78.7% | -0.1071% | 28.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.33

- Top 1% of name-days: 110% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -0.36% against -0.43%).
- Against the market: long side 0.23% a year (Sharpe 0.32), short side -0.65% (Sharpe -0.70; positive = its names lagged the market); long share -57%. Raw: long 5.57%, short -5.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | -0.25% | -0.36 | 0.24 |
| mid | 90% | -0.38% | -0.53 | 0.25 |
| high | -48% | 0.21% | 0.28 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.033% | -7.7% | 916 |
| DKS@2004-01-02 | DKS | -0.031% | 7.2% | 1916 |
| ERI@2014-09-22 | CZR | 0.028% | -6.6% | 595 |
| TGTX@2013-05-30 | TGTX | -0.027% | 6.5% | 910 |
| PLUG@2004-01-02 | PLUG | 0.026% | -6.2% | 286 |
| MGG@2004-01-02 | MGM | -0.026% | 6.2% | 1916 |
| CGNX@2004-01-02 | CGNX | -0.025% | 5.9% | 1916 |
| PETD@2004-01-02 | PDCE | -0.024% | 5.7% | 1916 |
| SLCA@2012-02-01 | SLCA | -0.023% | 5.3% | 1029 |
| AVAV@2007-01-23 | AVAV | 0.022% | -5.3% | 1916 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00116 | 171.6% | -0.1998% | 4.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00096 | 193.5% | 0.1851% | -4.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00101 | 172.2% | 0.1740% | -4.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00128 | 120.1% | -0.1538% | 3.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00121 | 121.7% | -0.1471% | 3.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00116 | 112.2% | -0.1301% | 3.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00071 | 170.8% | -0.1211% | 2.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00083 | 119.6% | -0.0992% | 2.3% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00129 | 76.3% | 0.0983% | -2.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00109 | 89.7% | -0.0975% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.17 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **53,706**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
