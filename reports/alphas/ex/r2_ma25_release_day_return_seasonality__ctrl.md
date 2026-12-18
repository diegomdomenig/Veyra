# r2_ma25_release_day_return_seasonality__ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control: the same score on the eves of sessions with no macro calendar event of any kind (t-statistic of the mean event-session residual e over the last 24 events of each kind within 750 sessions (at least 16), kinds averaged when they coincide, hold 1 (the catalogue's main)).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.03** |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.20 / -0.41 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.08 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -901% / 11% / 156% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.80 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.72 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / -0.55% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | -0.09 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.21 | -0.31 |
| residual Sharpe after momentum and reversal | -0.20 | -0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | -0.03 |
| rank IC x 100 | 0.13 | 0.18 |
| IC t-stat | 1.80 | 1.94 |
| P&L t-stat, gross, unsmoothed | -0.72 | -1.07 |
| Sharpe, gross, best-net half-life | 0.02 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.38 |
| best-net half-life | 10 | 5 |
| style R² | 0.37 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.03 | **-0.20** | 0.19 | -0.02 | 0.35 |
| unsmoothed (h0) | -0.21 | -0.41 | 0.16 | -0.03 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | 0.19 | 0.08 | -0.08 | 0.05 | 0.54 | -0.00 | 0.30 | 0.15 | -0.24 | -0.26 | -0.20 | -0.20 | 0.20 | 0.37 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.74 | -0.21 | -5.15% | 4.68% | 37.1% |
| 2 | -0.38 | 0.02 | -0.57% | 0.35% | 2.8% |
| 5 | -0.35 | 0.03 | -0.52% | 0.30% | 2.4% |
| 10 | -0.34 | 0.02 | -0.50% | 0.28% | 2.2% |
| 20 | -0.34 | 0.00 | -0.50% | 0.26% | 2.0% |
| 40 | -0.36 | -0.01 | -0.51% | 0.24% | 1.9% |
| 60 | -0.36 | -0.02 | -0.51% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.14 | 0.15 | 0.14 | 0.16 | 0.19 | 0.19 | 0.10 | 0.12 | 0.18 | 0.11 | 0.17 | 0.16 | 0.17 | 0.08 | 0.11 | 0.18 | 0.15 | 0.18 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.41 | -0.04 | 0.33 | -3.69 | 0.44 | 0.02 |
| 2013 | 0.00 | -1.16 | -1.71 | -0.01 | -5.16 | -1.21 | -1.74 |
| 2014 | 0.02 | -0.97 | -1.51 | -1.13 | -6.05 | -0.96 | -1.48 |
| 2015 | 0.09 | 0.42 | -0.06 | 0.19 | -4.85 | 0.43 | -0.02 |
| 2016 | -0.20 | -0.97 | -1.43 | -1.32 | -5.37 | -0.97 | -1.40 |
| 2017 | 0.27 | 0.72 | 0.31 | -0.13 | -4.09 | 0.61 | 0.22 |
| 2018 | 0.37 | 0.74 | 0.37 | 0.30 | -3.46 | 0.63 | 0.27 |
| 2019 | 0.03 | 0.32 | 0.02 | -0.13 | -3.21 | 0.36 | 0.07 |
| 2020 | 0.36 | -0.26 | -0.54 | -0.84 | -2.94 | -0.25 | -0.52 |
| 2021 | 0.30 | 0.41 | 0.07 | 0.71 | -2.88 | 0.44 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.03

- Top 1% of name-days: -901% of the gross P&L (11% of the absolute contributions); top 10 names: 156%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.12% against 0.04%).
- Against the market: long side 0.61% a year (Sharpe 0.75), short side -0.56% (Sharpe -0.53; positive = its names lagged the market); long share 1397%. Raw: long 8.47%, short -8.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -494% | -0.18% | -0.21 | 0.32 |
| mid | -416% | -0.15% | -0.18 | 0.33 |
| high | 1011% | 0.38% | 0.44 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.035% | 95.3% | 1277 |
| ALNY@2004-05-28 | ALNY | -0.034% | -92.6% | 2517 |
| CRC@2014-12-01 | CRC | -0.032% | -85.6% | 623 |
| FTNT@2009-11-18 | FTNT | 0.030% | 80.5% | 2468 |
| VEEV@2013-10-16 | VEEV | 0.029% | 79.0% | 1505 |
| BOOT@2014-10-30 | BOOT | 0.029% | 78.9% | 1153 |
| ADPT@2014-06-25 | ADPT | 0.029% | 78.1% | 120 |
| DKS@2004-01-02 | DKS | -0.029% | -77.9% | 2517 |
| EHTH@2006-10-13 | EHTH | 0.029% | 76.6% | 1824 |
| CGNX@2004-01-02 | CGNX | -0.028% | -76.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00111 | 193.5% | 0.2149% | 57.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00115 | 171.6% | -0.1968% | -52.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00110 | 172.2% | 0.1898% | 51.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00123 | 120.1% | -0.1476% | -39.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00118 | 121.7% | -0.1438% | -38.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00091 | 145.0% | -0.1324% | -35.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00111 | 112.2% | -0.1246% | -33.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00092 | 119.6% | -0.1095% | -29.5% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00112 | 89.7% | -0.1001% | -26.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00080 | 124.5% | 0.0994% | 26.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.21

- Top 1% of name-days: 177% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.22% against -0.28%).
- Against the market: long side 0.31% a year (Sharpe 0.43), short side -0.58% (Sharpe -0.63; positive = its names lagged the market); long share -111%. Raw: long 5.65%, short -5.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | -0.14% | -0.19 | 0.24 |
| mid | 105% | -0.29% | -0.38 | 0.25 |
| high | -56% | 0.16% | 0.20 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.034% | -12.1% | 969 |
| DKS@2004-01-02 | DKS | -0.031% | 10.9% | 1916 |
| CRC@2014-12-01 | CRC | -0.028% | 10.0% | 468 |
| AVAV@2007-01-23 | AVAV | 0.027% | -9.6% | 1916 |
| CTRN@2005-05-18 | CTRN | 0.027% | -9.6% | 1916 |
| PLUG@2004-01-02 | PLUG | 0.027% | -9.5% | 286 |
| MGG@2004-01-02 | MGM | -0.026% | 9.2% | 1916 |
| SPWRA@2008-09-30 | SPWR | -0.025% | 8.8% | 1774 |
| CGNX@2004-01-02 | CGNX | -0.025% | 8.8% | 1916 |
| BOOT@2014-10-30 | BOOT | 0.024% | -8.7% | 871 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00111 | 193.5% | 0.2139% | -7.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00114 | 171.6% | -0.1954% | 6.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00094 | 172.2% | 0.1619% | -5.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00119 | 121.7% | -0.1453% | 5.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00117 | 120.1% | -0.1409% | 5.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00092 | 145.0% | -0.1329% | 4.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00114 | 112.2% | -0.1275% | 4.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00093 | 119.6% | -0.1116% | 4.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00075 | 146.0% | -0.1092% | 3.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00083 | 124.5% | 0.1034% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.29 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **52,026**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
