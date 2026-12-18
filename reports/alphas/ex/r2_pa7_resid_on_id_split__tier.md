# r2_pa7_resid_on_id_split__tier

PA7 with lambda 0.5 in the least liquid third (63-session dollar volume) and 0 elsewhere.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.22** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.05 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.23 / 1.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 12% / 8% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.31 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.24 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -1.16 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 17.0% |
| cost-model cost a year | 5.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.51% / 1.24% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 1.00 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 1.03 | 0.96 |
| residual Sharpe after momentum and reversal | 1.05 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 1.23 | 1.01 |
| rank IC x 100 | -0.03 | -0.01 |
| IC t-stat | -0.31 | -0.10 |
| P&L t-stat, gross, unsmoothed | 2.24 | 2.07 |
| Sharpe, gross, best-net half-life | 1.15 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.19 |
| best-net half-life | 10 | 20 |
| style R² | 0.56 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.22 | **1.05** | -0.07 | 0.47 | 0.57 |
| unsmoothed (h0) | 1.03 | 0.70 | 0.01 | 0.55 | 0.75 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.34 | 0.01 | -0.13 | 0.09 | 0.28 | -0.22 | -0.62 | -0.02 | -0.24 | 0.13 | 0.24 | 0.15 | 0.18 | 0.00 | 0.56 | -0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.15 | 1.03 | -5.06% | 7.23% | 57.4% |
| 2 | -0.65 | 1.20 | -1.50% | 4.02% | 31.9% |
| 5 | -0.10 | 1.22 | -0.23% | 2.86% | 22.7% |
| 10 | 0.15 | 1.15 | 0.37% | 2.14% | 17.0% |
| 20 | 0.15 | 0.89 | 0.36% | 1.57% | 12.5% |
| 40 | -0.01 | 0.54 | -0.01% | 1.16% | 9.2% |
| 60 | -0.14 | 0.32 | -0.37% | 0.99% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.06 | 0.09 | 0.05 | 0.04 | 0.00 | 0.04 | 0.05 | 0.11 | 0.11 | 0.11 | 0.07 | 0.07 | 0.04 | 0.00 | 0.02 | -0.09 | -0.15 | -0.13 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.72 | -0.59 | 1.87 | -4.51 | 2.27 | 0.70 |
| 2013 | 0.04 | 1.36 | -1.38 | 2.22 | -5.10 | 1.05 | -0.87 |
| 2014 | -0.09 | 1.37 | -0.49 | 0.61 | -4.29 | 0.78 | -0.60 |
| 2015 | -0.03 | 0.61 | -1.28 | 0.85 | -4.36 | 0.10 | -1.22 |
| 2016 | -0.36 | 1.30 | -0.65 | 0.11 | -4.87 | 1.53 | 0.14 |
| 2017 | 0.57 | 2.14 | -0.26 | 3.39 | -2.95 | 1.76 | 0.03 |
| 2018 | -0.02 | -0.57 | -2.69 | 0.81 | -4.60 | -1.08 | -2.51 |
| 2019 | -0.67 | 0.70 | -1.19 | -1.59 | -6.77 | 1.04 | -0.31 |
| 2020 | 0.13 | 1.65 | 1.07 | 1.88 | 0.55 | 1.62 | 1.17 |
| 2021 | 0.11 | 2.73 | 1.57 | 1.48 | -1.45 | 2.79 | 1.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.22

- Top 1% of name-days: 66% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.23 (return a year 2.81% against 2.88%).
- Against the market: long side 1.57% a year (Sharpe 1.23), short side 1.31% (Sharpe 1.08; positive = its names lagged the market); long share 55%. Raw: long 9.45%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.51% | 0.50 | 0.36 |
| mid | 45% | 1.31% | 1.27 | 0.32 |
| high | 37% | 1.06% | 0.98 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.044% | 1.5% | 2199 |
| TGI@2004-01-02 | TGI | 0.036% | 1.3% | 2517 |
| INSM@2004-01-02 | INSM | 0.035% | 1.2% | 1994 |
| GLNG@2004-01-02 | GLNG | 0.035% | 1.2% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.032% | 1.1% | 1553 |
| MGNX@2013-10-10 | MGNX | 0.030% | 1.0% | 1471 |
| MTW@2004-01-02 | MTW | 0.027% | 1.0% | 2328 |
| ZGNX@2010-11-23 | ZGNX | 0.025% | 0.9% | 1532 |
| ONCE@2015-01-30 |  | -0.025% | -0.9% | 893 |
| X@2004-01-02 | X | -0.024% | -0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00156 | 130.0% | 0.2034% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00113 | 170.8% | 0.1936% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00110 | 171.6% | 0.1892% | 0.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00110 | 172.2% | 0.1891% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00092 | 193.5% | 0.1780% | 0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00141 | 120.1% | -0.1695% | -0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00135 | 109.7% | 0.1485% | 0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00100 | 146.0% | 0.1455% | 0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00162 | 81.1% | -0.1315% | -0.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00151 | 85.3% | -0.1285% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.03

- Top 1% of name-days: 69% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 2.38% against 2.43%).
- Against the market: long side 1.36% a year (Sharpe 1.09), short side 1.08% (Sharpe 0.89; positive = its names lagged the market); long share 56%. Raw: long 9.24%, short -6.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.45% | 0.44 | 0.35 |
| mid | 49% | 1.19% | 1.11 | 0.32 |
| high | 33% | 0.79% | 0.81 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.035% | -1.4% | 1338 |
| GLNG@2004-01-02 | GLNG | 0.029% | 1.2% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.027% | 1.1% | 1448 |
| BTE@2006-03-27 | BTE | -0.027% | -1.1% | 943 |
| WNC@2004-01-02 | WNC | 0.026% | 1.1% | 2477 |
| NPO@2004-01-02 | NPO | 0.025% | 1.0% | 2517 |
| NBL@2004-01-02 |  | 0.025% | 1.0% | 2206 |
| WATT@2014-03-28 | WATT | 0.025% | 1.0% | 628 |
| CLNE@2007-05-25 | CLNE | 0.024% | 1.0% | 1048 |
| TGI@2004-01-02 | TGI | 0.024% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00088 | 230.9% | 0.2023% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00097 | 193.5% | 0.1886% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00087 | 170.8% | 0.1494% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00121 | 109.7% | 0.1325% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00074 | 168.1% | 0.1244% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00100 | 119.6% | 0.1195% | 0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00095 | 120.1% | -0.1140% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00081 | 134.8% | -0.1099% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00115 | 95.1% | -0.1096% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00083 | 130.4% | -0.1088% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | 0.03 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **20,778**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
