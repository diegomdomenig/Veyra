# r2_ps11_voltime_rev__m3

PS11 main with m = 3 ADV-days.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.41 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.30 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.10 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 17.2% |
| cost-model cost a year | 5.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.43% / 0.88% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.75 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.91 | 0.72 |
| residual Sharpe after momentum and reversal | 0.54 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.77 |
| rank IC x 100 | 0.06 | 0.20 |
| IC t-stat | 0.41 | 1.04 |
| P&L t-stat, gross, unsmoothed | 2.30 | 2.11 |
| Sharpe, gross, best-net half-life | 0.59 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.64 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.54** | -0.02 | 0.75 | 0.75 |
| unsmoothed (h0) | 0.91 | 0.54 | -0.02 | 0.75 | 0.75 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.38 | 0.05 | -0.13 | 0.06 | 0.23 | -0.47 | -0.55 | -0.18 | -0.30 | 0.19 | 0.31 | 0.21 | 0.09 | -0.11 | 0.64 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.10 | 0.91 | -6.84% | 9.56% | 75.8% |
| 2 | -0.73 | 0.90 | -2.63% | 5.65% | 44.8% |
| 5 | -0.29 | 0.83 | -1.10% | 3.98% | 31.6% |
| 10 | -0.06 | 0.77 | -0.25% | 2.96% | 23.5% |
| 20 | -0.03 | 0.59 | -0.12% | 2.17% | 17.2% |
| 40 | -0.12 | 0.32 | -0.51% | 1.60% | 12.7% |
| 60 | -0.20 | 0.17 | -0.85% | 1.36% | 10.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.02 | -0.01 | -0.17 | -0.08 | -0.05 | -0.17 | -0.18 | -0.17 | 0.01 | 0.16 | 0.11 | -0.06 | -0.17 | -0.06 | 0.03 | -0.01 | -0.01 | -0.07 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 3.63 | -2.64 | 3.63 | -2.64 | 1.67 | 0.68 |
| 2013 | 0.17 | 2.29 | -5.28 | 2.29 | -5.28 | 0.55 | -0.70 |
| 2014 | -0.14 | -0.39 | -5.50 | -0.39 | -5.50 | -0.52 | -1.31 |
| 2015 | 0.17 | 0.81 | -3.48 | 0.81 | -3.48 | -0.79 | -1.40 |
| 2016 | -0.49 | -0.05 | -4.43 | -0.05 | -4.43 | 1.19 | 0.29 |
| 2017 | 0.06 | 0.62 | -5.08 | 0.62 | -5.08 | 0.83 | -0.19 |
| 2018 | 0.13 | 1.04 | -4.09 | 1.04 | -4.09 | -0.20 | -1.07 |
| 2019 | -0.67 | -0.88 | -5.51 | -0.88 | -5.51 | 1.83 | 0.96 |
| 2020 | 1.11 | 2.44 | 1.14 | 2.44 | 1.14 | 1.01 | 0.73 |
| 2021 | -0.28 | 0.01 | -2.41 | 0.01 | -2.41 | 0.92 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: 60% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 2.91% against 2.97%).
- Against the market: long side 1.52% a year (Sharpe 0.84), short side 1.45% (Sharpe 0.93; positive = its names lagged the market); long share 51%. Raw: long 9.38%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.82% | 0.65 | 0.34 |
| mid | 40% | 1.18% | 0.88 | 0.34 |
| high | 33% | 0.97% | 0.74 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.058% | -2.0% | 2285 |
| SLCA@2012-02-01 | SLCA | 0.033% | 1.1% | 1740 |
| CSTM@2013-05-23 | CSTM | 0.032% | 1.1% | 1702 |
| NAHC@2005-04-21 | HOLI | 0.028% | 0.9% | 2390 |
| ICPT@2004-01-02 | ICPT | -0.028% | -0.9% | 2013 |
| CWEI@2004-01-02 |  | -0.027% | -0.9% | 1337 |
| MXWL@2004-01-02 | MXWL | -0.026% | -0.9% | 901 |
| VRX@2004-01-02 | BHC | 0.026% | 0.9% | 2517 |
| PTEN@2004-01-02 | PTEN | 0.026% | 0.9% | 2096 |
| GCO@2004-01-02 | GCO | 0.024% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00077 | 295.4% | 0.2286% | 0.8% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00077 | 281.1% | -0.2168% | -0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00091 | 193.5% | 0.1764% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00099 | 145.0% | 0.1434% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00121 | 109.7% | 0.1324% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00076 | 171.6% | 0.1308% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00052 | 230.9% | -0.1204% | -0.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00106 | 103.9% | -0.1103% | -0.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00125 | -87.3% | -0.1089% | -0.4% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00087 | 124.5% | 0.1085% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.05 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **4,370**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
