# r2_pm2_resid_mom_pca__common_w126

PCA factor part, 6-1 T-stat.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.46 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.55 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 14% / 4% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.94 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 2.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.63 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 1.01% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 1.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.36 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.50 | 0.36 |
| residual Sharpe after momentum and reversal | 0.46 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.41 |
| rank IC x 100 | 0.43 | 0.74 |
| IC t-stat | 2.94 | 3.32 |
| P&L t-stat, gross, unsmoothed | 1.63 | 1.12 |
| Sharpe, gross, best-net half-life | 0.55 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.16 |
| best-net half-life | 5 | 2 |
| style R² | 0.31 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.56 | **0.46** | 0.41 | -0.04 | 0.31 |
| unsmoothed (h0) | 0.50 | 0.38 | 0.41 | -0.03 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.13 | -0.05 | 0.06 | 0.00 | -0.04 | 0.48 | 0.06 | 0.21 | 0.17 | -0.24 | -0.23 | -0.20 | -0.14 | 0.12 | 0.31 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.50 | -0.33% | 1.75% | 13.9% |
| 2 | 0.25 | 0.56 | 0.82% | 0.81% | 6.4% |
| 5 | 0.30 | 0.55 | 1.01% | 0.58% | 4.6% |
| 10 | 0.29 | 0.51 | 0.94% | 0.47% | 3.7% |
| 20 | 0.23 | 0.44 | 0.76% | 0.41% | 3.2% |
| 40 | 0.21 | 0.41 | 0.68% | 0.36% | 2.9% |
| 60 | 0.23 | 0.42 | 0.74% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.44 | 0.47 | 0.47 | 0.49 | 0.47 | 0.47 | 0.49 | 0.49 | 0.46 | 0.46 | 0.41 | 0.37 | 0.38 | 0.38 | 0.39 | 0.37 | 0.35 | 0.36 | 0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 0.07 | -0.36 | 0.11 | -0.70 | 0.10 | -0.24 |
| 2013 | 0.32 | 0.21 | -0.22 | 0.23 | -0.55 | 0.15 | -0.20 |
| 2014 | 0.41 | 0.66 | 0.27 | 0.78 | 0.04 | 0.56 | 0.25 |
| 2015 | 1.27 | 1.74 | 1.50 | 1.51 | 1.07 | 1.78 | 1.59 |
| 2016 | 0.65 | 1.41 | 1.02 | 1.84 | 1.10 | 1.00 | 0.70 |
| 2017 | 0.26 | 0.13 | -0.23 | 0.04 | -0.60 | 0.04 | -0.25 |
| 2018 | -0.07 | -0.77 | -1.25 | -1.13 | -2.05 | -0.48 | -0.85 |
| 2019 | 0.59 | 0.29 | -0.09 | 0.07 | -0.65 | 0.36 | 0.06 |
| 2020 | 0.62 | 1.43 | 1.22 | 1.37 | 0.98 | 1.28 | 1.11 |
| 2021 | -0.21 | -0.48 | -0.75 | -0.71 | -1.21 | -0.23 | -0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.56

- Top 1% of name-days: 26% of the gross P&L (14% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.81% against 1.88%).
- Against the market: long side 0.65% a year (Sharpe 0.33), short side 1.22% (Sharpe 0.66; positive = its names lagged the market); long share 35%. Raw: long 8.51%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.43% | 0.33 | 0.34 |
| mid | 30% | 0.57% | 0.40 | 0.33 |
| high | 47% | 0.87% | 0.62 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.052% | 2.8% | 2285 |
| FSLR@2006-11-17 | FSLR | -0.039% | -2.1% | 2517 |
| RUBI@2014-04-02 | MGNI | 0.038% | 2.0% | 944 |
| GMCR@2004-01-02 |  | -0.037% | -2.0% | 1068 |
| ZONA@2004-01-02 | RPRX | 0.037% | 2.0% | 674 |
| TROX@2012-06-18 | TROX | 0.034% | 1.8% | 1602 |
| SA@2004-04-20 | SA | 0.033% | 1.7% | 2392 |
| ASPS@2009-08-10 | ASPS | -0.032% | -1.7% | 2223 |
| YELL@2004-01-02 | YRCW | 0.032% | 1.7% | 1386 |
| GDOT@2010-07-22 | GDOT | -0.032% | -1.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00146 | 193.5% | -0.2824% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00160 | 171.6% | 0.2744% | 1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00178 | 112.4% | -0.1997% | -1.1% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00247 | 71.6% | 0.1765% | 0.9% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00237 | 72.9% | 0.1728% | 0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00130 | 130.0% | 0.1693% | 0.9% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00165 | 92.5% | 0.1529% | 0.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00184 | -81.2% | -0.1497% | -0.8% | yes |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | 0.00241 | 61.9% | 0.1495% | 0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00105 | 140.1% | -0.1472% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: 22% of the gross P&L (14% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.62% against 1.67%).
- Against the market: long side 0.58% a year (Sharpe 0.29), short side 1.08% (Sharpe 0.58; positive = its names lagged the market); long share 35%. Raw: long 8.45%, short -6.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.38% | 0.29 | 0.34 |
| mid | 28% | 0.48% | 0.33 | 0.33 |
| high | 49% | 0.82% | 0.57 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.041% | 2.5% | 2285 |
| RUBI@2014-04-02 | MGNI | 0.040% | 2.4% | 944 |
| FSLR@2006-11-17 | FSLR | -0.037% | -2.2% | 2517 |
| TROX@2012-06-18 | TROX | 0.037% | 2.2% | 1602 |
| GMCR@2004-01-02 |  | -0.036% | -2.2% | 1068 |
| ASPS@2009-08-10 | ASPS | -0.036% | -2.1% | 2223 |
| MYGN@2004-01-02 | MYGN | 0.033% | 2.0% | 2517 |
| ZONA@2004-01-02 | RPRX | 0.033% | 2.0% | 674 |
| SA@2004-04-20 | SA | 0.032% | 1.9% | 2392 |
| YELL@2004-01-02 | YRCW | 0.032% | 1.9% | 1386 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00148 | 193.5% | -0.2873% | -1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00155 | 171.6% | 0.2657% | 1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00187 | 112.4% | -0.2099% | -1.3% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00236 | 72.9% | 0.1720% | 1.0% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00175 | 92.5% | 0.1620% | 1.0% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | 0.00259 | 61.9% | 0.1602% | 1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00122 | 130.0% | 0.1587% | 1.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00193 | -81.2% | -0.1563% | -0.9% | yes |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00224 | -68.0% | 0.1522% | 0.9% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00210 | 71.6% | 0.1501% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.34 | 0.76 |

## Trials

Trials in this window, every evaluation counted: **9,508**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
