# r2_pm2_resid_mom_pca__common_k10

PCA factor part, 12-1 T-stat, 10 factors.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.51 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.63 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 15% / 8% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 3.27 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0047 / 3.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.06 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 1.48% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 1.51% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.44 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.62 | 0.44 |
| residual Sharpe after momentum and reversal | 0.51 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.49 |
| rank IC x 100 | 0.47 | 0.83 |
| IC t-stat | 3.27 | 3.64 |
| P&L t-stat, gross, unsmoothed | 2.06 | 1.39 |
| Sharpe, gross, best-net half-life | 0.62 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.28 |
| best-net half-life | 5 | 2 |
| style R² | 0.34 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.63 | **0.51** | 0.45 | -0.01 | 0.33 |
| unsmoothed (h0) | 0.62 | 0.48 | 0.45 | 0.01 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.17 | -0.13 | 0.07 | -0.01 | -0.07 | 0.50 | 0.05 | 0.25 | 0.17 | -0.15 | -0.23 | -0.16 | -0.06 | 0.13 | 0.34 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.62 | 0.80% | 1.14% | 9.1% |
| 2 | 0.40 | 0.63 | 1.39% | 0.57% | 4.5% |
| 5 | 0.42 | 0.62 | 1.48% | 0.43% | 3.4% |
| 10 | 0.41 | 0.59 | 1.42% | 0.37% | 2.9% |
| 20 | 0.38 | 0.55 | 1.27% | 0.33% | 2.6% |
| 40 | 0.35 | 0.52 | 1.17% | 0.31% | 2.5% |
| 60 | 0.36 | 0.53 | 1.18% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.46 | 0.48 | 0.49 | 0.49 | 0.50 | 0.49 | 0.50 | 0.51 | 0.48 | 0.48 | 0.47 | 0.45 | 0.45 | 0.46 | 0.46 | 0.45 | 0.44 | 0.42 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 0.30 | -0.07 | 0.16 | -0.50 | 0.34 | 0.03 |
| 2013 | 0.49 | 1.04 | 0.70 | 0.98 | 0.42 | 1.11 | 0.83 |
| 2014 | 0.27 | 0.50 | 0.17 | 0.63 | 0.05 | 0.40 | 0.12 |
| 2015 | 1.60 | 1.91 | 1.74 | 1.87 | 1.60 | 1.91 | 1.77 |
| 2016 | 0.33 | 0.41 | 0.15 | 0.52 | 0.08 | 0.27 | 0.05 |
| 2017 | 0.22 | 0.29 | -0.02 | 0.37 | -0.16 | 0.20 | -0.06 |
| 2018 | -0.26 | -0.30 | -0.72 | -0.35 | -1.10 | -0.20 | -0.53 |
| 2019 | 0.84 | 0.96 | 0.67 | 0.88 | 0.39 | 0.91 | 0.67 |
| 2020 | 0.60 | 1.16 | 1.01 | 1.12 | 0.88 | 1.11 | 0.97 |
| 2021 | 0.38 | -0.20 | -0.37 | -0.20 | -0.47 | -0.12 | -0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.63

- Top 1% of name-days: 44% of the gross P&L (15% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 2.20% against 2.20%).
- Against the market: long side 0.67% a year (Sharpe 0.35), short side 1.51% (Sharpe 0.72; positive = its names lagged the market); long share 31%. Raw: long 8.52%, short -6.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.64% | 0.46 | 0.34 |
| mid | 34% | 0.75% | 0.53 | 0.33 |
| high | 37% | 0.81% | 0.54 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLGT@2016-09-29 | FLGT | 0.061% | 2.8% | 442 |
| GMCR@2004-01-02 |  | -0.061% | -2.8% | 1068 |
| OSTK@2004-01-02 | OSTK | 0.050% | 2.3% | 2181 |
| IPOA@2017-09-29 | SPCE | 0.047% | 2.2% | 545 |
| TROX@2012-06-18 | TROX | 0.045% | 2.1% | 1502 |
| PBYI@2012-10-19 | PBYI | -0.045% | -2.0% | 1839 |
| STRP@2013-08-01 |  | 0.040% | 1.8% | 565 |
| PTC@2004-01-02 | PAR | 0.039% | 1.8% | 442 |
| PTCT@2013-06-20 | PTCT | -0.039% | -1.8% | 1734 |
| IACI@2004-01-02 | IAC | 0.039% | 1.8% | 2495 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00084 | 295.4% | -0.2467% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00138 | 171.6% | 0.2365% | 1.1% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00088 | 229.0% | -0.2020% | -0.9% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00285 | 66.2% | -0.1886% | -0.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00205 | 91.1% | 0.1867% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00095 | 193.5% | -0.1833% | -0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00150 | 112.4% | -0.1685% | -0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00115 | 145.0% | -0.1670% | -0.8% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00222 | -72.3% | 0.1604% | 0.7% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00302 | -52.9% | 0.1599% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.62

- Top 1% of name-days: 45% of the gross P&L (15% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 2.17% against 2.19%).
- Against the market: long side 0.69% a year (Sharpe 0.36), short side 1.47% (Sharpe 0.70; positive = its names lagged the market); long share 32%. Raw: long 8.54%, short -6.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.65% | 0.46 | 0.34 |
| mid | 33% | 0.72% | 0.50 | 0.33 |
| high | 38% | 0.82% | 0.55 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLGT@2016-09-29 | FLGT | 0.064% | 2.9% | 442 |
| GMCR@2004-01-02 |  | -0.061% | -2.8% | 1068 |
| IPOA@2017-09-29 | SPCE | 0.048% | 2.2% | 545 |
| OSTK@2004-01-02 | OSTK | 0.048% | 2.2% | 2181 |
| PBYI@2012-10-19 | PBYI | -0.047% | -2.1% | 1839 |
| TROX@2012-06-18 | TROX | 0.047% | 2.1% | 1502 |
| PTCT@2013-06-20 | PTCT | -0.041% | -1.9% | 1734 |
| PTC@2004-01-02 | PAR | 0.040% | 1.8% | 442 |
| FSLR@2006-11-17 | FSLR | -0.039% | -1.8% | 2517 |
| IACI@2004-01-02 | IAC | 0.039% | 1.8% | 2495 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00086 | 295.4% | -0.2527% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00139 | 171.6% | 0.2384% | 1.1% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00299 | 66.2% | -0.1980% | -0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00131 | 145.0% | -0.1905% | -0.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00206 | 91.1% | 0.1873% | 0.9% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00079 | 229.0% | -0.1810% | -0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00150 | 112.4% | -0.1690% | -0.8% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00225 | -72.3% | 0.1631% | 0.7% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00300 | -52.9% | 0.1588% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00082 | 193.5% | -0.1585% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.43 | 0.79 |

## Trials

Trials in this window, every evaluation counted: **3,446**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
