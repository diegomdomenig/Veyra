# r2_ps31_ats_signed_move__1530_k1_ctrl

Control: -z of day t to 15:30 alone, same names.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.38 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.90 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0055 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 3.23 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0055 / 3.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.46 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.84 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -1.81 |
| annual return, net of 5 bps | -1.47% |
| daily turnover | 28.6% |
| cost-model cost a year | 9.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.43% / 0.98% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.53 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.51 | 0.16 |
| residual Sharpe after momentum and reversal | 0.38 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.57 |
| rank IC x 100 | 0.55 | 0.58 |
| IC t-stat | 3.23 | 2.78 |
| P&L t-stat, gross, unsmoothed | 1.46 | 0.54 |
| Sharpe, gross, best-net half-life | 0.57 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.26 |
| best-net half-life | 20 | 40 |
| style R² | 0.72 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.84 | **0.38** | -0.06 | 0.95 | 0.71 |
| unsmoothed (h0) | 0.51 | 0.26 | 0.04 | 0.27 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.38 | 0.08 | -0.11 | 0.08 | 0.24 | -0.33 | -0.71 | -0.07 | -0.31 | 0.17 | 0.29 | 0.16 | 0.18 | -0.03 | 0.72 | -1.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.77 | 0.51 | -15.43% | 16.84% | 133.7% |
| 2 | -1.74 | 0.82 | -6.99% | 10.04% | 79.6% |
| 5 | -0.84 | 0.84 | -3.56% | 6.85% | 54.3% |
| 10 | -0.47 | 0.77 | -1.98% | 4.99% | 39.6% |
| 20 | -0.35 | 0.57 | -1.47% | 3.61% | 28.6% |
| 40 | -0.40 | 0.29 | -1.68% | 2.64% | 20.9% |
| 60 | -0.46 | 0.12 | -1.95% | 2.23% | 17.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.55 | -0.04 | -0.05 | 0.10 | -0.18 | -0.14 | -0.04 | -0.03 | -0.06 | -0.22 | -0.12 | 0.06 | 0.09 | 0.13 | -0.13 | -0.15 | 0.02 | 0.03 | -0.02 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | 1.68 | -2.04 | -0.45 | -11.09 | 1.76 | 0.19 |
| 2013 | 0.31 | 1.02 | -3.19 | 0.06 | -11.11 | 0.06 | -1.76 |
| 2014 | 0.59 | -0.28 | -2.69 | 0.14 | -7.80 | -0.82 | -1.96 |
| 2015 | 0.83 | 0.47 | -1.86 | 0.66 | -6.37 | -0.48 | -1.52 |
| 2016 | 1.26 | 1.57 | -0.85 | 2.32 | -3.74 | 1.78 | 0.48 |
| 2017 | 0.94 | 1.26 | -2.14 | 1.48 | -7.44 | 0.60 | -1.02 |
| 2018 | 0.33 | 1.73 | -1.41 | 1.31 | -7.24 | 0.20 | -1.25 |
| 2019 | 0.25 | -0.14 | -2.79 | -0.59 | -8.13 | 1.10 | -0.32 |
| 2020 | 0.55 | 1.73 | 1.00 | 0.28 | -2.14 | 1.22 | 0.79 |
| 2021 | 0.67 | 0.35 | -0.90 | 0.63 | -3.42 | 0.43 | -0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.84

- Top 1% of name-days: 57% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 3.66% against 3.54%).
- Against the market: long side 1.81% a year (Sharpe 0.78), short side 1.74% (Sharpe 0.85; positive = its names lagged the market); long share 51%. Raw: long 9.67%, short -6.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.19% | 0.80 | 0.33 |
| mid | 37% | 1.30% | 0.80 | 0.34 |
| high | 30% | 1.05% | 0.59 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.057% | -1.6% | 2215 |
| INSM@2004-01-02 | INSM | 0.033% | 0.9% | 2020 |
| AMC@2013-12-18 | AMC | -0.033% | -0.9% | 1421 |
| BZH@2004-01-02 | BZH | 0.031% | 0.9% | 2272 |
| SUPN@2012-05-01 | SUPN | 0.029% | 0.8% | 1603 |
| MBI@2004-01-02 | MBI | -0.028% | -0.8% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.028% | -0.8% | 510 |
| GCO@2004-01-02 | GCO | 0.026% | 0.7% | 2517 |
| TIVO@2004-01-02 |  | 0.025% | 0.7% | 2126 |
| NAV@2004-01-02 |  | 0.025% | 0.7% | 2400 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00233 | 134.8% | -0.3141% | -0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00252 | 95.2% | -0.2400% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00143 | 130.4% | 0.1865% | 0.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00193 | 92.7% | -0.1788% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00141 | 119.6% | 0.1688% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00069 | 230.9% | -0.1598% | -0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00139 | 112.4% | -0.1564% | -0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00103 | 151.2% | -0.1561% | -0.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00156 | 96.0% | -0.1493% | -0.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00214 | 67.9% | -0.1452% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: -27% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.80% against 1.66%).
- Against the market: long side 0.43% a year (Sharpe 0.25), short side 1.23% (Sharpe 0.76; positive = its names lagged the market); long share 26%. Raw: long 8.32%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 100% | 1.66% | 1.30 | 0.33 |
| mid | 11% | 0.19% | 0.14 | 0.34 |
| high | -11% | -0.19% | -0.14 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | -0.041% | -2.5% | 2150 |
| BAS@2005-12-09 | BAS | -0.041% | -2.5% | 1348 |
| GES@2004-01-02 | GES | 0.034% | 2.1% | 2517 |
| Z@2011-07-20 | Z | -0.033% | -2.0% | 2356 |
| HNI@2004-01-02 | HNI | 0.031% | 1.8% | 2517 |
| GDOT@2010-07-22 | GDOT | 0.027% | 1.6% | 2517 |
| PTEN@2004-01-02 | PTEN | -0.027% | -1.6% | 2075 |
| MBI@2004-01-02 | MBI | -0.027% | -1.6% | 2517 |
| PENN@2004-01-02 | PENN | -0.026% | -1.5% | 2517 |
| SKYW@2004-01-02 | SKYW | 0.025% | 1.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 230.9% | -0.2076% | -1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00152 | 134.8% | -0.2044% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00111 | 171.6% | -0.1911% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00188 | 95.2% | -0.1786% | -1.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00151 | 108.0% | 0.1632% | 1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00108 | 130.0% | -0.1399% | -0.8% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00252 | 53.7% | 0.1351% | 0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00088 | 151.2% | -0.1338% | -0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00103 | 124.5% | 0.1279% | 0.8% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00215 | 57.0% | 0.1228% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.72 | 0.30 | 0.65 |

## Trials

Trials in this window, every evaluation counted: **29,066**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
