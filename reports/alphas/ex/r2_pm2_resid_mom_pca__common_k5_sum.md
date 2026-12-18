# r2_pm2_resid_mom_pca__common_k5_sum

PCA factor part, 12-1 unscaled sum, 5 factors.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.73 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 16% / 6% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 0.91 |
| IC t-stat (Newey-West, 10 lags) | 2.92 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 2.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.26 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.32 |
| annual return, net of 5 bps | 2.13% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 1.63% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.48 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.48 |
| residual Sharpe after momentum and reversal | 0.66 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.50 |
| rank IC x 100 | 0.44 | 0.51 |
| IC t-stat | 2.92 | 2.27 |
| P&L t-stat, gross, unsmoothed | 2.26 | 1.56 |
| Sharpe, gross, best-net half-life | 0.69 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 | 0.32 |
| best-net half-life | 5 | 2 |
| style R² | 0.27 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.66** | 0.44 | -0.05 | 0.24 |
| unsmoothed (h0) | 0.72 | 0.66 | 0.44 | -0.05 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.20 | -0.15 | 0.02 | 0.03 | -0.11 | 0.40 | 0.07 | 0.14 | 0.15 | -0.19 | -0.23 | -0.14 | -0.06 | 0.05 | 0.27 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.39 | 0.72 | 1.62% | 1.11% | 8.8% |
| 2 | 0.51 | 0.71 | 2.11% | 0.56% | 4.5% |
| 5 | 0.52 | 0.69 | 2.13% | 0.44% | 3.5% |
| 10 | 0.48 | 0.64 | 1.96% | 0.38% | 3.0% |
| 20 | 0.40 | 0.55 | 1.60% | 0.35% | 2.8% |
| 40 | 0.32 | 0.46 | 1.25% | 0.33% | 2.6% |
| 60 | 0.30 | 0.44 | 1.16% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.44 | 0.44 | 0.44 | 0.46 | 0.46 | 0.45 | 0.46 | 0.46 | 0.45 | 0.45 | 0.44 | 0.44 | 0.44 | 0.45 | 0.45 | 0.45 | 0.44 | 0.42 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 0.63 | 0.12 | 0.63 | 0.12 | 0.72 | 0.47 |
| 2013 | 0.51 | 1.16 | 0.69 | 1.16 | 0.69 | 1.36 | 1.13 |
| 2014 | -0.07 | 0.60 | 0.15 | 0.60 | 0.15 | 0.13 | -0.10 |
| 2015 | 1.35 | 1.58 | 1.39 | 1.58 | 1.39 | 1.63 | 1.53 |
| 2016 | 0.55 | 0.85 | 0.52 | 0.85 | 0.52 | 0.55 | 0.38 |
| 2017 | -0.12 | -0.74 | -1.12 | -0.74 | -1.12 | -1.00 | -1.19 |
| 2018 | 0.21 | 1.16 | 0.56 | 1.16 | 0.56 | 1.05 | 0.79 |
| 2019 | 0.94 | 0.44 | 0.02 | 0.44 | 0.02 | 0.40 | 0.20 |
| 2020 | 0.61 | 1.43 | 1.19 | 1.43 | 1.19 | 1.58 | 1.43 |
| 2021 | 0.05 | 0.07 | -0.17 | 0.07 | -0.17 | 0.16 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: 29% of the gross P&L (16% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 2.97% against 2.98%).
- Against the market: long side 1.31% a year (Sharpe 0.66), short side 1.64% (Sharpe 0.56; positive = its names lagged the market); long share 44%. Raw: long 9.18%, short -6.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.79% | 0.50 | 0.35 |
| mid | 32% | 0.96% | 0.54 | 0.34 |
| high | 41% | 1.22% | 0.78 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.095% | -3.2% | 1839 |
| AMC@2013-12-18 | AMC | 0.067% | 2.3% | 1398 |
| ESPR@2013-06-26 | ESPR | -0.063% | -2.1% | 1734 |
| OIS@2004-01-02 | OIS | 0.058% | 2.0% | 2075 |
| ZONA@2004-01-02 | RPRX | 0.058% | 2.0% | 674 |
| SDRL@2010-04-15 | SDRL | 0.055% | 1.9% | 1151 |
| CHK@2004-01-02 | CHK | 0.051% | 1.7% | 1281 |
| TROX@2012-06-18 | TROX | 0.051% | 1.7% | 1502 |
| GMCR@2004-01-02 |  | -0.050% | -1.7% | 1068 |
| LXU@2004-01-02 | LXU | 0.049% | 1.6% | 1592 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00199 | 295.4% | -0.5877% | -2.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00366 | 95.2% | 0.3482% | 1.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00222 | 140.1% | -0.3109% | -1.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00254 | 103.9% | -0.2634% | -0.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00317 | 70.5% | -0.2233% | -0.8% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00336 | 66.2% | -0.2224% | -0.7% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00256 | 84.4% | -0.2156% | -0.7% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00188 | 108.3% | 0.2036% | 0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00181 | 112.2% | 0.2027% | 0.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00295 | 68.6% | 0.2025% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.41 | 0.78 |

## Trials

Trials in this window, every evaluation counted: **9,382**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
