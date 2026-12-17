# r2_ps11_voltime_rev__m2

PS11 main with m = 2 ADV-days.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.66 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.92 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 83% / 13% / -0% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.19 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.01 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.03 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 20.4% |
| cost-model cost a year | 6.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.47% / 0.90% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.76 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.79 | 0.57 |
| residual Sharpe after momentum and reversal | 0.66 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.78 |
| rank IC x 100 | 0.03 | 0.15 |
| IC t-stat | 0.19 | 0.78 |
| P&L t-stat, gross, unsmoothed | 2.01 | 1.77 |
| Sharpe, gross, best-net half-life | 0.58 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.05 |
| best-net half-life | 20 | 20 |
| style R² | 0.66 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.90 | **0.66** | -0.05 | 0.93 | 0.90 |
| unsmoothed (h0) | 0.79 | 0.34 | -0.02 | 0.65 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.38 | 0.06 | -0.12 | 0.06 | 0.22 | -0.46 | -0.57 | -0.18 | -0.29 | 0.19 | 0.31 | 0.21 | 0.08 | -0.11 | 0.66 | -1.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.04 | 0.79 | -9.50% | 11.71% | 93.0% |
| 2 | -1.03 | 0.90 | -3.81% | 6.90% | 54.8% |
| 5 | -0.46 | 0.84 | -1.78% | 4.80% | 38.1% |
| 10 | -0.18 | 0.78 | -0.71% | 3.54% | 28.1% |
| 20 | -0.12 | 0.58 | -0.47% | 2.57% | 20.4% |
| 40 | -0.19 | 0.32 | -0.79% | 1.88% | 14.9% |
| 60 | -0.25 | 0.17 | -1.10% | 1.59% | 12.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.05 | 0.00 | -0.22 | -0.07 | -0.01 | -0.11 | -0.20 | -0.23 | -0.05 | 0.12 | 0.16 | 0.01 | -0.21 | -0.10 | 0.02 | 0.01 | 0.01 | -0.06 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 2.17 | -1.98 | 3.33 | -4.52 | 1.64 | 0.52 |
| 2013 | -0.03 | 2.21 | -2.78 | 1.42 | -8.07 | 0.72 | -0.72 |
| 2014 | -0.26 | -0.06 | -3.12 | -1.04 | -7.32 | -0.44 | -1.35 |
| 2015 | 0.24 | 0.66 | -2.05 | 0.62 | -4.68 | -0.82 | -1.52 |
| 2016 | -0.44 | -0.38 | -3.29 | 0.17 | -5.19 | 1.07 | 0.03 |
| 2017 | 0.12 | 1.03 | -2.63 | 0.97 | -6.37 | 0.84 | -0.34 |
| 2018 | 0.24 | 1.12 | -2.28 | 1.58 | -4.68 | -0.16 | -1.18 |
| 2019 | -0.62 | -0.40 | -3.40 | -1.07 | -6.77 | 1.70 | 0.67 |
| 2020 | 0.92 | 2.26 | 1.44 | 2.23 | 0.58 | 1.09 | 0.77 |
| 2021 | -0.43 | 0.51 | -1.07 | -0.18 | -3.25 | 0.82 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.90

- Top 1% of name-days: 83% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 3.31% against 3.34%).
- Against the market: long side 1.95% a year (Sharpe 0.90), short side 1.40% (Sharpe 0.84; positive = its names lagged the market); long share 58%. Raw: long 9.79%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.68% | 0.47 | 0.34 |
| mid | 41% | 1.36% | 0.93 | 0.34 |
| high | 39% | 1.30% | 0.89 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.034% | -1.0% | 2285 |
| CVI@2007-10-23 | CVI | -0.032% | -0.9% | 2517 |
| SLCA@2012-02-01 | SLCA | 0.031% | 0.9% | 1740 |
| AVII@2004-01-02 | SRPT | -0.029% | -0.9% | 2328 |
| CWEI@2004-01-02 |  | -0.029% | -0.9% | 1340 |
| VRX@2004-01-02 | BHC | 0.028% | 0.8% | 2517 |
| CSTM@2013-05-23 | CSTM | 0.028% | 0.8% | 1702 |
| BZH@2004-01-02 | BZH | 0.026% | 0.8% | 2307 |
| NAHC@2005-04-21 | HOLI | 0.025% | 0.8% | 2390 |
| ICPT@2004-01-02 | ICPT | -0.025% | -0.7% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00077 | 281.1% | -0.2177% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00111 | 171.6% | 0.1906% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00128 | 145.0% | 0.1857% | 0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00055 | 295.4% | 0.1635% | 0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00080 | 199.7% | -0.1608% | -0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00100 | 146.0% | 0.1466% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00145 | 95.1% | -0.1380% | -0.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00139 | 97.6% | 0.1355% | 0.4% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00159 | 82.0% | 0.1304% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00104 | 124.5% | 0.1293% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.79

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.44% against 2.46%).
- Against the market: long side 1.26% a year (Sharpe 0.72), short side 1.21% (Sharpe 0.81; positive = its names lagged the market); long share 51%. Raw: long 9.11%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.83% | 0.67 | 0.34 |
| mid | 32% | 0.79% | 0.60 | 0.33 |
| high | 34% | 0.84% | 0.67 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.057% | -2.3% | 2285 |
| LCI@2004-01-02 | LCI | 0.034% | 1.4% | 1639 |
| CSTM@2013-05-23 | CSTM | 0.031% | 1.3% | 1702 |
| SAH@2004-01-02 | SAH | 0.029% | 1.2% | 2517 |
| BAS@2005-12-09 | BAS | 0.026% | 1.1% | 1383 |
| ZAGG@2009-11-10 | ZAGG | 0.026% | 1.0% | 1087 |
| CWEI@2004-01-02 |  | -0.025% | -1.0% | 1337 |
| NAHC@2005-04-21 | HOLI | 0.025% | 1.0% | 2390 |
| ICPT@2004-01-02 | ICPT | -0.024% | -1.0% | 2013 |
| CVNA@2017-04-28 | CVNA | 0.024% | 1.0% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00095 | 230.9% | -0.2185% | -0.9% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00076 | 281.1% | -0.2140% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00095 | 171.6% | 0.1634% | 0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00053 | 295.4% | 0.1559% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00079 | 193.5% | 0.1532% | 0.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00140 | 103.9% | -0.1451% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00093 | 145.0% | 0.1355% | 0.6% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00066 | 188.8% | 0.1247% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00097 | 124.5% | 0.1208% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00095 | 119.6% | 0.1135% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.03 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **3,810**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
