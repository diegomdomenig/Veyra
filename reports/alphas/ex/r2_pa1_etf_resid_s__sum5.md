# r2_pa1_etf_resid_s__sum5

Minus the last 5 in-window ETF residuals over sd x sqrt 5, no OU fit (d).

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.50 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.02 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 13% / -4% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.04 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.52 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 15.5% |
| cost-model cost a year | 4.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / 1.05% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.75 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.64 | 0.56 |
| residual Sharpe after momentum and reversal | 0.50 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.84 |
| rank IC x 100 | 0.01 | 0.01 |
| IC t-stat | 0.04 | 0.11 |
| P&L t-stat, gross, unsmoothed | 1.52 | 1.34 |
| Sharpe, gross, best-net half-life | 0.92 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.12 |
| best-net half-life | 20 | 40 |
| style R² | 0.48 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.94 | **0.50** | 0.08 | 0.51 | 0.56 |
| unsmoothed (h0) | 0.64 | -0.20 | 0.08 | 0.65 | 0.82 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.31 | 0.08 | -0.10 | 0.05 | 0.22 | 0.11 | -0.63 | 0.13 | -0.14 | -0.03 | 0.12 | 0.03 | 0.02 | 0.09 | 0.48 | -1.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.18 | 0.64 | -5.91% | 7.41% | 58.8% |
| 2 | -0.86 | 0.78 | -2.32% | 4.17% | 33.1% |
| 5 | -0.36 | 0.89 | -0.95% | 3.04% | 24.1% |
| 10 | -0.08 | 0.94 | -0.20% | 2.39% | 19.0% |
| 20 | 0.06 | 0.92 | 0.14% | 1.95% | 15.5% |
| 40 | 0.05 | 0.82 | 0.14% | 1.68% | 13.3% |
| 60 | 0.05 | 0.76 | 0.12% | 1.57% | 12.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.06 | 0.11 | 0.09 | 0.09 | 0.08 | 0.11 | 0.12 | 0.14 | 0.12 | 0.12 | 0.13 | 0.12 | 0.07 | 0.09 | 0.16 | 0.04 | -0.05 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | 0.95 | -1.00 | 1.07 | -5.45 | 1.46 | 0.01 |
| 2013 | 0.19 | 0.19 | -2.04 | 2.11 | -5.07 | -0.02 | -1.81 |
| 2014 | -0.19 | 0.77 | -0.64 | 0.07 | -4.50 | 0.08 | -1.02 |
| 2015 | 0.10 | 0.54 | -1.16 | 1.09 | -4.11 | -0.15 | -1.50 |
| 2016 | -0.34 | 1.05 | -0.47 | -0.72 | -5.37 | 1.24 | -0.00 |
| 2017 | 0.28 | 1.48 | -0.68 | 1.09 | -5.73 | 1.81 | 0.09 |
| 2018 | 0.06 | 1.16 | -0.68 | 0.97 | -4.19 | 0.63 | -0.85 |
| 2019 | -0.67 | 0.71 | -0.82 | -1.26 | -5.41 | 1.28 | -0.02 |
| 2020 | 0.23 | 1.30 | 0.86 | 1.45 | 0.30 | 1.32 | 0.93 |
| 2021 | 0.39 | 1.89 | 1.06 | 1.01 | -1.55 | 1.89 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.94

- Top 1% of name-days: 53% of the gross P&L (13% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 2.57% against 2.43%).
- Against the market: long side 1.31% a year (Sharpe 0.97), short side 1.13% (Sharpe 0.83; positive = its names lagged the market); long share 54%. Raw: long 9.16%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.38% | 0.36 | 0.33 |
| mid | 44% | 1.06% | 1.00 | 0.33 |
| high | 41% | 0.99% | 0.81 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.032% | -1.3% | 2014 |
| OPK@2007-06-13 | OPK | -0.028% | -1.1% | 1321 |
| WDR@2004-01-02 | WDR | 0.027% | 1.1% | 2279 |
| MAXR@2017-10-10 | MAXR | 0.026% | 1.1% | 756 |
| STRP@2013-08-01 |  | -0.026% | -1.1% | 565 |
| BTE@2006-03-27 | BTE | -0.026% | -1.1% | 984 |
| INGN@2014-02-14 | INGN | -0.026% | -1.1% | 1616 |
| DSW@2005-06-29 | DBI | 0.025% | 1.0% | 2075 |
| NVTA@2015-02-12 | NVTA | -0.025% | -1.0% | 819 |
| MXWL@2004-01-02 | MXWL | -0.024% | -1.0% | 901 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00115 | 281.1% | -0.3225% | -1.3% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00092 | 229.0% | -0.2117% | -0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00146 | 140.1% | 0.2041% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00101 | 193.5% | -0.1954% | -0.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00225 | 85.8% | -0.1933% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00093 | 171.6% | 0.1603% | 0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00054 | 295.4% | -0.1581% | -0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00134 | 112.4% | -0.1506% | -0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00129 | 112.2% | -0.1443% | -0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00076 | 168.1% | -0.1280% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.64

- Top 1% of name-days: 76% of the gross P&L (11% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.78% against 1.75%).
- Against the market: long side 0.98% a year (Sharpe 0.69), short side 0.77% (Sharpe 0.55; positive = its names lagged the market); long share 56%. Raw: long 8.83%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.30% | 0.27 | 0.33 |
| mid | 47% | 0.83% | 0.74 | 0.33 |
| high | 35% | 0.61% | 0.54 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.032% | -1.9% | 2285 |
| CWEI@2004-01-02 |  | -0.032% | -1.8% | 1338 |
| MXWL@2004-01-02 | MXWL | -0.027% | -1.5% | 901 |
| NAHC@2005-04-21 | HOLI | 0.027% | 1.5% | 2390 |
| SLCA@2012-02-01 | SLCA | 0.026% | 1.5% | 1740 |
| CLF@2004-01-02 | CLF | -0.025% | -1.4% | 2223 |
| BAS@2005-12-09 | BAS | 0.025% | 1.4% | 1383 |
| TRIL@2014-12-19 | TRIL | -0.024% | -1.4% | 215 |
| TEX@2004-01-02 | TEX | 0.023% | 1.3% | 2517 |
| XONE@2013-02-07 |  | -0.023% | -1.3% | 1125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00093 | 188.8% | -0.1754% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00095 | 145.0% | 0.1384% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00076 | 170.8% | 0.1304% | 0.7% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00056 | 229.0% | -0.1281% | -0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00091 | 134.8% | -0.1225% | -0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00096 | 119.6% | 0.1149% | 0.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00121 | 92.7% | -0.1118% | -0.6% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00039 | 281.1% | -0.1107% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00056 | 193.5% | 0.1081% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00108 | 95.1% | -0.1026% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.03 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **1,122**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
