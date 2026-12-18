# r2_pa7_resid_on_id_split__ont

PA7 with the overnight leg including the overnight residual of t itself (ON-t: close of t-1 -> open of t).

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.20** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.96 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.21 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 12% / 7% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.00 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -1.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.06 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -0.01% |
| daily turnover | 12.1% |
| cost-model cost a year | 3.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.86% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.20 | 0.97 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.96 | 0.88 |
| residual Sharpe after momentum and reversal | 0.96 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 1.21 | 0.98 |
| rank IC x 100 | -0.10 | -0.08 |
| IC t-stat | -1.00 | -0.78 |
| P&L t-stat, gross, unsmoothed | 2.06 | 1.88 |
| Sharpe, gross, best-net half-life | 0.88 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | 0.09 |
| best-net half-life | 20 | 20 |
| style R² | 0.46 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.20 | **0.96** | -0.03 | 0.37 | 0.49 |
| unsmoothed (h0) | 0.96 | 0.53 | 0.01 | 0.45 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.30 | 0.00 | -0.15 | 0.11 | 0.27 | -0.29 | -0.51 | -0.07 | -0.22 | 0.15 | 0.24 | 0.18 | 0.18 | -0.02 | 0.46 | -0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.59 | 0.96 | -5.35% | 7.09% | 56.3% |
| 2 | -0.97 | 1.16 | -1.91% | 3.95% | 31.3% |
| 5 | -0.34 | 1.20 | -0.68% | 2.80% | 22.2% |
| 10 | -0.04 | 1.13 | -0.08% | 2.08% | 16.5% |
| 20 | -0.00 | 0.88 | -0.01% | 1.52% | 12.1% |
| 40 | -0.12 | 0.54 | -0.26% | 1.12% | 8.9% |
| 60 | -0.24 | 0.32 | -0.52% | 0.95% | 7.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | 0.03 | 0.09 | 0.06 | 0.05 | 0.04 | 0.07 | 0.07 | 0.10 | 0.12 | 0.16 | 0.12 | 0.13 | 0.11 | 0.09 | 0.07 | -0.04 | -0.14 | -0.10 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | 1.42 | -1.16 | 2.22 | -4.63 | 2.11 | 0.87 |
| 2013 | 0.06 | 2.09 | -1.02 | 3.23 | -4.33 | 1.51 | -0.09 |
| 2014 | -0.12 | 1.33 | -0.68 | 0.44 | -4.96 | 0.01 | -1.09 |
| 2015 | -0.07 | 0.71 | -1.48 | 0.85 | -4.85 | -0.50 | -1.55 |
| 2016 | -0.46 | 0.57 | -1.53 | -0.48 | -5.76 | 0.66 | -0.47 |
| 2017 | 0.47 | 2.34 | -0.28 | 2.95 | -3.51 | 1.58 | 0.20 |
| 2018 | -0.25 | -1.43 | -3.78 | -0.12 | -5.95 | -2.15 | -3.20 |
| 2019 | -0.63 | 0.75 | -1.41 | -1.49 | -7.39 | 0.68 | -0.41 |
| 2020 | -0.09 | 1.49 | 0.79 | 1.58 | 0.12 | 1.50 | 1.05 |
| 2021 | 0.13 | 3.38 | 2.01 | 1.87 | -1.61 | 3.33 | 2.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.20

- Top 1% of name-days: 59% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 2.31% against 2.38%).
- Against the market: long side 1.24% a year (Sharpe 1.16), short side 1.14% (Sharpe 1.10; positive = its names lagged the market); long share 52%. Raw: long 9.12%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.54% | 0.54 | 0.34 |
| mid | 42% | 1.01% | 1.11 | 0.33 |
| high | 35% | 0.83% | 0.97 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.057% | 2.4% | 2199 |
| TGI@2004-01-02 | TGI | 0.040% | 1.7% | 2517 |
| INSM@2004-01-02 | INSM | 0.034% | 1.4% | 1994 |
| GLNG@2004-01-02 | GLNG | 0.032% | 1.4% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.028% | 1.2% | 1553 |
| ONCE@2015-01-30 |  | -0.027% | -1.1% | 893 |
| MGNX@2013-10-10 | MGNX | 0.026% | 1.1% | 1471 |
| UNFI@2004-01-02 | UNFI | -0.025% | -1.1% | 2517 |
| MTW@2004-01-02 | MTW | 0.025% | 1.1% | 2328 |
| PBYI@2012-10-19 | PBYI | -0.025% | -1.0% | 1910 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00144 | 170.8% | 0.2462% | 1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00157 | 120.1% | -0.1881% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00091 | 193.5% | 0.1757% | 0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00130 | 130.0% | 0.1693% | 0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00113 | 146.0% | 0.1649% | 0.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00086 | 172.2% | 0.1477% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00086 | 171.6% | 0.1469% | 0.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00137 | 103.9% | 0.1421% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00125 | 109.7% | 0.1369% | 0.6% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00165 | 81.1% | -0.1340% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.96

- Top 1% of name-days: 75% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 1.96% against 1.98%).
- Against the market: long side 1.10% a year (Sharpe 0.99), short side 0.89% (Sharpe 0.82; positive = its names lagged the market); long share 55%. Raw: long 8.98%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.49% | 0.49 | 0.33 |
| mid | 41% | 0.82% | 0.85 | 0.33 |
| high | 34% | 0.67% | 0.80 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | -0.039% | -2.0% | 1696 |
| CWEI@2004-01-02 |  | -0.030% | -1.5% | 1338 |
| GLNG@2004-01-02 | GLNG | 0.029% | 1.5% | 2517 |
| NBL@2004-01-02 |  | 0.027% | 1.4% | 2206 |
| CLNE@2007-05-25 | CLNE | 0.027% | 1.3% | 1048 |
| TGI@2004-01-02 | TGI | 0.026% | 1.3% | 2517 |
| MTDR@2012-02-02 | MTDR | -0.025% | -1.2% | 1887 |
| WNC@2004-01-02 | WNC | 0.023% | 1.2% | 2477 |
| VNE@2018-07-02 | VNE | 0.023% | 1.2% | 497 |
| LPX@2004-01-02 | LPX | -0.023% | -1.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00081 | 230.9% | 0.1865% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00091 | 193.5% | 0.1752% | 0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00095 | 172.2% | -0.1639% | -0.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00118 | 109.7% | 0.1295% | 0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00104 | 120.1% | -0.1245% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00072 | 170.8% | 0.1233% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00098 | 119.6% | 0.1176% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00069 | 168.1% | 0.1167% | 0.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00112 | 103.9% | 0.1159% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00117 | 95.1% | -0.1108% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.31 | -0.05 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **19,700**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
