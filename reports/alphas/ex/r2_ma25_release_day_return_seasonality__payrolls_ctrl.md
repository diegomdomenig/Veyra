# r2_ma25_release_day_return_seasonality__payrolls_ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control: the same score on the eves of sessions with no macro calendar event of any kind (the main on payroll eves only).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.48 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.05 / -0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.10 / -0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 172% / 12% / 21% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.12 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / -0.40% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | 0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.48 | -0.40 |
| residual Sharpe after momentum and reversal | 0.05 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.11 |
| rank IC x 100 | 0.01 | 0.06 |
| IC t-stat | 0.12 | 0.72 |
| P&L t-stat, gross, unsmoothed | -1.60 | -1.32 |
| Sharpe, gross, best-net half-life | -0.01 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.01 | **0.05** | 0.02 | -0.04 | 0.02 |
| unsmoothed (h0) | -0.48 | -0.35 | -0.01 | -0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.01 | -0.13 | 0.04 | -0.04 | -0.07 | 0.06 | 0.11 | -0.03 | 0.12 | 0.06 | 0.06 | 0.06 | 0.07 | -0.18 | 0.08 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.20 | -0.48 | -5.45% | 4.66% | 37.0% |
| 2 | -0.58 | -0.16 | -0.80% | 0.33% | 2.6% |
| 5 | -0.55 | -0.15 | -0.75% | 0.30% | 2.4% |
| 10 | -0.52 | -0.13 | -0.70% | 0.28% | 2.2% |
| 20 | -0.49 | -0.10 | -0.64% | 0.26% | 2.0% |
| 40 | -0.45 | -0.06 | -0.56% | 0.24% | 1.9% |
| 60 | -0.41 | -0.01 | -0.50% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.11 | 0.08 | 0.05 | 0.09 | 0.01 | 0.04 | -0.02 | -0.04 | 0.05 | -0.03 | 0.08 | 0.03 | 0.06 | 0.04 | 0.03 | 0.07 | -0.04 | 0.08 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 0.98 | 0.54 | 1.68 | -2.63 | 0.98 | 0.54 |
| 2013 | -0.19 | -0.67 | -1.20 | -0.86 | -6.16 | -0.67 | -1.20 |
| 2014 | 0.17 | -0.50 | -0.99 | -0.03 | -5.35 | -0.50 | -0.99 |
| 2015 | -0.05 | -0.63 | -1.13 | -0.20 | -6.04 | -0.63 | -1.13 |
| 2016 | -0.06 | -0.09 | -0.52 | -0.41 | -4.63 | -0.09 | -0.52 |
| 2017 | 0.18 | 1.06 | 0.62 | 0.47 | -3.67 | 1.06 | 0.62 |
| 2018 | 0.32 | 0.91 | 0.52 | 0.54 | -3.97 | 0.91 | 0.52 |
| 2019 | -0.13 | -0.22 | -0.60 | -1.14 | -5.58 | -0.22 | -0.60 |
| 2020 | -0.49 | -1.19 | -1.54 | -2.47 | -4.65 | -1.19 | -1.54 |
| 2021 | 0.04 | 0.46 | 0.14 | -0.31 | -3.29 | 0.46 | 0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.01

- Top 1% of name-days: 172% of the gross P&L (12% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.12% against -0.01%).
- Against the market: long side 0.39% a year (Sharpe 0.42), short side -0.40% (Sharpe -0.50; positive = its names lagged the market); long share -6373%. Raw: long 8.26%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2074% | -0.25% | -0.27 | 0.32 |
| mid | 902% | -0.11% | -0.13 | 0.33 |
| high | -2876% | 0.34% | 0.53 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CROX@2006-02-08 | CROX | -0.040% | 340.5% | 2517 |
| DDS@2004-01-02 | DDS | 0.034% | -289.5% | 2517 |
| VEEV@2013-10-16 | VEEV | 0.033% | -278.0% | 1505 |
| AMD@2004-01-02 | AMD | -0.032% | 271.1% | 1532 |
| HZNP@2011-07-28 | HZNP | 0.032% | -266.2% | 1993 |
| CDIS@2004-01-02 | HLX | -0.030% | 255.5% | 1968 |
| ZGNX@2010-11-23 | ZGNX | 0.030% | -253.4% | 1254 |
| GME@2004-01-02 | GME | -0.030% | 251.9% | 2285 |
| CWEI@2004-01-02 |  | 0.030% | -250.2% | 1340 |
| RH@2012-11-02 | RH | -0.028% | 239.2% | 1737 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00110 | 230.9% | -0.2543% | 215.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00130 | 171.6% | -0.2236% | 189.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00114 | 170.8% | -0.1941% | 164.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00110 | 172.2% | 0.1894% | -160.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00123 | 120.1% | -0.1477% | 124.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00109 | 121.7% | -0.1326% | 112.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00137 | 76.3% | 0.1046% | -88.4% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00109 | 89.7% | -0.0977% | 82.6% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00134 | 69.2% | 0.0927% | -78.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00092 | 97.6% | -0.0898% | 75.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.48

- Top 1% of name-days: 93% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe -0.41 (return a year -0.49% against -0.59%).
- Against the market: long side 0.02% a year (Sharpe 0.02), short side -0.60% (Sharpe -0.86; positive = its names lagged the market); long share -3%. Raw: long 5.35%, short -5.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | -0.18% | -0.19 | 0.24 |
| mid | 63% | -0.37% | -0.49 | 0.25 |
| high | 6% | -0.04% | -0.06 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.033% | 5.7% | 1916 |
| MGNX@2013-10-10 | MGNX | -0.030% | 5.0% | 1082 |
| CROX@2006-02-08 | CROX | -0.029% | 5.0% | 1916 |
| DDS@2004-01-02 | DDS | 0.029% | -4.9% | 1916 |
| PRTA@2012-12-21 | PRTA | -0.029% | 4.8% | 1212 |
| ICPT@2012-10-11 | ICPT | 0.028% | -4.8% | 1293 |
| RRGB@2004-01-02 | RRGB | 0.028% | -4.8% | 1916 |
| PBYI@2012-10-19 | PBYI | -0.026% | 4.3% | 1245 |
| PETD@2004-01-02 | PDCE | -0.025% | 4.2% | 1916 |
| PLUG@2004-01-02 | PLUG | 0.024% | -4.1% | 286 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00101 | 230.9% | -0.2321% | 3.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00135 | 171.6% | -0.2309% | 3.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00122 | 172.2% | 0.2097% | -3.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00094 | 170.8% | -0.1613% | 2.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00117 | 120.1% | -0.1405% | 2.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00105 | 119.6% | -0.1252% | 2.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00102 | 121.7% | -0.1236% | 2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00059 | 193.5% | 0.1134% | -1.9% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00120 | 89.7% | -0.1076% | 1.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00109 | -89.9% | -0.0980% | 1.7% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.07 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **52,236**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
