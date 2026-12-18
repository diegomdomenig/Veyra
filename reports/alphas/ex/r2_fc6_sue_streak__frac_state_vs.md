# r2_fc6_sue_streak__frac_state_vs

8-quarter track record (__frac) as a state signal, sized by inverse volatility.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.67 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.85 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -54% / 11% / 32% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 2.24 |
| IC t-stat (Newey-West, 10 lags) | 6.82 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 20% |
| event IC (scored names only), mean / t-stat | 0.0060 / 6.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.13% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.39 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.67 | 0.29 |
| residual Sharpe after momentum and reversal | 0.67 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.47 |
| rank IC x 100 | 0.52 | 0.67 |
| IC t-stat | 6.82 | 6.34 |
| P&L t-stat, gross, unsmoothed | 2.15 | 0.93 |
| Sharpe, gross, best-net half-life | 0.78 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.78 | **0.67** | 0.07 | 0.01 | 0.07 |
| unsmoothed (h0) | 0.67 | 0.49 | 0.11 | 0.03 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.04 | -0.05 | 0.10 | -0.04 | -0.02 | 0.26 | -0.04 | 0.39 | 0.02 | -0.13 | -0.21 | 0.10 | -0.16 | 0.19 | 0.27 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.67 | 0.19% | 0.39% | 3.1% |
| 2 | 0.12 | 0.61 | 0.15% | 0.34% | 2.7% |
| 5 | 0.12 | 0.60 | 0.14% | 0.33% | 2.6% |
| 10 | 0.13 | 0.60 | 0.15% | 0.32% | 2.5% |
| 20 | 0.16 | 0.64 | 0.19% | 0.31% | 2.5% |
| 40 | 0.22 | 0.71 | 0.26% | 0.31% | 2.4% |
| 60 | 0.29 | 0.78 | 0.33% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.50 | 0.49 | 0.49 | 0.49 | 0.49 | 0.49 | 0.49 | 0.49 | 0.48 | 0.48 | 0.48 | 0.48 | 0.48 | 0.48 | 0.47 | 0.47 | 0.47 | 0.47 | 0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | -0.06 | -0.55 | 0.26 | -0.31 | -0.06 | -0.55 |
| 2013 | 0.62 | 1.02 | 0.38 | 0.98 | 0.26 | 1.02 | 0.38 |
| 2014 | 0.52 | 1.41 | 0.80 | 1.81 | 1.06 | 1.41 | 0.80 |
| 2015 | 1.01 | 1.77 | 1.22 | 1.88 | 1.31 | 1.77 | 1.22 |
| 2016 | 0.15 | -0.60 | -1.08 | -0.71 | -1.20 | -0.60 | -1.08 |
| 2017 | 0.98 | 1.55 | 1.00 | 1.50 | 0.88 | 1.55 | 1.00 |
| 2018 | 0.29 | 1.03 | 0.51 | 0.55 | -0.05 | 1.03 | 0.51 |
| 2019 | 0.27 | 0.83 | 0.34 | 0.08 | -0.49 | 0.83 | 0.34 |
| 2020 | 0.00 | -0.18 | -0.58 | -0.45 | -0.81 | -0.18 | -0.58 |
| 2021 | 0.86 | 1.89 | 1.50 | 2.23 | 1.80 | 1.89 | 1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.78

- Top 1% of name-days: -54% of the gross P&L (11% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 0.95% against 0.89%).
- Against the market: long side 0.75% a year (Sharpe 0.55), short side 0.13% (Sharpe 0.11; positive = its names lagged the market); long share 85%. Raw: long 8.62%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.21% | 0.31 | 0.30 |
| mid | 62% | 0.55% | 0.79 | 0.33 |
| high | 14% | 0.13% | 0.19 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DPZ@2004-07-13 | DPZ | 0.045% | 5.1% | 2376 |
| POOL@2004-01-02 | POOL | 0.043% | 4.8% | 2517 |
| MTD@2004-01-02 | MTD | 0.042% | 4.7% | 2517 |
| IDXX@2004-01-02 | IDXX | 0.032% | 3.6% | 2517 |
| MKTX@2004-11-05 | MKTX | 0.032% | 3.6% | 2306 |
| TMO@2004-01-02 | TMO | 0.031% | 3.5% | 2517 |
| CTAS@2004-01-02 | CTAS | 0.029% | 3.3% | 2517 |
| UBNT@2011-10-14 | UI | 0.029% | 3.2% | 2240 |
| CROX@2006-02-08 | CROX | 0.028% | 3.2% | 2310 |
| GS@2004-01-02 | GS | -0.028% | -3.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00090 | 171.6% | -0.1550% | -1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00044 | 230.9% | 0.1023% | 1.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00093 | 101.1% | 0.0945% | 1.1% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00123 | 71.5% | -0.0882% | -1.0% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00107 | 80.4% | -0.0862% | -1.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00092 | -89.9% | 0.0827% | 0.9% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00063 | 130.0% | 0.0813% | 0.9% |  |
| 2020-05-07 | TWLO@2016-06-23 | TWLO | -0.00194 | 39.6% | -0.0770% | -0.9% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00130 | 58.5% | 0.0757% | 0.9% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | 0.00124 | -60.5% | -0.0750% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: -70% of the gross P&L (11% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 0.88% against 0.83%).
- Against the market: long side 0.64% a year (Sharpe 0.45), short side 0.17% (Sharpe 0.14; positive = its names lagged the market); long share 79%. Raw: long 8.51%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.22% | 0.32 | 0.30 |
| mid | 66% | 0.55% | 0.77 | 0.33 |
| high | 8% | 0.06% | 0.08 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DPZ@2004-07-13 | DPZ | 0.043% | 5.2% | 2376 |
| MTD@2004-01-02 | MTD | 0.040% | 4.8% | 2517 |
| POOL@2004-01-02 | POOL | 0.039% | 4.8% | 2517 |
| TMO@2004-01-02 | TMO | 0.030% | 3.6% | 2517 |
| CTAS@2004-01-02 | CTAS | 0.029% | 3.5% | 2517 |
| MKTX@2004-11-05 | MKTX | 0.029% | 3.5% | 2306 |
| IDXX@2004-01-02 | IDXX | 0.029% | 3.5% | 2517 |
| CROX@2006-02-08 | CROX | 0.029% | 3.5% | 2310 |
| UBNT@2011-10-14 | UI | 0.028% | 3.3% | 2240 |
| PRI@2010-04-01 | PRI | 0.027% | 3.3% | 2302 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00082 | 171.6% | -0.1401% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00053 | 230.9% | 0.1221% | 1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00094 | 130.0% | 0.1217% | 1.5% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00116 | 71.5% | -0.0829% | -1.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00088 | -89.9% | 0.0793% | 1.0% | yes |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00095 | 80.4% | -0.0763% | -0.9% |  |
| 2020-05-07 | TWLO@2016-06-23 | TWLO | -0.00181 | 39.6% | -0.0717% | -0.9% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00159 | -44.4% | 0.0707% | 0.9% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00107 | 65.8% | 0.0707% | 0.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00069 | 101.1% | 0.0699% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.57 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **47,490**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
