# r2_pm2_resid_mom_pca__common

T-stat of the PCA factor part (lr - residual), 12-1: the other side of the split.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.48 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.60 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 15% / 13% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 3.25 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0047 / 3.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.84 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 1.23% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 1.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.41 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.41 |
| residual Sharpe after momentum and reversal | 0.48 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.47 |
| rank IC x 100 | 0.47 | 0.83 |
| IC t-stat | 3.25 | 3.70 |
| P&L t-stat, gross, unsmoothed | 1.84 | 1.30 |
| Sharpe, gross, best-net half-life | 0.56 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.25 |
| best-net half-life | 10 | 5 |
| style R² | 0.34 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.58 | **0.48** | 0.42 | -0.03 | 0.33 |
| unsmoothed (h0) | 0.56 | 0.42 | 0.44 | 0.00 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.16 | -0.11 | 0.08 | -0.01 | -0.11 | 0.49 | 0.06 | 0.25 | 0.15 | -0.23 | -0.23 | -0.16 | -0.10 | 0.09 | 0.34 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.56 | 0.51% | 1.14% | 9.1% |
| 2 | 0.33 | 0.57 | 1.10% | 0.57% | 4.5% |
| 5 | 0.37 | 0.58 | 1.24% | 0.43% | 3.4% |
| 10 | 0.37 | 0.56 | 1.23% | 0.37% | 2.9% |
| 20 | 0.34 | 0.52 | 1.12% | 0.33% | 2.6% |
| 40 | 0.33 | 0.51 | 1.05% | 0.31% | 2.5% |
| 60 | 0.34 | 0.51 | 1.06% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.46 | 0.47 | 0.48 | 0.49 | 0.50 | 0.49 | 0.50 | 0.51 | 0.49 | 0.50 | 0.48 | 0.47 | 0.47 | 0.48 | 0.48 | 0.48 | 0.46 | 0.44 | 0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 0.58 | 0.27 | 0.30 | -0.34 | 0.64 | 0.36 |
| 2013 | 0.49 | 0.93 | 0.63 | 0.78 | 0.18 | 1.02 | 0.75 |
| 2014 | 0.35 | 0.75 | 0.45 | 0.97 | 0.35 | 0.62 | 0.34 |
| 2015 | 1.66 | 2.06 | 1.91 | 1.98 | 1.70 | 2.07 | 1.93 |
| 2016 | 0.32 | 0.22 | -0.00 | 0.41 | -0.03 | 0.16 | -0.04 |
| 2017 | 0.09 | -0.00 | -0.27 | 0.12 | -0.44 | -0.09 | -0.33 |
| 2018 | -0.10 | -0.17 | -0.51 | -0.33 | -1.09 | -0.09 | -0.39 |
| 2019 | 0.72 | 0.31 | 0.07 | 0.34 | -0.16 | 0.19 | -0.02 |
| 2020 | 0.64 | 1.18 | 1.03 | 1.25 | 0.99 | 1.08 | 0.93 |
| 2021 | 0.11 | -0.33 | -0.48 | -0.44 | -0.72 | -0.24 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.58

- Top 1% of name-days: 40% of the gross P&L (15% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.96% against 1.92%).
- Against the market: long side 0.60% a year (Sharpe 0.32), short side 1.30% (Sharpe 0.65; positive = its names lagged the market); long share 32%. Raw: long 8.47%, short -6.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.77% | 0.58 | 0.34 |
| mid | 26% | 0.51% | 0.37 | 0.33 |
| high | 33% | 0.64% | 0.45 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLGT@2016-09-29 | FLGT | 0.048% | 2.5% | 442 |
| TROX@2012-06-18 | TROX | 0.046% | 2.4% | 1502 |
| OSTK@2004-01-02 | OSTK | 0.043% | 2.2% | 2181 |
| ZONA@2004-01-02 | RPRX | 0.042% | 2.2% | 674 |
| PBYI@2012-10-19 | PBYI | -0.042% | -2.2% | 1839 |
| RUBI@2014-04-02 | MGNI | 0.040% | 2.1% | 873 |
| PLT@2004-01-02 | POLY | 0.040% | 2.1% | 2517 |
| STRP@2013-08-01 |  | 0.040% | 2.1% | 565 |
| IPOA@2017-09-29 | SPCE | 0.038% | 2.0% | 545 |
| GMCR@2004-01-02 |  | -0.037% | -1.9% | 1068 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00087 | 295.4% | -0.2583% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00144 | 171.6% | 0.2471% | 1.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00210 | 95.9% | 0.2013% | 1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00100 | 193.5% | -0.1938% | -1.0% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00257 | 66.2% | -0.1702% | -0.9% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00214 | -72.3% | 0.1549% | 0.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00147 | 103.9% | -0.1526% | -0.8% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00283 | -52.9% | 0.1497% | 0.8% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | -0.00269 | -55.6% | 0.1494% | 0.8% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00193 | 72.9% | 0.1404% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: 36% of the gross P&L (15% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.94% against 1.90%).
- Against the market: long side 0.61% a year (Sharpe 0.33), short side 1.26% (Sharpe 0.63; positive = its names lagged the market); long share 33%. Raw: long 8.49%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.73% | 0.55 | 0.34 |
| mid | 24% | 0.46% | 0.33 | 0.33 |
| high | 37% | 0.71% | 0.49 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLGT@2016-09-29 | FLGT | 0.051% | 2.7% | 442 |
| PBYI@2012-10-19 | PBYI | -0.049% | -2.6% | 1839 |
| TROX@2012-06-18 | TROX | 0.048% | 2.5% | 1502 |
| GMCR@2004-01-02 |  | -0.045% | -2.4% | 1068 |
| OSTK@2004-01-02 | OSTK | 0.043% | 2.2% | 2181 |
| RUBI@2014-04-02 | MGNI | 0.041% | 2.2% | 873 |
| ANGI@2011-11-17 | ANGI | 0.041% | 2.2% | 1901 |
| FSLR@2006-11-17 | FSLR | -0.041% | -2.1% | 2517 |
| PLT@2004-01-02 | POLY | 0.040% | 2.1% | 2517 |
| OMI@2004-01-02 | OMI | -0.039% | -2.1% | 2367 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00092 | 295.4% | -0.2723% | -1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00138 | 171.6% | 0.2369% | 1.2% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00194 | 95.9% | 0.1866% | 1.0% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00278 | 66.2% | -0.1842% | -1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00104 | 168.1% | 0.1753% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00085 | 193.5% | -0.1644% | -0.9% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00220 | -72.3% | 0.1594% | 0.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00148 | 103.9% | -0.1537% | -0.8% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | -0.00298 | 50.7% | -0.1510% | -0.8% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00206 | 72.9% | 0.1500% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.36 | 0.85 |

## Trials

Trials in this window, every evaluation counted: **8,990**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
