# r2_ma25_release_day_return_seasonality__long_cpi_ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control: the same score on the eves of sessions with no macro calendar event of any kind (``__long`` on CPI eves only).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.07** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.20 / -0.38 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.10 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -336% / 12% / 62% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.39 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / -0.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | -0.14 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.12 | -0.36 |
| residual Sharpe after momentum and reversal | -0.20 | -0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | -0.15 |
| rank IC x 100 | 0.16 | 0.06 |
| IC t-stat | 1.39 | 0.37 |
| P&L t-stat, gross, unsmoothed | -0.41 | -1.28 |
| Sharpe, gross, best-net half-life | 0.07 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.50 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.07 | **-0.20** | 0.27 | 0.03 | 0.29 |
| unsmoothed (h0) | -0.12 | -0.38 | 0.28 | -0.01 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.09 | 0.30 | 0.06 | -0.03 | 0.12 | 0.48 | -0.05 | 0.47 | 0.01 | -0.37 | -0.37 | -0.33 | -0.37 | 0.40 | 0.50 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.18 | -0.12 | -5.10% | 4.63% | 36.8% |
| 2 | -0.22 | 0.00 | -0.56% | 0.32% | 2.5% |
| 5 | -0.21 | -0.00 | -0.54% | 0.29% | 2.3% |
| 10 | -0.20 | 0.01 | -0.50% | 0.27% | 2.1% |
| 20 | -0.18 | 0.03 | -0.44% | 0.26% | 2.0% |
| 40 | -0.16 | 0.05 | -0.37% | 0.25% | 2.0% |
| 60 | -0.15 | 0.07 | -0.34% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.18 | 0.08 | 0.17 | 0.15 | 0.26 | 0.28 | 0.20 | 0.25 | 0.26 | 0.20 | 0.20 | 0.27 | 0.23 | 0.05 | 0.14 | 0.23 | 0.29 | 0.23 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 0.27 | -0.14 | -0.18 | -4.54 | 0.27 | -0.14 |
| 2013 | -0.27 | -1.19 | -1.66 | -1.94 | -6.52 | -1.19 | -1.66 |
| 2014 | 0.14 | -1.34 | -1.73 | -1.85 | -6.27 | -1.34 | -1.73 |
| 2015 | 0.03 | -0.95 | -1.35 | -0.62 | -4.36 | -0.95 | -1.35 |
| 2016 | -0.35 | -1.22 | -1.51 | -2.12 | -4.50 | -1.22 | -1.51 |
| 2017 | -0.06 | -0.12 | -0.39 | -0.94 | -3.47 | -0.12 | -0.39 |
| 2018 | 0.33 | 0.81 | 0.55 | 0.45 | -2.22 | 0.81 | 0.55 |
| 2019 | 0.19 | 0.60 | 0.36 | 0.14 | -2.39 | 0.60 | 0.36 |
| 2020 | 1.34 | 1.34 | 1.20 | 1.20 | 0.16 | 1.34 | 1.20 |
| 2021 | 0.07 | -0.35 | -0.50 | 0.18 | -1.34 | -0.35 | -0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.07

- Top 1% of name-days: -336% of the gross P&L (12% of the absolute contributions); top 10 names: 62%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.22% against 0.16%).
- Against the market: long side 0.24% a year (Sharpe 0.21), short side -0.07% (Sharpe -0.06; positive = its names lagged the market); long share 144%. Raw: long 8.09%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 0.10% | 0.10 | 0.34 |
| mid | -106% | -0.17% | -0.16 | 0.33 |
| high | 145% | 0.23% | 0.25 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.064% | -40.5% | 2285 |
| AMC@2013-12-18 | AMC | -0.039% | -24.5% | 1393 |
| SGRY@2015-10-01 | SGRY | 0.037% | 23.6% | 464 |
| MASI@2007-08-08 | MASI | 0.035% | 22.0% | 2517 |
| MANH@2004-01-02 | MANH | 0.032% | 20.6% | 2517 |
| MNK@2013-07-01 | MNK | 0.032% | 20.6% | 1136 |
| ESV@2004-01-02 |  | 0.032% | 20.4% | 1658 |
| IMMU@2004-01-02 |  | 0.032% | 20.2% | 926 |
| SPWRA@2008-09-30 | SPWR | -0.032% | -20.1% | 2331 |
| FTNT@2009-11-18 | FTNT | 0.032% | 20.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00117 | 230.9% | 0.2698% | 17.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00195 | 95.2% | -0.1858% | -11.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00133 | 134.8% | -0.1799% | -11.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00238 | 68.6% | -0.1635% | -10.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00145 | 103.9% | -0.1505% | -9.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00133 | 92.7% | -0.1232% | -7.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 130.4% | 0.1193% | 7.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00105 | 112.2% | -0.1174% | -7.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00058 | 193.5% | 0.1118% | 7.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00111 | 98.0% | 0.1087% | 6.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: 137% of the gross P&L (12% of the absolute contributions); top 10 names: -67%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.26% against -0.28%).
- Against the market: long side 0.10% a year (Sharpe 0.09), short side -0.37% (Sharpe -0.30; positive = its names lagged the market); long share -37%. Raw: long 5.43%, short -5.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | -0.12% | -0.14 | 0.26 |
| mid | 107% | -0.30% | -0.28 | 0.25 |
| high | -50% | 0.14% | 0.16 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.042% | 15.1% | 1065 |
| BLNK@2018-02-14 | BLNK | 0.041% | -14.9% | 254 |
| IMMU@2004-01-02 |  | 0.033% | -11.9% | 702 |
| GME@2004-01-02 | GME | -0.033% | 11.8% | 1738 |
| MGNX@2013-10-10 | MGNX | 0.032% | -11.7% | 1268 |
| ERI@2014-09-22 | CZR | 0.031% | -11.3% | 889 |
| ACMR@2017-11-03 | ACMR | 0.031% | -11.3% | 352 |
| SGRY@2015-10-01 | SGRY | 0.031% | -11.2% | 352 |
| BRKS@2004-01-02 | AZTA | 0.030% | -10.8% | 1916 |
| NTLA@2016-05-06 | NTLA | 0.030% | -10.8% | 768 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00119 | 230.9% | 0.2744% | -10.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00196 | 95.2% | -0.1866% | 6.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00131 | 103.9% | -0.1366% | 5.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00122 | 98.0% | 0.1199% | -4.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00106 | 112.2% | -0.1191% | 4.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00071 | 168.1% | 0.1188% | -4.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 130.4% | 0.1173% | -4.3% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | 0.00186 | -61.8% | -0.1148% | 4.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00058 | 193.5% | 0.1125% | -4.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00135 | 68.6% | -0.0925% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.17 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **55,400**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
