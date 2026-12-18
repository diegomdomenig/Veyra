# r2_lc11_passenger_rev__n3

[D], articles with 2-3 tickers only.

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.30 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.42 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -15% / 29% / -109% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.85 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0667 / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.34% / 1.00% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.37 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.15 | 0.13 |
| residual Sharpe after momentum and reversal | 0.30 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.43 |
| rank IC x 100 | 0.23 | 0.16 |
| IC t-stat | 0.85 | 0.92 |
| P&L t-stat, gross, unsmoothed | 0.40 | 0.37 |
| Sharpe, gross, best-net half-life | 0.33 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **0.30** | -0.01 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.15 | 0.11 | 0.05 | 0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.08 | -0.04 | 0.02 | -0.05 | -0.00 | -0.03 | -0.02 | 0.06 | -0.02 | -0.03 | -0.02 | 0.04 | 0.03 | 0.01 | 0.03 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.05 | 0.15 | -15.21% | 16.11% | 127.8% |
| 2 | -1.18 | -0.03 | -5.99% | 5.59% | 44.4% |
| 5 | -0.87 | -0.03 | -3.18% | 2.84% | 22.5% |
| 10 | -0.60 | 0.06 | -1.78% | 1.71% | 13.6% |
| 20 | -0.35 | 0.17 | -0.89% | 1.07% | 8.5% |
| 40 | -0.13 | 0.30 | -0.29% | 0.74% | 5.8% |
| 60 | -0.07 | 0.33 | -0.15% | 0.62% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | -0.12 | -0.23 | -0.28 | 0.02 | -0.16 | 0.26 | -0.28 | 0.27 | -0.31 | -0.08 | -0.06 | 0.29 | 0.21 | 0.05 | 0.23 | -0.09 | 0.07 | -0.38 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | 1.83 | 1.38 | -0.33 | -2.68 | 1.83 | 1.38 |
| 2013 | 0.06 | -0.27 | -0.72 | -1.79 | -4.52 | -0.27 | -0.72 |
| 2014 | -0.38 | 0.73 | 0.18 | -1.76 | -4.27 | 0.73 | 0.18 |
| 2015 | -0.30 | 0.57 | 0.09 | 1.34 | -1.18 | 0.57 | 0.09 |
| 2016 | 0.48 | 0.61 | 0.13 | 0.76 | -2.50 | 0.61 | 0.13 |
| 2017 | 1.16 | 1.18 | 0.67 | 1.76 | -1.39 | 1.18 | 0.67 |
| 2018 | -0.16 | 1.60 | 1.06 | 1.17 | -1.61 | 1.60 | 1.06 |
| 2019 | -0.07 | 0.35 | -0.13 | -1.61 | -4.22 | 0.35 | -0.13 |
| 2020 | 0.96 | 0.04 | -0.23 | -0.31 | -1.90 | 0.04 | -0.23 |
| 2021 | 0.86 | -1.31 | -1.58 | 1.21 | 0.04 | -1.31 | -1.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: -15% of the gross P&L (29% of the absolute contributions); top 10 names: -109%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.86% against 0.72%).
- Against the market: long side -0.34% a year (Sharpe -0.18), short side 1.00% (Sharpe 0.45; positive = its names lagged the market); long share -51%. Raw: long 7.52%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.00 | 0.16 |
| mid | -40% | -0.29% | -0.23 | 0.24 |
| high | 139% | 1.00% | 0.52 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.206% | -28.5% | 1491 |
| CVETV@2019-02-05 | CVET | -0.149% | -20.6% | 483 |
| TERP@2014-07-18 |  | -0.132% | -18.3% | 1281 |
| WFR@2004-01-02 | SUNE | 0.128% | 17.7% | 670 |
| ACB@2018-10-23 | ACB | 0.127% | 17.6% | 336 |
| GEB@2004-01-02 | INO | -0.117% | -16.3% | 1303 |
| FDX@2004-01-02 | FDX | -0.114% | -15.8% | 2517 |
| LYFT@2019-03-29 | LYFT | -0.113% | -15.7% | 441 |
| VRX@2004-01-02 | BHC | -0.110% | -15.3% | 2517 |
| PLUG@2004-01-02 | PLUG | -0.101% | -14.0% | 441 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.03062 | -35.8% | 1.0968% | 15.2% |  |
| 2016-05-31 | CLF@2004-01-02 | CLF | 0.02452 | 39.4% | 0.9666% | 13.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.01298 | 68.6% | -0.8905% | -12.4% |  |
| 2020-06-23 | GEB@2004-01-02 | INO | -0.02032 | 41.0% | -0.8328% | -11.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00865 | 95.2% | -0.8240% | -11.4% |  |
| 2021-02-16 | APHA@2018-11-02 | APHA | -0.02851 | 28.3% | -0.8062% | -11.2% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.01084 | 72.7% | -0.7881% | -10.9% |  |
| 2013-11-07 | ODP@2004-01-02 | ODP | -0.08834 | -8.7% | 0.7653% | 10.6% |  |
| 2021-05-14 | DKNG@2020-04-24 | DKNG | 0.07156 | 9.5% | 0.6809% | 9.5% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | -0.01405 | 47.1% | -0.6622% | -9.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: 98% of the gross P&L (52% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.79% against 1.08%).
- Against the market: long side 1.21% a year (Sharpe 0.23), short side -0.10% (Sharpe -0.02; positive = its names lagged the market); long share 109%. Raw: long 6.20%, short -5.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.38% | 0.12 | 0.17 |
| mid | 4% | 0.04% | 0.01 | 0.18 |
| high | 61% | 0.66% | 0.10 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APHA@2018-11-02 |  | 0.917% | 85.1% | 83 |
| XRX@2004-01-02 | XRX | -0.459% | -42.6% | 1792 |
| DEPO@2004-01-02 | ASRT | 0.433% | 40.3% | 875 |
| WMT@2004-01-02 | WMT | -0.421% | -39.1% | 1792 |
| JCP@2004-01-02 | JCP | -0.420% | -39.0% | 1025 |
| FCEL@2004-01-02 | FCEL | 0.393% | 36.5% | 180 |
| CACC@2004-01-02 | CACC | 0.389% | 36.1% | 1553 |
| AMC@2013-12-18 | AMC | -0.369% | -34.2% | 1113 |
| TDOC@2015-07-01 | TDOC | 0.360% | 33.4% | 940 |
| WYNN@2004-01-02 | WYNN | -0.350% | -32.5% | 1792 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.25382 | -35.8% | 9.0911% | 84.5% |  |
| 2015-09-30 | DEPO@2004-01-02 | DEPO | 0.18665 | 21.6% | 4.0340% | 37.5% |  |
| 2020-03-12 | TDOC@2015-07-01 | TDOC | -0.29242 | -13.5% | 3.9585% | 36.8% |  |
| 2021-02-02 | CACC@2004-01-02 | CACC | -0.37104 | -10.5% | 3.9007% | 36.3% |  |
| 2014-11-18 | WFR@2004-01-02 | SUNE | -0.13019 | 29.3% | -3.8171% | -35.5% |  |
| 2013-02-28 | JCP@2004-01-02 | JCP | 0.21973 | -17.0% | -3.7279% | -34.7% |  |
| 2015-10-01 | ILMN@2004-01-02 | ILMN | -0.29155 | -10.6% | 3.0859% | 28.7% |  |
| 2021-04-26 | AMC@2013-12-18 | AMC | -0.21356 | 13.2% | -2.8166% | -26.2% |  |
| 2020-04-27 | WYNN@2004-01-02 | WYNN | -0.34913 | 8.0% | -2.8072% | -26.1% |  |
| 2021-11-09 | CRON@2018-02-27 | CRON | 0.17800 | -15.1% | -2.6793% | -24.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.27 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **14,226**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
