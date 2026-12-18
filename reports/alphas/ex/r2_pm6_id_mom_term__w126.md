# r2_pm6_id_mom_term__w126

T-stat of the industry-relative intraday return over 6-1 months.

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.56 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -41% / 13% / 10% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 3.74 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 3.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 1.35% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / 0.93% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.21 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.34 | 0.05 |
| residual Sharpe after momentum and reversal | 0.56 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.23 |
| rank IC x 100 | 0.54 | 0.66 |
| IC t-stat | 3.74 | 3.23 |
| P&L t-stat, gross, unsmoothed | 1.08 | 0.15 |
| Sharpe, gross, best-net half-life | 0.54 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.85 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.54 | **0.56** | 0.74 | -0.01 | 0.88 |
| unsmoothed (h0) | 0.34 | 0.15 | 0.60 | -0.06 | 0.69 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.14 | 0.11 | 0.02 | -0.04 | -0.07 | 0.88 | 0.01 | 0.34 | 0.21 | -0.35 | -0.36 | -0.25 | -0.26 | 0.24 | 0.85 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.34 | -0.87% | 1.76% | 13.9% |
| 2 | 0.06 | 0.38 | 0.21% | 0.81% | 6.4% |
| 5 | 0.15 | 0.40 | 0.51% | 0.57% | 4.5% |
| 10 | 0.20 | 0.41 | 0.67% | 0.46% | 3.7% |
| 20 | 0.25 | 0.44 | 0.85% | 0.40% | 3.1% |
| 40 | 0.32 | 0.49 | 1.12% | 0.35% | 2.8% |
| 60 | 0.38 | 0.54 | 1.35% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.53 | 0.55 | 0.55 | 0.55 | 0.55 | 0.55 | 0.57 | 0.57 | 0.56 | 0.55 | 0.53 | 0.52 | 0.53 | 0.53 | 0.53 | 0.54 | 0.55 | 0.55 | 0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.93 | 0.71 | 0.01 | -0.83 | 0.93 | 0.71 |
| 2013 | 0.50 | 1.22 | 0.95 | 0.74 | -0.23 | 1.22 | 0.95 |
| 2014 | 0.41 | 0.61 | 0.33 | 0.95 | 0.06 | 0.61 | 0.33 |
| 2015 | 1.19 | 1.41 | 1.26 | 1.20 | 0.63 | 1.41 | 1.26 |
| 2016 | 0.29 | -0.55 | -0.75 | 0.20 | -0.66 | -0.55 | -0.75 |
| 2017 | 0.48 | 0.94 | 0.74 | 0.77 | 0.03 | 0.94 | 0.74 |
| 2018 | 1.40 | 1.66 | 1.49 | 1.87 | 1.21 | 1.66 | 1.49 |
| 2019 | 0.38 | -0.22 | -0.36 | 0.07 | -0.56 | -0.22 | -0.36 |
| 2020 | 0.36 | 0.09 | -0.02 | -0.37 | -0.72 | 0.09 | -0.02 |
| 2021 | 0.27 | 0.40 | 0.23 | -0.62 | -1.22 | 0.40 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.54

- Top 1% of name-days: -41% of the gross P&L (13% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.88% against 1.93%).
- Against the market: long side 0.99% a year (Sharpe 0.50), short side 0.93% (Sharpe 0.53; positive = its names lagged the market); long share 52%. Raw: long 8.86%, short -6.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.65% | 0.53 | 0.34 |
| mid | 58% | 1.13% | 0.73 | 0.34 |
| high | 8% | 0.16% | 0.10 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.045% | 2.3% | 989 |
| MOXC@2016-11-15 | MOXC | -0.042% | -2.2% | 85 |
| AMC@2013-12-18 | AMC | -0.041% | -2.1% | 1491 |
| PCYC@2004-01-02 |  | 0.039% | 2.0% | 857 |
| MAXR@2017-10-10 | MAXR | 0.034% | 1.8% | 756 |
| CDLX@2018-02-09 | CDLX | 0.034% | 1.7% | 588 |
| TGH@2007-10-10 | TGH | 0.031% | 1.6% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.031% | 1.6% | 903 |
| TNDM@2013-11-14 | TNDM | 0.030% | 1.6% | 903 |
| CAND@2004-01-02 | ICON | 0.030% | 1.5% | 1469 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00155 | 171.6% | -0.2659% | -1.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00215 | 95.2% | -0.2046% | -1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00145 | 140.1% | 0.2035% | 1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00127 | 146.0% | -0.1859% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00120 | 145.0% | 0.1733% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00067 | 230.9% | -0.1543% | -0.8% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.00190 | -73.5% | -0.1399% | -0.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00200 | 69.2% | 0.1386% | 0.7% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | 0.00379 | -35.6% | -0.1352% | -0.7% |  |
| 2019-09-12 | AAVL@2014-07-31 | ADVM | 0.00240 | -50.3% | -0.1206% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: -80% of the gross P&L (13% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 1.12% against 1.13%).
- Against the market: long side 0.59% a year (Sharpe 0.35), short side 0.53% (Sharpe 0.31; positive = its names lagged the market); long share 53%. Raw: long 8.46%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.29% | 0.26 | 0.33 |
| mid | 59% | 0.66% | 0.48 | 0.34 |
| high | 16% | 0.18% | 0.12 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.033% | 3.0% | 989 |
| APA@2004-01-02 | APA | -0.032% | -2.8% | 2496 |
| GME@2004-01-02 | GME | 0.032% | 2.8% | 2285 |
| LL@2007-11-09 | LL | 0.030% | 2.7% | 2075 |
| TNDM@2013-11-14 | TNDM | 0.030% | 2.6% | 903 |
| AXK@2004-01-02 | AXDX | -0.029% | -2.6% | 1302 |
| DXCM@2005-04-14 | DXCM | 0.028% | 2.5% | 2517 |
| SVU@2004-01-02 |  | 0.028% | 2.5% | 1220 |
| SPWRA@2008-09-30 | SPWR | 0.028% | 2.4% | 2331 |
| CREE@2004-01-02 | WOLF | 0.028% | 2.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00172 | 171.6% | -0.2943% | -2.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00140 | 146.0% | -0.2045% | -1.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00138 | 109.7% | -0.1512% | -1.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00096 | 140.1% | 0.1341% | 1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00087 | 134.8% | 0.1178% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00050 | 230.9% | 0.1151% | 1.0% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00154 | -74.4% | -0.1145% | -1.0% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00169 | 65.4% | -0.1102% | -1.0% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00121 | 84.2% | -0.1021% | -0.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00098 | 103.9% | 0.1017% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.54 | 0.68 |

## Trials

Trials in this window, every evaluation counted: **4,510**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
