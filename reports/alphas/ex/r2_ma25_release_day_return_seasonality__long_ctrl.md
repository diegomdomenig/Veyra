# r2_ma25_release_day_return_seasonality__long_ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control: the same score on the eves of sessions with no macro calendar event of any kind (the return minus its leave-one-out SIC2 mean (no fitted residual) over all events of the kind within 1,000 sessions (at least 20; about 47 monthly events, 31 FOMC meetings), t-statistic).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.17 / -0.47 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.17 / -0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -297% / 12% / -29% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.61 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / 0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.08 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.17 | -0.28 |
| residual Sharpe after momentum and reversal | -0.17 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.07 |
| rank IC x 100 | 0.16 | 0.03 |
| IC t-stat | 1.61 | 0.23 |
| P&L t-stat, gross, unsmoothed | -0.58 | -0.98 |
| Sharpe, gross, best-net half-life | 0.15 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.48 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.15 | **-0.17** | 0.25 | 0.04 | 0.34 |
| unsmoothed (h0) | -0.17 | -0.47 | 0.24 | -0.01 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | 0.29 | 0.11 | -0.11 | 0.12 | 0.52 | -0.10 | 0.43 | 0.08 | -0.37 | -0.30 | -0.29 | -0.28 | 0.36 | 0.48 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.74 | -0.17 | -5.18% | 4.67% | 37.1% |
| 2 | -0.25 | 0.03 | -0.52% | 0.33% | 2.6% |
| 5 | -0.20 | 0.06 | -0.43% | 0.29% | 2.3% |
| 10 | -0.17 | 0.08 | -0.36% | 0.27% | 2.1% |
| 20 | -0.14 | 0.11 | -0.29% | 0.26% | 2.0% |
| 40 | -0.12 | 0.13 | -0.23% | 0.25% | 2.0% |
| 60 | -0.11 | 0.15 | -0.21% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.23 | 0.16 | 0.18 | 0.16 | 0.24 | 0.26 | 0.19 | 0.21 | 0.28 | 0.19 | 0.18 | 0.21 | 0.24 | 0.09 | 0.16 | 0.29 | 0.27 | 0.24 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 1.63 | 1.23 | 1.34 | -2.68 | 1.63 | 1.23 |
| 2013 | -0.25 | -0.97 | -1.43 | -1.39 | -6.12 | -0.97 | -1.43 |
| 2014 | 0.02 | -1.44 | -1.83 | -1.55 | -5.85 | -1.44 | -1.83 |
| 2015 | -0.22 | -1.06 | -1.49 | -1.22 | -5.90 | -1.06 | -1.49 |
| 2016 | -0.33 | -0.72 | -1.09 | -2.45 | -5.64 | -0.72 | -1.09 |
| 2017 | -0.02 | 0.01 | -0.33 | -0.96 | -3.98 | 0.01 | -0.33 |
| 2018 | 0.19 | -0.19 | -0.49 | -0.05 | -3.18 | -0.19 | -0.49 |
| 2019 | 0.26 | 1.02 | 0.77 | 0.04 | -2.42 | 1.02 | 0.77 |
| 2020 | 1.28 | 1.23 | 1.07 | 1.09 | -0.18 | 1.23 | 1.07 |
| 2021 | 0.26 | -0.38 | -0.58 | 0.04 | -2.61 | -0.38 | -0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.15

- Top 1% of name-days: -297% of the gross P&L (12% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.34% against 0.29%).
- Against the market: long side 0.25% a year (Sharpe 0.26), short side 0.04% (Sharpe 0.03; positive = its names lagged the market); long share 87%. Raw: long 8.12%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -39% | -0.11% | -0.14 | 0.33 |
| mid | 0% | 0.00% | 0.00 | 0.33 |
| high | 139% | 0.40% | 0.43 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.040% | -14.0% | 2285 |
| ABFS@2004-01-02 | ARCB | -0.037% | -12.8% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.034% | -11.7% | 2517 |
| FTNT@2009-11-18 | FTNT | 0.032% | 11.2% | 2517 |
| SPWRA@2008-09-30 | SPWR | -0.032% | -11.1% | 2331 |
| ALNY@2004-05-28 | ALNY | -0.028% | -9.8% | 2517 |
| LGIH@2013-11-07 | LGIH | 0.028% | 9.7% | 1573 |
| MNK@2013-07-01 | MNK | 0.028% | 9.7% | 1149 |
| PODD@2007-05-15 | PODD | 0.027% | 9.6% | 2517 |
| BCEI@2011-12-15 |  | -0.027% | -9.5% | 1435 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00101 | 134.8% | -0.1362% | -4.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00186 | 68.6% | -0.1278% | -4.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00053 | 230.9% | 0.1230% | 4.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00128 | 87.7% | -0.1119% | -3.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00092 | 121.7% | -0.1114% | -3.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00062 | 172.2% | 0.1074% | 3.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00091 | 112.2% | -0.1022% | -3.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00056 | 170.8% | 0.0950% | 3.3% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00123 | 76.2% | -0.0933% | -3.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00100 | 92.7% | -0.0931% | -3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.17

- Top 1% of name-days: 251% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.30% against -0.32%).
- Against the market: long side -0.10% a year (Sharpe -0.10), short side -0.21% (Sharpe -0.21; positive = its names lagged the market); long share 31%. Raw: long 5.24%, short -5.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 96% | -0.31% | -0.43 | 0.25 |
| mid | 78% | -0.25% | -0.26 | 0.26 |
| high | -74% | 0.24% | 0.28 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ABFS@2004-01-02 | ARCB | -0.031% | 9.8% | 1916 |
| BLNK@2018-02-14 | BLNK | 0.030% | -9.3% | 254 |
| SGMS@2004-01-02 | SGMS | -0.025% | 7.7% | 1916 |
| ACMR@2017-11-03 | ACMR | 0.025% | -7.7% | 352 |
| FOLD@2007-05-31 | FOLD | -0.024% | 7.5% | 1358 |
| VNE@2018-07-02 | VNE | -0.024% | 7.4% | 363 |
| NIHD@2004-01-02 | NIHD | -0.023% | 7.3% | 323 |
| LGIH@2013-11-07 | LGIH | 0.023% | -7.3% | 1199 |
| PLUG@2004-01-02 | PLUG | 0.023% | -7.2% | 335 |
| ERI@2014-09-22 | CZR | 0.022% | -7.0% | 889 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00066 | 295.4% | 0.1935% | -6.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00102 | 121.7% | -0.1243% | 3.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00097 | 112.2% | -0.1089% | 3.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00061 | 172.2% | 0.1057% | -3.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00058 | 170.8% | 0.0985% | -3.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00074 | 130.4% | 0.0964% | -3.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00040 | 230.9% | 0.0924% | -2.9% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00102 | -81.4% | -0.0832% | 2.6% | yes |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00101 | 76.2% | -0.0771% | 2.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00108 | 68.6% | -0.0744% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.26 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **53,132**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
