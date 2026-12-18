# r2_pm7_tug_resid_z__diff_t

T-stat of the daily industry-relative intraday-minus-overnight return, 12-1.

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.72 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.77 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -25% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.24 |
| IC t-stat (Newey-West, 10 lags) | 3.79 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 3.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.54 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.49 |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 0.95% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / 0.97% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.18 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.51 | -0.05 |
| residual Sharpe after momentum and reversal | 0.72 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.23 |
| rank IC x 100 | 0.36 | 0.49 |
| IC t-stat | 3.79 | 3.22 |
| P&L t-stat, gross, unsmoothed | 1.54 | -0.14 |
| Sharpe, gross, best-net half-life | 0.76 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.76 | **0.72** | 0.27 | -0.02 | 0.40 |
| unsmoothed (h0) | 0.51 | 0.41 | 0.31 | -0.03 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.10 | -0.11 | 0.04 | -0.03 | -0.25 | 0.59 | 0.06 | 0.24 | 0.20 | -0.23 | -0.24 | -0.06 | -0.14 | 0.08 | 0.49 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.51 | -0.20% | 1.00% | 8.0% |
| 2 | 0.16 | 0.53 | 0.33% | 0.51% | 4.1% |
| 5 | 0.25 | 0.56 | 0.50% | 0.40% | 3.1% |
| 10 | 0.31 | 0.60 | 0.62% | 0.34% | 2.7% |
| 20 | 0.36 | 0.64 | 0.72% | 0.30% | 2.4% |
| 40 | 0.44 | 0.71 | 0.85% | 0.28% | 2.2% |
| 60 | 0.49 | 0.76 | 0.95% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.36 | 0.37 | 0.37 | 0.38 | 0.38 | 0.40 | 0.40 | 0.40 | 0.40 | 0.40 | 0.40 | 0.39 | 0.40 | 0.41 | 0.41 | 0.42 | 0.42 | 0.43 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 1.89 | 1.61 | 1.33 | 0.70 | 1.89 | 1.61 |
| 2013 | 0.29 | 1.90 | 1.55 | 1.36 | 0.50 | 1.90 | 1.55 |
| 2014 | 0.17 | 1.15 | 0.76 | 1.14 | 0.16 | 1.15 | 0.76 |
| 2015 | 0.53 | 1.20 | 0.88 | 1.55 | 0.85 | 1.20 | 0.88 |
| 2016 | 0.17 | 1.36 | 1.04 | 1.31 | 0.56 | 1.36 | 1.04 |
| 2017 | 0.06 | 1.21 | 0.88 | 1.31 | 0.51 | 1.21 | 0.88 |
| 2018 | 1.24 | 2.29 | 2.02 | 2.35 | 1.74 | 2.29 | 2.02 |
| 2019 | 0.37 | -0.61 | -0.84 | -0.06 | -0.64 | -0.61 | -0.84 |
| 2020 | 0.15 | -0.23 | -0.46 | -1.20 | -1.59 | -0.23 | -0.46 |
| 2021 | 0.11 | -0.38 | -0.61 | -0.99 | -1.59 | -0.38 | -0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.76

- Top 1% of name-days: -25% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.46% against 1.48%).
- Against the market: long side 0.49% a year (Sharpe 0.45), short side 0.97% (Sharpe 0.91; positive = its names lagged the market); long share 33%. Raw: long 8.36%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 1.03% | 1.12 | 0.34 |
| mid | 39% | 0.58% | 0.60 | 0.33 |
| high | -9% | -0.13% | -0.14 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.061% | -4.1% | 525 |
| NVAX@2004-01-02 | NVAX | -0.058% | -3.9% | 985 |
| TGH@2007-10-10 | TGH | 0.045% | 3.0% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.037% | 2.5% | 903 |
| W@2014-10-02 | W | 0.036% | 2.5% | 1574 |
| MU@2004-01-02 | MU | -0.036% | -2.4% | 2517 |
| MOXC@2016-11-15 | MOXC | -0.032% | -2.2% | 85 |
| NVR@2004-01-02 | NVR | 0.030% | 2.0% | 2517 |
| LPSN@2004-01-02 | LPSN | 0.029% | 2.0% | 2517 |
| TEAM@2015-12-10 | TEAM | 0.028% | 1.9% | 1279 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00150 | 171.6% | -0.2577% | -1.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00153 | 146.0% | -0.2239% | -1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00148 | 145.0% | 0.2149% | 1.5% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00216 | 74.3% | -0.1605% | -1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00075 | 199.7% | -0.1490% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00061 | 230.9% | -0.1409% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00148 | 95.2% | -0.1409% | -1.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00148 | 91.1% | -0.1352% | -0.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00126 | 103.9% | -0.1306% | -0.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00161 | -81.2% | 0.1305% | 0.9% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: -59% of the gross P&L (13% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.05% against 1.06%).
- Against the market: long side 0.40% a year (Sharpe 0.37), short side 0.63% (Sharpe 0.55; positive = its names lagged the market); long share 39%. Raw: long 8.28%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 0.83% | 0.87 | 0.34 |
| mid | 56% | 0.59% | 0.62 | 0.33 |
| high | -34% | -0.36% | -0.36 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.053% | -5.0% | 985 |
| MRNA@2018-12-07 | MRNA | -0.049% | -4.7% | 525 |
| TGH@2007-10-10 | TGH | 0.040% | 3.7% | 2517 |
| TDSC@2004-01-02 | DDD | -0.039% | -3.7% | 2434 |
| CVNA@2017-04-28 | CVNA | 0.032% | 3.0% | 903 |
| W@2014-10-02 | W | 0.031% | 2.9% | 1574 |
| RUBI@2014-04-02 | MGNI | -0.030% | -2.9% | 944 |
| CAND@2004-01-02 | ICON | 0.029% | 2.8% | 1469 |
| CONN@2004-01-02 | CONN | 0.029% | 2.7% | 1970 |
| MGG@2004-01-02 | MGM | -0.029% | -2.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00167 | 171.6% | -0.2859% | -2.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00159 | 146.0% | -0.2322% | -2.2% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00201 | 74.3% | -0.1497% | -1.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00071 | 199.7% | -0.1420% | -1.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00148 | 91.1% | -0.1344% | -1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00071 | 168.1% | -0.1195% | -1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00091 | 130.0% | 0.1186% | 1.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00138 | -81.2% | 0.1121% | 1.1% | yes |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00132 | 83.0% | -0.1098% | -1.0% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00157 | 69.2% | 0.1084% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.38 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **17,894**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
