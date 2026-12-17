# r2_ps11_voltime_rev__1530_m3

__1530 with m = 3 ADV-days.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.63 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.95 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 68% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.16 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 2.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.17 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.51 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 16.5% |
| cost-model cost a year | 5.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.58% / 1.05% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.69 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.77 | 0.45 |
| residual Sharpe after momentum and reversal | 0.63 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.71 |
| rank IC x 100 | 0.35 | 0.45 |
| IC t-stat | 2.16 | 2.29 |
| P&L t-stat, gross, unsmoothed | 2.17 | 1.47 |
| Sharpe, gross, best-net half-life | 0.65 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.03 |
| best-net half-life | 20 | 20 |
| style R² | 0.68 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.93 | **0.63** | -0.02 | 0.96 | 0.85 |
| unsmoothed (h0) | 0.77 | 0.34 | 0.01 | 0.67 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.39 | 0.08 | -0.12 | 0.07 | 0.23 | -0.42 | -0.62 | -0.15 | -0.30 | 0.18 | 0.30 | 0.19 | 0.07 | -0.09 | 0.68 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.86 | 0.77 | -6.61% | 9.11% | 72.3% |
| 2 | -0.51 | 0.93 | -2.00% | 5.38% | 42.7% |
| 5 | -0.11 | 0.89 | -0.46% | 3.81% | 30.2% |
| 10 | 0.07 | 0.83 | 0.26% | 2.84% | 22.5% |
| 20 | 0.07 | 0.65 | 0.29% | 2.08% | 16.5% |
| 40 | -0.04 | 0.39 | -0.15% | 1.54% | 12.2% |
| 60 | -0.12 | 0.24 | -0.53% | 1.31% | 10.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.04 | -0.01 | -0.04 | -0.16 | -0.11 | -0.10 | -0.17 | -0.20 | -0.13 | 0.02 | 0.15 | 0.08 | -0.08 | -0.16 | -0.07 | 0.00 | -0.02 | -0.05 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 2.33 | -0.98 | 2.20 | -3.57 | 2.12 | 1.14 |
| 2013 | 0.07 | 2.02 | -1.80 | 0.78 | -5.77 | 0.76 | -0.45 |
| 2014 | 0.26 | 0.06 | -2.26 | -0.18 | -4.47 | -0.54 | -1.29 |
| 2015 | 0.58 | 0.60 | -1.51 | 0.52 | -3.36 | -0.74 | -1.35 |
| 2016 | 0.30 | 0.43 | -1.70 | 1.21 | -2.24 | 1.33 | 0.48 |
| 2017 | 0.60 | 1.27 | -1.65 | 1.40 | -3.83 | 0.85 | -0.14 |
| 2018 | 0.52 | 1.67 | -0.97 | 1.93 | -2.72 | 0.04 | -0.82 |
| 2019 | -0.28 | -0.42 | -2.63 | -1.06 | -4.96 | 1.76 | 0.90 |
| 2020 | 1.30 | 2.12 | 1.51 | 1.81 | 0.67 | 1.15 | 0.89 |
| 2021 | -0.07 | 0.32 | -0.83 | -0.11 | -2.20 | 0.68 | 0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.93

- Top 1% of name-days: 68% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 3.59% against 3.63%).
- Against the market: long side 1.95% a year (Sharpe 0.88), short side 1.69% (Sharpe 0.94; positive = its names lagged the market); long share 54%. Raw: long 9.79%, short -6.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.16% | 0.78 | 0.34 |
| mid | 39% | 1.42% | 0.93 | 0.34 |
| high | 29% | 1.06% | 0.71 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.042% | -1.2% | 2285 |
| CWEI@2004-01-02 |  | -0.035% | -1.0% | 1340 |
| CSTM@2013-05-23 | CSTM | 0.028% | 0.8% | 1702 |
| NAHC@2005-04-21 | HOLI | 0.027% | 0.8% | 2390 |
| GCO@2004-01-02 | GCO | 0.026% | 0.7% | 2517 |
| NX@2004-01-02 | NX | 0.026% | 0.7% | 2517 |
| ICPT@2004-01-02 | ICPT | -0.025% | -0.7% | 2014 |
| SUPN@2012-05-01 | SUPN | 0.023% | 0.6% | 1638 |
| ESI@2004-01-02 | ESI | -0.023% | -0.6% | 691 |
| MBI@2004-01-02 | MBI | -0.023% | -0.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00067 | 295.4% | 0.1978% | 0.5% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00065 | 281.1% | -0.1835% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00117 | 145.0% | 0.1693% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00154 | 109.7% | 0.1685% | 0.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00138 | 110.5% | 0.1530% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00085 | 171.6% | 0.1466% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00136 | 95.1% | -0.1293% | -0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00103 | 124.5% | 0.1280% | 0.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00126 | 97.6% | 0.1232% | 0.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00101 | 119.6% | 0.1205% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.77

- Top 1% of name-days: 27% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.76% against 2.74%).
- Against the market: long side 1.08% a year (Sharpe 0.56), short side 1.66% (Sharpe 0.98; positive = its names lagged the market); long share 39%. Raw: long 8.94%, short -6.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 1.71% | 1.23 | 0.34 |
| mid | 26% | 0.72% | 0.49 | 0.34 |
| high | 11% | 0.31% | 0.23 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.046% | -1.7% | 2285 |
| CWEI@2004-01-02 |  | -0.035% | -1.3% | 1336 |
| ZAGG@2009-11-10 | ZAGG | 0.030% | 1.1% | 1087 |
| MBI@2004-01-02 | MBI | -0.029% | -1.1% | 2517 |
| GGC@2004-01-02 |  | -0.026% | -1.0% | 1174 |
| NAHC@2005-04-21 | HOLI | 0.025% | 0.9% | 2390 |
| ASPS@2009-08-10 | ASPS | -0.024% | -0.9% | 2180 |
| GLNG@2004-01-02 | GLNG | 0.024% | 0.9% | 2517 |
| MTRX@2004-01-02 | MTRX | 0.023% | 0.8% | 2181 |
| OMER@2009-10-08 | OMER | -0.023% | -0.8% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00093 | 230.9% | -0.2154% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00070 | 295.4% | 0.2055% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00095 | 145.0% | 0.1382% | 0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00125 | 103.9% | -0.1304% | -0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00104 | 124.5% | 0.1293% | 0.5% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00044 | 281.1% | -0.1238% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00101 | 119.6% | 0.1212% | 0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00092 | 130.0% | -0.1193% | -0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00106 | 109.7% | 0.1159% | 0.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00095 | 110.5% | 0.1048% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.19 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **3,894**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
