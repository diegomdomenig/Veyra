# r2_pm2_resid_mom_pca__common_k10

PCA factor part, 12-1 T-stat, 10 factors.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.56 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.66 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 15% / 8% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.00 |
| IC t-stat (Newey-West, 10 lags) | 3.29 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0048 / 3.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.15 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 1.60% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 1.52% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.46 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.46 |
| residual Sharpe after momentum and reversal | 0.56 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.50 |
| rank IC x 100 | 0.48 | 0.83 |
| IC t-stat | 3.29 | 3.67 |
| P&L t-stat, gross, unsmoothed | 2.15 | 1.44 |
| Sharpe, gross, best-net half-life | 0.66 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.29 |
| best-net half-life | 5 | 2 |
| style R² | 0.34 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.66 | **0.56** | 0.44 | -0.02 | 0.33 |
| unsmoothed (h0) | 0.65 | 0.53 | 0.45 | 0.00 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.16 | -0.13 | 0.09 | -0.01 | -0.09 | 0.48 | 0.05 | 0.23 | 0.17 | -0.23 | -0.24 | -0.16 | -0.09 | 0.10 | 0.34 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.26 | 0.65 | 0.90% | 1.15% | 9.1% |
| 2 | 0.43 | 0.66 | 1.50% | 0.57% | 4.5% |
| 5 | 0.46 | 0.66 | 1.60% | 0.43% | 3.4% |
| 10 | 0.45 | 0.63 | 1.53% | 0.37% | 2.9% |
| 20 | 0.41 | 0.58 | 1.37% | 0.33% | 2.7% |
| 40 | 0.38 | 0.55 | 1.27% | 0.32% | 2.5% |
| 60 | 0.39 | 0.56 | 1.28% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.47 | 0.49 | 0.50 | 0.50 | 0.51 | 0.51 | 0.52 | 0.52 | 0.50 | 0.50 | 0.49 | 0.47 | 0.47 | 0.48 | 0.48 | 0.47 | 0.46 | 0.44 | 0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 0.55 | 0.19 | 0.40 | -0.22 | 0.58 | 0.29 |
| 2013 | 0.45 | 0.98 | 0.64 | 0.91 | 0.34 | 1.08 | 0.80 |
| 2014 | 0.31 | 0.87 | 0.53 | 0.97 | 0.38 | 0.77 | 0.48 |
| 2015 | 1.67 | 1.95 | 1.79 | 1.91 | 1.65 | 1.96 | 1.82 |
| 2016 | 0.37 | 0.39 | 0.13 | 0.49 | 0.05 | 0.26 | 0.03 |
| 2017 | 0.21 | 0.32 | 0.01 | 0.41 | -0.12 | 0.26 | -0.00 |
| 2018 | -0.26 | -0.39 | -0.83 | -0.43 | -1.22 | -0.30 | -0.65 |
| 2019 | 0.78 | 0.68 | 0.39 | 0.60 | 0.10 | 0.63 | 0.40 |
| 2020 | 0.64 | 1.20 | 1.04 | 1.17 | 0.93 | 1.14 | 1.00 |
| 2021 | 0.33 | -0.14 | -0.31 | -0.14 | -0.41 | -0.06 | -0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.66

- Top 1% of name-days: 45% of the gross P&L (15% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 2.30% against 2.32%).
- Against the market: long side 0.79% a year (Sharpe 0.41), short side 1.51% (Sharpe 0.71; positive = its names lagged the market); long share 34%. Raw: long 8.66%, short -6.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.80% | 0.58 | 0.34 |
| mid | 31% | 0.71% | 0.50 | 0.33 |
| high | 35% | 0.80% | 0.53 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GMCR@2004-01-02 |  | -0.062% | -2.7% | 1068 |
| STRP@2013-08-01 |  | 0.061% | 2.6% | 565 |
| FLGT@2016-09-29 | FLGT | 0.055% | 2.4% | 442 |
| OSTK@2004-01-02 | OSTK | 0.049% | 2.1% | 2181 |
| PBYI@2012-10-19 | PBYI | -0.046% | -2.0% | 1839 |
| IPOA@2017-09-29 | SPCE | 0.045% | 2.0% | 545 |
| TROX@2012-06-18 | TROX | 0.045% | 1.9% | 1502 |
| PTC@2004-01-02 | PAR | 0.042% | 1.8% | 442 |
| NVAX@2004-01-02 | NVAX | 0.042% | 1.8% | 985 |
| PTCT@2013-06-20 | PTCT | -0.037% | -1.6% | 1734 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00087 | 295.4% | -0.2558% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00145 | 171.6% | 0.2490% | 1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00138 | 151.2% | 0.2087% | 0.9% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00285 | 66.2% | -0.1889% | -0.8% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00206 | 91.1% | 0.1880% | 0.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00175 | 103.9% | -0.1815% | -0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00125 | 145.0% | -0.1811% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00091 | 193.5% | -0.1768% | -0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00149 | 112.4% | -0.1670% | -0.7% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00308 | -52.9% | 0.1631% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.65

- Top 1% of name-days: 44% of the gross P&L (15% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 2.27% against 2.30%).
- Against the market: long side 0.80% a year (Sharpe 0.42), short side 1.47% (Sharpe 0.69; positive = its names lagged the market); long share 35%. Raw: long 8.68%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.80% | 0.58 | 0.34 |
| mid | 30% | 0.68% | 0.47 | 0.33 |
| high | 35% | 0.81% | 0.54 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GMCR@2004-01-02 |  | -0.063% | -2.7% | 1068 |
| STRP@2013-08-01 |  | 0.058% | 2.5% | 565 |
| FLGT@2016-09-29 | FLGT | 0.057% | 2.5% | 442 |
| OSTK@2004-01-02 | OSTK | 0.048% | 2.1% | 2181 |
| PBYI@2012-10-19 | PBYI | -0.047% | -2.1% | 1839 |
| TROX@2012-06-18 | TROX | 0.046% | 2.0% | 1502 |
| IPOA@2017-09-29 | SPCE | 0.046% | 2.0% | 545 |
| NVAX@2004-01-02 | NVAX | 0.043% | 1.9% | 985 |
| PTC@2004-01-02 | PAR | 0.042% | 1.8% | 442 |
| PTCT@2013-06-20 | PTCT | -0.039% | -1.7% | 1734 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00088 | 295.4% | -0.2590% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00146 | 171.6% | 0.2505% | 1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00140 | 145.0% | -0.2031% | -0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00133 | 151.2% | 0.2005% | 0.9% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00300 | 66.2% | -0.1986% | -0.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00212 | 91.1% | 0.1930% | 0.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00171 | 103.9% | -0.1780% | -0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00152 | 112.4% | -0.1706% | -0.7% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00230 | -72.3% | 0.1661% | 0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00098 | 168.1% | 0.1649% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.42 | 0.82 |

## Trials

Trials in this window, every evaluation counted: **9,060**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
