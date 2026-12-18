# r2_ps11_voltime_rev__m3

PS11 main with m = 3 ADV-days.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.63 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.93 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.26 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.72 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 17.2% |
| cost-model cost a year | 5.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.42% / 0.84% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.75 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.88 | 0.70 |
| residual Sharpe after momentum and reversal | 0.63 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.77 |
| rank IC x 100 | 0.04 | 0.18 |
| IC t-stat | 0.26 | 0.93 |
| P&L t-stat, gross, unsmoothed | 2.21 | 2.04 |
| Sharpe, gross, best-net half-life | 0.58 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.65 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.91 | **0.63** | -0.04 | 0.92 | 0.91 |
| unsmoothed (h0) | 0.88 | 0.42 | -0.02 | 0.74 | 0.75 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.37 | 0.05 | -0.13 | 0.07 | 0.26 | -0.46 | -0.54 | -0.17 | -0.32 | 0.22 | 0.32 | 0.22 | 0.22 | -0.09 | 0.65 | -0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.17 | 0.88 | -6.97% | 9.55% | 75.8% |
| 2 | -0.72 | 0.91 | -2.61% | 5.65% | 44.8% |
| 5 | -0.29 | 0.84 | -1.10% | 3.98% | 31.6% |
| 10 | -0.08 | 0.77 | -0.29% | 2.96% | 23.5% |
| 20 | -0.04 | 0.58 | -0.17% | 2.17% | 17.2% |
| 40 | -0.13 | 0.32 | -0.52% | 1.60% | 12.7% |
| 60 | -0.20 | 0.17 | -0.86% | 1.36% | 10.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.02 | -0.00 | -0.16 | -0.08 | -0.06 | -0.17 | -0.18 | -0.17 | 0.00 | 0.16 | 0.10 | -0.06 | -0.17 | -0.07 | 0.01 | -0.02 | -0.01 | -0.07 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 2.00 | -1.51 | 3.64 | -2.76 | 1.85 | 0.86 |
| 2013 | 0.15 | 2.35 | -1.84 | 2.10 | -5.42 | 0.37 | -0.88 |
| 2014 | -0.17 | 0.10 | -2.45 | -0.54 | -5.67 | -0.51 | -1.31 |
| 2015 | 0.13 | 0.48 | -1.72 | 0.67 | -3.66 | -0.92 | -1.53 |
| 2016 | -0.58 | -0.47 | -2.87 | -0.20 | -4.57 | 1.16 | 0.26 |
| 2017 | 0.00 | 0.99 | -2.04 | 0.52 | -5.21 | 0.80 | -0.22 |
| 2018 | 0.14 | 1.05 | -1.85 | 1.07 | -4.08 | -0.10 | -0.99 |
| 2019 | -0.68 | -0.07 | -2.54 | -0.90 | -5.50 | 1.89 | 1.01 |
| 2020 | 1.12 | 2.17 | 1.46 | 2.48 | 1.16 | 1.04 | 0.75 |
| 2021 | -0.26 | 0.78 | -0.56 | 0.03 | -2.42 | 0.83 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.91

- Top 1% of name-days: 85% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 3.24% against 3.29%).
- Against the market: long side 1.93% a year (Sharpe 0.92), short side 1.37% (Sharpe 0.84; positive = its names lagged the market); long share 58%. Raw: long 9.80%, short -6.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.47% | 0.34 | 0.34 |
| mid | 47% | 1.54% | 1.07 | 0.34 |
| high | 39% | 1.28% | 0.88 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.029% | -0.9% | 2285 |
| CVI@2007-10-23 | CVI | -0.028% | -0.9% | 2517 |
| VRX@2004-01-02 | BHC | 0.028% | 0.8% | 2517 |
| SLCA@2012-02-01 | SLCA | 0.027% | 0.8% | 1740 |
| ICPT@2012-10-11 | ICPT | -0.027% | -0.8% | 2014 |
| UNFI@2004-01-02 | UNFI | -0.026% | -0.8% | 2517 |
| CWEI@2004-01-02 |  | -0.026% | -0.8% | 1340 |
| CSTM@2013-05-23 | CSTM | 0.026% | 0.8% | 1702 |
| NX@2008-04-24 | NX | 0.025% | 0.8% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.025% | -0.8% | 901 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00082 | 281.1% | -0.2295% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00121 | 171.6% | 0.2069% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00172 | 109.7% | 0.1892% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00116 | 145.0% | 0.1684% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00051 | 295.4% | 0.1519% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00144 | 95.1% | -0.1373% | -0.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00090 | 146.0% | 0.1313% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00118 | 108.0% | -0.1273% | -0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00061 | 199.7% | -0.1227% | -0.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00121 | 97.6% | 0.1180% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.88

- Top 1% of name-days: 60% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 2.79% against 2.83%).
- Against the market: long side 1.45% a year (Sharpe 0.81), short side 1.39% (Sharpe 0.90; positive = its names lagged the market); long share 51%. Raw: long 9.33%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.69% | 0.56 | 0.34 |
| mid | 41% | 1.17% | 0.86 | 0.34 |
| high | 34% | 0.97% | 0.75 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.058% | -2.1% | 2285 |
| SLCA@2012-02-01 | SLCA | 0.033% | 1.2% | 1740 |
| CSTM@2013-05-23 | CSTM | 0.032% | 1.1% | 1702 |
| HOLI@2008-08-01 | HOLI | 0.028% | 1.0% | 2390 |
| CWEI@2004-01-02 |  | -0.027% | -1.0% | 1337 |
| ICPT@2012-10-11 | ICPT | -0.027% | -0.9% | 2013 |
| MXWL@2004-01-02 | MXWL | -0.026% | -0.9% | 901 |
| VRX@2004-01-02 | BHC | 0.026% | 0.9% | 2517 |
| PTEN@2004-01-02 | PTEN | 0.025% | 0.9% | 2096 |
| XONE@2013-02-07 |  | -0.025% | -0.9% | 1184 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00075 | 295.4% | 0.2228% | 0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00075 | 281.1% | -0.2096% | -0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00088 | 193.5% | 0.1704% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00100 | 145.0% | 0.1444% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00120 | 109.7% | 0.1319% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00077 | 171.6% | 0.1314% | 0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00114 | 103.9% | -0.1182% | -0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00051 | 230.9% | -0.1169% | -0.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00128 | -87.3% | -0.1116% | -0.4% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00088 | 124.5% | 0.1092% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.04 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **9,116**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
