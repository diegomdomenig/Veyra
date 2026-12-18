# r2_fc6_sue_streak__frac_vs

__frac sized by inverse volatility.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.61 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.79 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -57% / 11% / 35% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 2.11 |
| IC t-stat (Newey-West, 10 lags) | 6.33 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 20% |
| event IC (scored names only), mean / t-stat | 0.0060 / 6.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.35 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.63 | 0.25 |
| residual Sharpe after momentum and reversal | 0.61 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.44 |
| rank IC x 100 | 0.52 | 0.67 |
| IC t-stat | 6.33 | 6.04 |
| P&L t-stat, gross, unsmoothed | 2.06 | 0.78 |
| Sharpe, gross, best-net half-life | 0.72 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.72 | **0.61** | 0.07 | 0.01 | 0.08 |
| unsmoothed (h0) | 0.63 | 0.46 | 0.12 | 0.02 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.04 | -0.05 | 0.10 | -0.04 | -0.03 | 0.27 | -0.04 | 0.39 | 0.02 | -0.14 | -0.21 | 0.11 | -0.16 | 0.19 | 0.27 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.63 | -0.36% | 0.90% | 7.2% |
| 2 | -0.23 | 0.40 | -0.29% | 0.55% | 4.3% |
| 5 | -0.12 | 0.42 | -0.15% | 0.42% | 3.3% |
| 10 | 0.02 | 0.51 | 0.03% | 0.34% | 2.7% |
| 20 | 0.08 | 0.55 | 0.09% | 0.32% | 2.5% |
| 40 | 0.16 | 0.65 | 0.19% | 0.31% | 2.5% |
| 60 | 0.24 | 0.72 | 0.27% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.49 | 0.48 | 0.46 | 0.43 | 0.44 | 0.45 | 0.45 | 0.44 | 0.42 | 0.42 | 0.44 | 0.44 | 0.45 | 0.44 | 0.43 | 0.43 | 0.42 | 0.41 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | -0.13 | -0.62 | 0.29 | -0.79 | -0.13 | -0.62 |
| 2013 | 0.56 | 0.91 | 0.26 | 0.40 | -0.95 | 0.91 | 0.26 |
| 2014 | 0.38 | 1.23 | 0.63 | 0.93 | -0.46 | 1.23 | 0.63 |
| 2015 | 1.00 | 1.70 | 1.15 | 2.16 | 1.09 | 1.70 | 1.15 |
| 2016 | 0.15 | -0.59 | -1.06 | -0.58 | -1.48 | -0.59 | -1.06 |
| 2017 | 1.05 | 1.70 | 1.15 | 1.91 | 0.74 | 1.70 | 1.15 |
| 2018 | 0.26 | 0.81 | 0.28 | 0.22 | -0.91 | 0.81 | 0.28 |
| 2019 | 0.31 | 0.62 | 0.13 | 0.27 | -0.81 | 0.62 | 0.13 |
| 2020 | 0.01 | -0.21 | -0.62 | -0.55 | -1.11 | -0.21 | -0.62 |
| 2021 | 0.93 | 1.93 | 1.55 | 2.43 | 1.69 | 1.93 | 1.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.72

- Top 1% of name-days: -57% of the gross P&L (11% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 0.90% against 0.83%).
- Against the market: long side 0.75% a year (Sharpe 0.54), short side 0.08% (Sharpe 0.06; positive = its names lagged the market); long share 91%. Raw: long 8.62%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.21% | 0.32 | 0.30 |
| mid | 60% | 0.50% | 0.70 | 0.33 |
| high | 15% | 0.12% | 0.18 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DPZ@2004-07-13 | DPZ | 0.046% | 5.6% | 2376 |
| POOL@2004-01-02 | POOL | 0.044% | 5.3% | 2517 |
| MTD@2004-01-02 | MTD | 0.043% | 5.2% | 2517 |
| IDXX@2004-01-02 | IDXX | 0.033% | 4.0% | 2517 |
| MKTX@2004-11-05 | MKTX | 0.033% | 3.9% | 2306 |
| TMO@2004-01-02 | TMO | 0.032% | 3.9% | 2517 |
| UBNT@2011-10-14 | UI | 0.030% | 3.6% | 2240 |
| CTAS@2004-01-02 | CTAS | 0.029% | 3.5% | 2517 |
| CROX@2006-02-08 | CROX | 0.028% | 3.4% | 2310 |
| BAC@2004-01-02 | BAC | -0.028% | -3.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00093 | 171.6% | -0.1587% | -1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00042 | 230.9% | 0.0981% | 1.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00095 | 101.1% | 0.0959% | 1.2% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00123 | 71.5% | -0.0876% | -1.1% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00107 | 80.4% | -0.0862% | -1.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00091 | -89.9% | 0.0822% | 1.0% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00065 | 124.5% | -0.0806% | -1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00060 | 130.0% | 0.0781% | 0.9% |  |
| 2020-05-07 | TWLO@2016-06-23 | TWLO | -0.00196 | 39.6% | -0.0777% | -0.9% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00131 | 58.5% | 0.0768% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.63

- Top 1% of name-days: -76% of the gross P&L (10% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 0.84% against 0.79%).
- Against the market: long side 0.69% a year (Sharpe 0.46), short side 0.09% (Sharpe 0.07; positive = its names lagged the market); long share 89%. Raw: long 8.56%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.26% | 0.39 | 0.29 |
| mid | 48% | 0.38% | 0.53 | 0.33 |
| high | 19% | 0.15% | 0.20 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DPZ@2004-07-13 | DPZ | 0.036% | 4.6% | 2095 |
| MTD@2004-01-02 | MTD | 0.035% | 4.4% | 2371 |
| POOL@2004-01-02 | POOL | 0.034% | 4.3% | 2248 |
| IDXX@2004-01-02 | IDXX | 0.033% | 4.2% | 2384 |
| CROX@2006-02-08 | CROX | 0.033% | 4.2% | 2079 |
| MKTX@2004-11-05 | MKTX | 0.030% | 3.7% | 2196 |
| NOC@2004-01-02 | NOC | 0.029% | 3.7% | 2388 |
| CTAS@2004-01-02 | CTAS | 0.029% | 3.7% | 2266 |
| TMO@2004-01-02 | TMO | 0.029% | 3.6% | 2381 |
| PAYC@2014-04-15 | PAYC | 0.028% | 3.6% | 1525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00085 | 171.6% | -0.1459% | -1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00110 | 130.0% | 0.1435% | 1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00062 | 230.9% | 0.1423% | 1.8% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00154 | 71.5% | -0.1099% | -1.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00077 | 120.1% | -0.0929% | -1.2% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00090 | -89.9% | 0.0808% | 1.0% | yes |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00096 | 80.4% | -0.0775% | -1.0% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | 0.00170 | 44.0% | 0.0746% | 0.9% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00110 | 66.2% | 0.0726% | 0.9% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00110 | 65.8% | 0.0725% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.55 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **47,532**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
