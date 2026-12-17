# r2_pm2_resid_mom_pca__common_k5_sum

PCA factor part, 12-1 unscaled sum, 5 factors.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 16% / 6% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 3.04 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 3.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.39 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.57 |
| Sharpe, net of the cost model ($100M) | 0.36 |
| annual return, net of 5 bps | 2.32% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / 1.75% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.77 | 0.52 |
| residual Sharpe after momentum and reversal | 0.71 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.53 |
| rank IC x 100 | 0.46 | 0.55 |
| IC t-stat | 3.04 | 2.40 |
| P&L t-stat, gross, unsmoothed | 2.39 | 1.69 |
| Sharpe, gross, best-net half-life | 0.73 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.36 |
| best-net half-life | 5 | 2 |
| style R² | 0.28 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **0.71** | 0.45 | -0.05 | 0.25 |
| unsmoothed (h0) | 0.77 | 0.71 | 0.45 | -0.05 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.20 | -0.14 | 0.01 | 0.03 | -0.08 | 0.42 | 0.08 | 0.16 | 0.14 | -0.13 | -0.21 | -0.15 | -0.04 | 0.08 | 0.28 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.44 | 0.77 | 1.83% | 1.10% | 8.7% |
| 2 | 0.56 | 0.75 | 2.30% | 0.56% | 4.5% |
| 5 | 0.56 | 0.73 | 2.32% | 0.44% | 3.5% |
| 10 | 0.53 | 0.68 | 2.15% | 0.38% | 3.0% |
| 20 | 0.44 | 0.59 | 1.79% | 0.35% | 2.8% |
| 40 | 0.36 | 0.50 | 1.44% | 0.33% | 2.6% |
| 60 | 0.34 | 0.48 | 1.33% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.45 | 0.46 | 0.46 | 0.47 | 0.47 | 0.47 | 0.48 | 0.47 | 0.46 | 0.46 | 0.45 | 0.45 | 0.45 | 0.46 | 0.46 | 0.46 | 0.44 | 0.43 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 0.68 | 0.17 | 0.68 | 0.17 | 0.78 | 0.53 |
| 2013 | 0.61 | 1.34 | 0.88 | 1.34 | 0.88 | 1.53 | 1.29 |
| 2014 | -0.07 | 0.52 | 0.09 | 0.52 | 0.09 | 0.04 | -0.19 |
| 2015 | 1.28 | 1.54 | 1.36 | 1.54 | 1.36 | 1.59 | 1.49 |
| 2016 | 0.53 | 0.82 | 0.49 | 0.82 | 0.49 | 0.52 | 0.35 |
| 2017 | -0.15 | -0.75 | -1.13 | -0.75 | -1.13 | -1.00 | -1.20 |
| 2018 | 0.22 | 1.28 | 0.71 | 1.28 | 0.71 | 1.17 | 0.92 |
| 2019 | 1.01 | 0.66 | 0.26 | 0.66 | 0.26 | 0.61 | 0.42 |
| 2020 | 0.62 | 1.49 | 1.26 | 1.49 | 1.26 | 1.63 | 1.48 |
| 2021 | 0.07 | 0.09 | -0.15 | 0.09 | -0.15 | 0.19 | 0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: 27% of the gross P&L (16% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 3.13% against 3.18%).
- Against the market: long side 1.37% a year (Sharpe 0.68), short side 1.78% (Sharpe 0.61; positive = its names lagged the market); long share 44%. Raw: long 9.22%, short -6.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.82% | 0.51 | 0.35 |
| mid | 33% | 1.06% | 0.59 | 0.34 |
| high | 41% | 1.30% | 0.82 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.093% | -2.9% | 1839 |
| AMC@2013-12-18 | AMC | 0.070% | 2.2% | 1398 |
| ESPR@2004-01-02 | ESPR | -0.063% | -2.0% | 1734 |
| OIS@2004-01-02 | OIS | 0.058% | 1.8% | 2075 |
| ZONA@2004-01-02 | RPRX | 0.058% | 1.8% | 674 |
| SDRL@2010-04-15 | SDRL | 0.056% | 1.8% | 1151 |
| TROX@2012-06-18 | TROX | 0.052% | 1.6% | 1502 |
| CHK@2004-01-02 | CHK | 0.051% | 1.6% | 1281 |
| GMCR@2004-01-02 |  | -0.050% | -1.6% | 1068 |
| OLG@2004-01-02 | BRS | 0.050% | 1.6% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00193 | 295.4% | -0.5691% | -1.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00376 | 95.2% | 0.3577% | 1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00231 | 140.1% | -0.3233% | -1.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00328 | 70.5% | -0.2315% | -0.7% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00335 | 66.2% | -0.2214% | -0.7% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00258 | 84.4% | -0.2175% | -0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00186 | 112.2% | 0.2084% | 0.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00304 | 68.6% | 0.2083% | 0.7% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00184 | 108.3% | 0.1993% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00125 | 151.2% | 0.1894% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.45 | 0.77 |

## Trials

Trials in this window, every evaluation counted: **3,460**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
