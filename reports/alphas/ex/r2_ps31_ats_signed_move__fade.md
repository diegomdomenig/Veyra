# r2_ps31_ats_signed_move__fade

Small-trade side only: sum 2^-j z min(g, 0) (fade the small-trade moves).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.41 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.87 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 107% / 13% / 2% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.29 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 23% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.15 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.52 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -1.33 |
| annual return, net of 5 bps | -0.92% |
| daily turnover | 13.2% |
| cost-model cost a year | 4.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.18% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.72 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.84 | 0.58 |
| residual Sharpe after momentum and reversal | 0.41 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.72 |
| rank IC x 100 | 0.03 | 0.06 |
| IC t-stat | 0.29 | 0.50 |
| P&L t-stat, gross, unsmoothed | 2.15 | 1.80 |
| Sharpe, gross, best-net half-life | 0.34 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.14 |
| best-net half-life | 40 | 40 |
| style R² | 0.64 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.87 | **0.41** | -0.02 | 0.62 | 0.79 |
| unsmoothed (h0) | 0.84 | 0.36 | 0.00 | 0.47 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.36 | 0.08 | -0.12 | 0.05 | 0.26 | -0.54 | -0.43 | -0.21 | -0.33 | 0.24 | 0.34 | 0.18 | 0.22 | -0.11 | 0.64 | -1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.45 | 0.84 | -7.93% | 9.60% | 76.2% |
| 2 | -1.52 | 0.87 | -3.97% | 6.01% | 47.7% |
| 5 | -0.83 | 0.82 | -2.24% | 4.22% | 33.5% |
| 10 | -0.47 | 0.76 | -1.29% | 3.11% | 24.6% |
| 20 | -0.34 | 0.56 | -0.95% | 2.25% | 17.9% |
| 40 | -0.32 | 0.34 | -0.92% | 1.66% | 13.2% |
| 60 | -0.33 | 0.23 | -0.99% | 1.41% | 11.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.04 | -0.02 | -0.16 | -0.07 | -0.02 | -0.08 | -0.13 | -0.18 | 0.00 | 0.04 | 0.03 | -0.08 | -0.12 | -0.08 | 0.02 | 0.05 | 0.04 | -0.06 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 1.99 | -2.50 | 2.89 | -4.71 | 1.65 | 0.69 |
| 2013 | 0.22 | 1.67 | -3.86 | 2.03 | -6.92 | -0.43 | -1.52 |
| 2014 | -0.16 | 0.10 | -3.10 | -0.71 | -6.73 | -0.33 | -1.10 |
| 2015 | 0.08 | 0.55 | -2.68 | 0.39 | -5.39 | -1.29 | -1.87 |
| 2016 | -0.13 | -0.32 | -3.73 | 0.71 | -5.01 | 1.53 | 0.62 |
| 2017 | 0.21 | 0.96 | -3.61 | 1.66 | -6.62 | 0.73 | -0.29 |
| 2018 | 0.18 | 1.39 | -2.85 | 1.71 | -5.07 | -0.43 | -1.40 |
| 2019 | -0.64 | -1.30 | -4.91 | -1.80 | -8.38 | 1.46 | 0.55 |
| 2020 | 0.54 | 2.28 | 1.24 | 1.98 | 0.10 | 0.56 | 0.23 |
| 2021 | -0.32 | 0.79 | -1.19 | 0.11 | -3.51 | 0.70 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.87

- Top 1% of name-days: 107% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.15% against 2.29%).
- Against the market: long side 1.55% a year (Sharpe 0.77), short side 0.74% (Sharpe 0.72; positive = its names lagged the market); long share 68%. Raw: long 9.43%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.38% | 0.34 | 0.35 |
| mid | 42% | 0.95% | 0.86 | 0.33 |
| high | 42% | 0.96% | 0.84 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.029% | 1.3% | 1949 |
| FRGIV@2012-04-26 | FRGI | -0.028% | -1.2% | 1698 |
| NBL@2004-01-02 |  | 0.027% | 1.2% | 2209 |
| INSP@2004-01-02 | BCOR | -0.026% | -1.2% | 2517 |
| DO@2004-01-02 | DO | -0.026% | -1.2% | 2034 |
| RUTH@2005-08-09 | RUTH | 0.026% | 1.2% | 754 |
| AXL@2004-01-02 | AXL | 0.026% | 1.1% | 2075 |
| CWEI@2004-01-02 |  | -0.025% | -1.1% | 1340 |
| SVU@2004-01-02 |  | 0.025% | 1.1% | 1207 |
| PTLA@2013-05-22 |  | 0.025% | 1.1% | 1428 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00100 | 295.4% | 0.2947% | 1.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00200 | 109.7% | 0.2192% | 1.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00156 | 124.5% | 0.1941% | 0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00132 | 146.0% | 0.1934% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00093 | 171.6% | 0.1600% | 0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00084 | 168.1% | 0.1412% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00103 | 130.4% | 0.1347% | 0.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00152 | 88.3% | 0.1341% | 0.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00117 | 97.6% | 0.1142% | 0.5% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00125 | 83.4% | -0.1040% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.84

- Top 1% of name-days: 72% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.79% against 1.92%).
- Against the market: long side 1.52% a year (Sharpe 0.78), short side 0.40% (Sharpe 0.35; positive = its names lagged the market); long share 79%. Raw: long 9.40%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.48% | 0.48 | 0.35 |
| mid | 41% | 0.79% | 0.75 | 0.33 |
| high | 34% | 0.66% | 0.65 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.045% | 2.4% | 1949 |
| SGMS@2004-01-02 | SGMS | -0.035% | -1.8% | 2517 |
| VRX@2004-01-02 | BHC | 0.034% | 1.8% | 2517 |
| GME@2004-01-02 | GME | -0.032% | -1.6% | 2281 |
| FLXN@2014-02-12 |  | 0.030% | 1.6% | 1229 |
| TSRO@2012-06-28 |  | 0.027% | 1.4% | 1398 |
| INSM@2004-01-02 | INSM | 0.025% | 1.3% | 2052 |
| RETA@2016-05-26 | RETA | 0.024% | 1.2% | 835 |
| QUAD@2010-07-06 | QUAD | -0.023% | -1.2% | 1972 |
| TPIC@2016-07-22 | TPIC | -0.023% | -1.2% | 773 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00115 | 295.4% | 0.3400% | 1.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00157 | 103.9% | -0.1634% | -0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 130.4% | 0.1361% | 0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00118 | 109.7% | 0.1294% | 0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00054 | 230.9% | -0.1239% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00084 | 145.0% | 0.1217% | 0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00083 | 146.0% | 0.1215% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00070 | 171.6% | 0.1198% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00096 | 124.5% | 0.1194% | 0.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00126 | 88.3% | 0.1111% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.04 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **27,078**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
