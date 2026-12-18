# r2_pa7_resid_on_id_split

Minus the 5-session sum of the intraday (open -> close) PCA residual over its sd, plus 0.5 x the same for the overnight (close -> open) residual (bars to t-1).

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.20** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.96 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.21 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 12% / 7% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.35 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.27 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | 0.05% |
| daily turnover | 12.1% |
| cost-model cost a year | 3.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.86% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.20 | 0.97 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 1.03 | 0.93 |
| residual Sharpe after momentum and reversal | 0.96 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 1.21 | 0.98 |
| rank IC x 100 | -0.03 | -0.02 |
| IC t-stat | -0.35 | -0.17 |
| P&L t-stat, gross, unsmoothed | 2.27 | 2.08 |
| Sharpe, gross, best-net half-life | 0.89 | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.12 |
| best-net half-life | 20 | 20 |
| style R² | 0.48 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.20 | **0.96** | -0.03 | 0.39 | 0.51 |
| unsmoothed (h0) | 1.03 | 0.66 | 0.01 | 0.46 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.30 | -0.00 | -0.15 | 0.11 | 0.27 | -0.29 | -0.52 | -0.07 | -0.22 | 0.15 | 0.24 | 0.18 | 0.18 | -0.02 | 0.48 | -0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.50 | 1.03 | -5.21% | 7.10% | 56.4% |
| 2 | -0.90 | 1.18 | -1.83% | 3.96% | 31.4% |
| 5 | -0.30 | 1.20 | -0.61% | 2.81% | 22.3% |
| 10 | -0.00 | 1.14 | -0.01% | 2.09% | 16.6% |
| 20 | 0.03 | 0.89 | 0.05% | 1.53% | 12.1% |
| 40 | -0.10 | 0.55 | -0.21% | 1.12% | 8.9% |
| 60 | -0.22 | 0.34 | -0.47% | 0.95% | 7.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.06 | 0.08 | 0.06 | 0.04 | 0.02 | 0.05 | 0.05 | 0.10 | 0.16 | 0.17 | 0.12 | 0.14 | 0.13 | 0.06 | 0.06 | -0.06 | -0.13 | -0.11 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 1.33 | -1.20 | 1.71 | -5.15 | 2.07 | 0.84 |
| 2013 | 0.01 | 1.83 | -1.26 | 2.31 | -5.47 | 1.38 | -0.20 |
| 2014 | -0.02 | 1.28 | -0.70 | 0.54 | -4.74 | -0.04 | -1.12 |
| 2015 | 0.04 | 0.78 | -1.38 | 1.05 | -4.58 | -0.46 | -1.49 |
| 2016 | -0.34 | 0.67 | -1.42 | -0.06 | -5.54 | 0.81 | -0.31 |
| 2017 | 0.59 | 2.17 | -0.38 | 3.66 | -2.82 | 1.41 | 0.07 |
| 2018 | -0.18 | -1.19 | -3.49 | 0.01 | -5.73 | -2.00 | -3.03 |
| 2019 | -0.57 | 0.76 | -1.38 | -1.61 | -7.39 | 0.72 | -0.35 |
| 2020 | 0.07 | 1.55 | 0.87 | 1.83 | 0.34 | 1.54 | 1.10 |
| 2021 | 0.17 | 3.29 | 1.97 | 1.74 | -1.51 | 3.29 | 2.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.20

- Top 1% of name-days: 58% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 2.37% against 2.45%).
- Against the market: long side 1.31% a year (Sharpe 1.19), short side 1.15% (Sharpe 1.08; positive = its names lagged the market); long share 53%. Raw: long 9.18%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.57% | 0.57 | 0.34 |
| mid | 42% | 1.04% | 1.12 | 0.33 |
| high | 34% | 0.84% | 0.95 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.059% | 2.4% | 2199 |
| TGI@2004-01-02 | TGI | 0.038% | 1.6% | 2517 |
| INSM@2004-01-02 | INSM | 0.034% | 1.4% | 1994 |
| GLNG@2004-01-02 | GLNG | 0.032% | 1.3% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.028% | 1.2% | 1553 |
| MGNX@2013-10-10 | MGNX | 0.028% | 1.1% | 1471 |
| PBYI@2012-10-19 | PBYI | -0.027% | -1.1% | 1910 |
| ONCE@2015-01-30 |  | -0.026% | -1.1% | 893 |
| MTW@2004-01-02 | MTW | 0.026% | 1.1% | 2328 |
| UNFI@2004-01-02 | UNFI | -0.026% | -1.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00145 | 170.8% | 0.2479% | 1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00156 | 120.1% | -0.1872% | -0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00106 | 172.2% | 0.1830% | 0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00135 | 130.0% | 0.1756% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00088 | 193.5% | 0.1700% | 0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00112 | 146.0% | 0.1641% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00089 | 171.6% | 0.1532% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00123 | 109.7% | 0.1351% | 0.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00127 | 103.9% | 0.1323% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00044 | 295.4% | -0.1290% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.03

- Top 1% of name-days: 65% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 2.09% against 2.14%).
- Against the market: long side 1.20% a year (Sharpe 1.08), short side 0.95% (Sharpe 0.87; positive = its names lagged the market); long share 56%. Raw: long 9.08%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.57% | 0.57 | 0.33 |
| mid | 46% | 0.98% | 1.00 | 0.33 |
| high | 28% | 0.59% | 0.71 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.035% | -1.6% | 1338 |
| GLNG@2004-01-02 | GLNG | 0.031% | 1.4% | 2517 |
| NBL@2004-01-02 |  | 0.029% | 1.4% | 2206 |
| TGI@2004-01-02 | TGI | 0.028% | 1.3% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.027% | -1.2% | 2517 |
| CLNE@2007-05-25 | CLNE | 0.026% | 1.2% | 1048 |
| BWS@2004-01-02 | CAL | 0.025% | 1.2% | 2517 |
| WATT@2014-03-28 | WATT | 0.024% | 1.1% | 628 |
| NPO@2004-01-02 | NPO | 0.024% | 1.1% | 2517 |
| WNC@2004-01-02 | WNC | 0.024% | 1.1% | 2477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00094 | 193.5% | 0.1814% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00078 | 230.9% | 0.1795% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00081 | 170.8% | 0.1389% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00121 | 109.7% | 0.1326% | 0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00109 | 120.1% | -0.1304% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00102 | 119.6% | 0.1214% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00072 | 168.1% | 0.1206% | 0.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00107 | 103.9% | 0.1112% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00116 | 95.1% | -0.1105% | -0.5% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00126 | -85.4% | 0.1078% | 0.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | 0.05 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **19,462**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
