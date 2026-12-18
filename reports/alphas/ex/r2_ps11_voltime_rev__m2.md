# r2_ps11_voltime_rev__m2

PS11 main with m = 2 ADV-days.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.55 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.92 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.02 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.05 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -1.17 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 20.4% |
| cost-model cost a year | 6.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.44% / 0.83% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.75 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.73 | 0.53 |
| residual Sharpe after momentum and reversal | 0.55 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.77 |
| rank IC x 100 | 0.00 | 0.13 |
| IC t-stat | 0.02 | 0.68 |
| P&L t-stat, gross, unsmoothed | 1.88 | 1.66 |
| Sharpe, gross, best-net half-life | 0.57 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.07 |
| best-net half-life | 20 | 20 |
| style R² | 0.67 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.89 | **0.55** | -0.05 | 0.93 | 0.90 |
| unsmoothed (h0) | 0.73 | 0.22 | -0.02 | 0.65 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.37 | 0.05 | -0.12 | 0.07 | 0.25 | -0.45 | -0.57 | -0.17 | -0.32 | 0.22 | 0.32 | 0.21 | 0.21 | -0.09 | 0.67 | -1.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.14 | 0.73 | -9.69% | 11.71% | 92.9% |
| 2 | -1.05 | 0.89 | -3.85% | 6.90% | 54.8% |
| 5 | -0.47 | 0.84 | -1.82% | 4.80% | 38.1% |
| 10 | -0.20 | 0.77 | -0.79% | 3.53% | 28.0% |
| 20 | -0.14 | 0.57 | -0.56% | 2.57% | 20.4% |
| 40 | -0.20 | 0.31 | -0.85% | 1.88% | 14.9% |
| 60 | -0.27 | 0.16 | -1.16% | 1.59% | 12.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.03 | 0.01 | -0.21 | -0.08 | -0.01 | -0.12 | -0.20 | -0.23 | -0.07 | 0.12 | 0.15 | 0.02 | -0.21 | -0.10 | 0.01 | -0.00 | 0.00 | -0.05 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | 2.25 | -1.94 | 3.16 | -4.73 | 1.78 | 0.65 |
| 2013 | -0.06 | 2.09 | -2.90 | 1.15 | -8.29 | 0.48 | -0.96 |
| 2014 | -0.27 | -0.08 | -3.14 | -1.14 | -7.50 | -0.44 | -1.35 |
| 2015 | 0.22 | 0.53 | -2.16 | 0.51 | -4.84 | -0.96 | -1.66 |
| 2016 | -0.52 | -0.52 | -3.43 | 0.03 | -5.30 | 1.03 | -0.01 |
| 2017 | 0.08 | 1.03 | -2.63 | 0.92 | -6.43 | 0.79 | -0.39 |
| 2018 | 0.24 | 1.21 | -2.21 | 1.58 | -4.73 | -0.07 | -1.10 |
| 2019 | -0.63 | -0.40 | -3.38 | -1.13 | -6.81 | 1.75 | 0.72 |
| 2020 | 0.93 | 2.30 | 1.47 | 2.26 | 0.58 | 1.12 | 0.79 |
| 2021 | -0.45 | 0.53 | -1.06 | -0.26 | -3.39 | 0.73 | 0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.89

- Top 1% of name-days: 85% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 3.27% against 3.30%).
- Against the market: long side 1.92% a year (Sharpe 0.90), short side 1.38% (Sharpe 0.83; positive = its names lagged the market); long share 58%. Raw: long 9.79%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.60% | 0.42 | 0.34 |
| mid | 42% | 1.40% | 0.94 | 0.34 |
| high | 40% | 1.30% | 0.89 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.034% | -1.0% | 2285 |
| CVI@2007-10-23 | CVI | -0.031% | -0.9% | 2517 |
| SLCA@2012-02-01 | SLCA | 0.031% | 0.9% | 1740 |
| CWEI@2004-01-02 |  | -0.029% | -0.9% | 1340 |
| VRX@2004-01-02 | BHC | 0.028% | 0.8% | 2517 |
| AVII@2004-01-02 | SRPT | -0.027% | -0.8% | 2328 |
| CSTM@2013-05-23 | CSTM | 0.027% | 0.8% | 1702 |
| BZH@2004-01-02 | BZH | 0.026% | 0.8% | 2307 |
| HOLI@2008-08-01 | HOLI | 0.025% | 0.8% | 2390 |
| ICPT@2012-10-11 | ICPT | -0.025% | -0.7% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00076 | 281.1% | -0.2131% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00111 | 171.6% | 0.1902% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00129 | 145.0% | 0.1869% | 0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00055 | 295.4% | 0.1610% | 0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00103 | 146.0% | 0.1504% | 0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00075 | 199.7% | -0.1488% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00146 | 95.1% | -0.1391% | -0.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00139 | 97.6% | 0.1355% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00104 | 124.5% | 0.1299% | 0.4% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00155 | 82.0% | 0.1268% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.73

- Top 1% of name-days: 62% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 2.27% against 2.27%).
- Against the market: long side 1.14% a year (Sharpe 0.66), short side 1.13% (Sharpe 0.76; positive = its names lagged the market); long share 50%. Raw: long 9.03%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.67% | 0.55 | 0.34 |
| mid | 33% | 0.76% | 0.57 | 0.34 |
| high | 37% | 0.84% | 0.68 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.058% | -2.6% | 2285 |
| LCI@2004-01-02 | LCI | 0.034% | 1.5% | 1639 |
| CSTM@2013-05-23 | CSTM | 0.030% | 1.3% | 1702 |
| SAH@2004-01-02 | SAH | 0.028% | 1.3% | 2517 |
| ZAGG@2009-11-10 | ZAGG | 0.027% | 1.2% | 1087 |
| BAS@2005-12-09 | BAS | 0.026% | 1.2% | 1383 |
| CWEI@2004-01-02 |  | -0.025% | -1.1% | 1337 |
| HOLI@2008-08-01 | HOLI | 0.025% | 1.1% | 2390 |
| ICPT@2012-10-11 | ICPT | -0.024% | -1.1% | 2013 |
| CVNA@2017-04-28 | CVNA | 0.024% | 1.1% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00093 | 230.9% | -0.2137% | -0.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00074 | 281.1% | -0.2076% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00094 | 171.6% | 0.1605% | 0.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00148 | 103.9% | -0.1534% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00052 | 295.4% | 0.1522% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00078 | 193.5% | 0.1503% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00094 | 145.0% | 0.1363% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00098 | 124.5% | 0.1214% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00094 | 119.6% | 0.1130% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00086 | 130.0% | -0.1116% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.05 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **9,018**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
