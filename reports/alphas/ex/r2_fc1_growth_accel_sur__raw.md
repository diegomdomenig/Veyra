# r2_fc1_growth_accel_sur__raw

Unscaled revenue acceleration G4(rev) - G4(rev)[1]; held 60 sessions from the release (does the own-history scaling help?).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.63 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -52% / 12% / -22% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.55 |
| IC t-stat (Newey-West, 10 lags) | 4.79 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0035 / 4.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.35% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.69 | 0.63 |
| residual Sharpe after momentum and reversal | 0.63 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.61 |
| rank IC x 100 | 0.35 | 0.40 |
| IC t-stat | 4.79 | 4.61 |
| P&L t-stat, gross, unsmoothed | 2.12 | 1.95 |
| Sharpe, gross, best-net half-life | 0.49 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.00 |
| best-net half-life | 60 | 40 |
| style R² | 0.38 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.69 | **0.63** | 0.11 | -0.01 | 0.13 |
| unsmoothed (h0) | 0.69 | 0.63 | 0.11 | -0.01 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.11 | 0.02 | -0.01 | -0.01 | -0.07 | 0.56 | 0.00 | 0.08 | 0.18 | -0.19 | -0.21 | -0.12 | -0.08 | 0.15 | 0.38 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.69 | -0.25% | 0.97% | 7.7% |
| 2 | -0.21 | 0.46 | -0.30% | 0.70% | 5.6% |
| 5 | -0.22 | 0.33 | -0.34% | 0.59% | 4.7% |
| 10 | -0.15 | 0.32 | -0.24% | 0.51% | 4.0% |
| 20 | 0.03 | 0.44 | 0.06% | 0.46% | 3.7% |
| 40 | 0.14 | 0.49 | 0.26% | 0.42% | 3.3% |
| 60 | 0.16 | 0.49 | 0.32% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.31 | 0.31 | 0.30 | 0.30 | 0.31 | 0.30 | 0.29 | 0.28 | 0.27 | 0.29 | 0.28 | 0.28 | 0.26 | 0.27 | 0.27 | 0.26 | 0.28 | 0.29 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 1.67 | 0.64 | 1.67 | 0.64 | 2.82 | 2.43 |
| 2013 | 0.49 | 1.30 | 0.10 | 1.30 | 0.10 | 0.71 | 0.21 |
| 2014 | 0.21 | 0.78 | -0.38 | 0.78 | -0.38 | 1.75 | 1.29 |
| 2015 | 0.69 | 2.41 | 1.44 | 2.41 | 1.44 | 1.13 | 0.79 |
| 2016 | 0.33 | 0.21 | -0.86 | 0.21 | -0.86 | -0.35 | -0.72 |
| 2017 | 0.16 | 0.93 | -0.07 | 0.93 | -0.07 | 0.96 | 0.57 |
| 2018 | 0.35 | 0.35 | -0.65 | 0.35 | -0.65 | -1.50 | -1.93 |
| 2019 | 0.31 | 0.69 | -0.21 | 0.69 | -0.21 | -0.27 | -0.62 |
| 2020 | 0.17 | -0.23 | -0.83 | -0.23 | -0.83 | -0.51 | -0.72 |
| 2021 | 0.45 | 0.35 | -0.37 | 0.35 | -0.37 | 1.54 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.69

- Top 1% of name-days: -52% of the gross P&L (12% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 0.86% against 0.97%).
- Against the market: long side 0.92% a year (Sharpe 0.83), short side 0.06% (Sharpe 0.05; positive = its names lagged the market); long share 94%. Raw: long 8.78%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.51% | 0.64 | 0.34 |
| mid | 28% | 0.27% | 0.33 | 0.34 |
| high | 20% | 0.19% | 0.25 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | -0.045% | -4.6% | 295 |
| MRO@2004-01-02 | MRO | 0.042% | 4.3% | 2293 |
| CWEI@2004-01-02 |  | 0.040% | 4.2% | 1168 |
| ONCE@2015-01-30 |  | -0.039% | -4.0% | 900 |
| UNXLD@2010-12-10 | UNXL | -0.039% | -4.0% | 392 |
| TLRY@2018-07-19 | TLRY | -0.038% | -3.9% | 553 |
| PTCT@2013-06-20 | PTCT | -0.038% | -3.9% | 1631 |
| INSY@2013-05-02 | INSY | -0.034% | -3.5% | 1044 |
| AR@2013-10-10 | AR | -0.033% | -3.4% | 1329 |
| BE@2018-07-25 | BE | -0.033% | -3.4% | 489 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00133 | 230.9% | 0.3082% | 3.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00150 | 170.8% | 0.2566% | 2.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00139 | 151.2% | 0.2094% | 2.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00136 | 140.1% | 0.1900% | 2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00112 | 168.1% | -0.1883% | -1.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00192 | 98.0% | 0.1881% | 1.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00146 | 120.1% | -0.1752% | -1.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00151 | 114.4% | 0.1726% | 1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00124 | 130.0% | -0.1613% | -1.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00161 | 97.6% | 0.1575% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.38 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **57,066**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
