# r2_pm2_resid_mom_pca__common_w126

PCA factor part, 6-1 T-stat.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.45 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.55 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 14% / 5% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 2.86 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 2.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.98% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 1.19% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.36 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.50 | 0.36 |
| residual Sharpe after momentum and reversal | 0.45 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.41 |
| rank IC x 100 | 0.42 | 0.73 |
| IC t-stat | 2.86 | 3.28 |
| P&L t-stat, gross, unsmoothed | 1.65 | 1.13 |
| Sharpe, gross, best-net half-life | 0.55 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.15 |
| best-net half-life | 5 | 2 |
| style R² | 0.31 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.56 | **0.45** | 0.41 | -0.03 | 0.32 |
| unsmoothed (h0) | 0.50 | 0.37 | 0.41 | -0.02 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.13 | -0.06 | 0.05 | 0.01 | -0.02 | 0.50 | 0.06 | 0.23 | 0.17 | -0.17 | -0.22 | -0.20 | -0.06 | 0.13 | 0.31 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.50 | -0.34% | 1.75% | 13.9% |
| 2 | 0.24 | 0.56 | 0.80% | 0.81% | 6.4% |
| 5 | 0.30 | 0.55 | 0.98% | 0.58% | 4.6% |
| 10 | 0.28 | 0.50 | 0.92% | 0.47% | 3.7% |
| 20 | 0.23 | 0.44 | 0.75% | 0.40% | 3.2% |
| 40 | 0.21 | 0.40 | 0.68% | 0.36% | 2.9% |
| 60 | 0.23 | 0.42 | 0.73% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.43 | 0.46 | 0.45 | 0.47 | 0.45 | 0.45 | 0.47 | 0.47 | 0.44 | 0.45 | 0.39 | 0.36 | 0.37 | 0.36 | 0.38 | 0.36 | 0.34 | 0.34 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 0.06 | -0.38 | 0.12 | -0.71 | 0.07 | -0.27 |
| 2013 | 0.37 | 0.36 | -0.07 | 0.37 | -0.41 | 0.29 | -0.06 |
| 2014 | 0.32 | 0.42 | 0.04 | 0.57 | -0.16 | 0.31 | 0.01 |
| 2015 | 1.20 | 1.69 | 1.44 | 1.48 | 1.03 | 1.72 | 1.53 |
| 2016 | 0.59 | 1.36 | 0.98 | 1.82 | 1.08 | 0.96 | 0.66 |
| 2017 | 0.27 | 0.11 | -0.24 | 0.02 | -0.63 | 0.04 | -0.26 |
| 2018 | -0.06 | -0.71 | -1.20 | -1.10 | -2.02 | -0.39 | -0.77 |
| 2019 | 0.67 | 0.54 | 0.16 | 0.31 | -0.40 | 0.60 | 0.31 |
| 2020 | 0.58 | 1.40 | 1.19 | 1.33 | 0.94 | 1.25 | 1.08 |
| 2021 | -0.22 | -0.51 | -0.77 | -0.72 | -1.23 | -0.24 | -0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.56

- Top 1% of name-days: 21% of the gross P&L (14% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.80% against 1.86%).
- Against the market: long side 0.59% a year (Sharpe 0.30), short side 1.25% (Sharpe 0.69; positive = its names lagged the market); long share 32%. Raw: long 8.43%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.34% | 0.26 | 0.34 |
| mid | 39% | 0.72% | 0.51 | 0.33 |
| high | 43% | 0.80% | 0.57 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.055% | 3.0% | 2285 |
| FSLR@2006-11-17 | FSLR | -0.038% | -2.1% | 2517 |
| GMCR@2004-01-02 |  | -0.037% | -2.0% | 1068 |
| SA@2004-04-20 | SA | 0.037% | 2.0% | 2392 |
| RUBI@2014-04-02 | MGNI | 0.036% | 1.9% | 819 |
| ASPS@2009-08-10 | ASPS | -0.036% | -1.9% | 2180 |
| ZONA@2004-01-02 | RPRX | 0.035% | 1.9% | 674 |
| YELL@2004-01-02 | YRCW | 0.035% | 1.9% | 1386 |
| OIS@2004-01-02 | OIS | 0.034% | 1.8% | 2075 |
| GDOT@2010-07-22 | GDOT | -0.033% | -1.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00164 | 171.6% | 0.2817% | 1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00135 | 193.5% | -0.2619% | -1.4% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00259 | 71.6% | 0.1856% | 1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00141 | 130.0% | 0.1831% | 1.0% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00236 | 72.9% | 0.1723% | 0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00110 | 140.1% | -0.1543% | -0.8% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | 0.00245 | 61.9% | 0.1516% | 0.8% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00205 | 72.5% | 0.1486% | 0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00132 | 112.4% | -0.1478% | -0.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00177 | -81.2% | -0.1439% | -0.8% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: 19% of the gross P&L (14% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.62% against 1.66%).
- Against the market: long side 0.54% a year (Sharpe 0.27), short side 1.10% (Sharpe 0.60; positive = its names lagged the market); long share 33%. Raw: long 8.38%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.30% | 0.22 | 0.34 |
| mid | 37% | 0.62% | 0.44 | 0.33 |
| high | 45% | 0.74% | 0.52 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.045% | 2.7% | 2285 |
| ASPS@2009-08-10 | ASPS | -0.039% | -2.3% | 2180 |
| RUBI@2014-04-02 | MGNI | 0.038% | 2.3% | 819 |
| GMCR@2004-01-02 |  | -0.037% | -2.2% | 1068 |
| SA@2004-04-20 | SA | 0.037% | 2.2% | 2392 |
| FSLR@2006-11-17 | FSLR | -0.037% | -2.2% | 2517 |
| YELL@2004-01-02 | YRCW | 0.035% | 2.1% | 1386 |
| TROX@2012-06-18 | TROX | 0.035% | 2.1% | 1602 |
| GDOT@2010-07-22 | GDOT | -0.033% | -2.0% | 2517 |
| MYGN@2004-01-02 | MYGN | 0.032% | 1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00159 | 171.6% | 0.2723% | 1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00138 | 193.5% | -0.2666% | -1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00132 | 130.0% | 0.1722% | 1.0% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00236 | 72.9% | 0.1717% | 1.0% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | 0.00266 | 61.9% | 0.1650% | 1.0% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00225 | 71.6% | 0.1608% | 1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00139 | 112.4% | -0.1566% | -0.9% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00214 | 72.5% | 0.1555% | 0.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00188 | -81.2% | -0.1530% | -0.9% | yes |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00106 | 140.1% | -0.1486% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.35 | 0.73 |

## Trials

Trials in this window, every evaluation counted: **3,390**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
