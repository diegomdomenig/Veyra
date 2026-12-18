# r2_ps55_rev_gate_illiq_shock__k1

PS55 main with k = 1.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.46 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.92 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 13% / 2% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.19 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.56 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.97 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -1.49 |
| annual return, net of 5 bps | -1.28% |
| daily turnover | 21.5% |
| cost-model cost a year | 7.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / 0.49% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.67 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.55 | 0.22 |
| residual Sharpe after momentum and reversal | 0.46 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.70 |
| rank IC x 100 | 0.02 | 0.04 |
| IC t-stat | 0.19 | 0.24 |
| P&L t-stat, gross, unsmoothed | 1.56 | 0.74 |
| Sharpe, gross, best-net half-life | 0.40 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.17 |
| best-net half-life | 40 | 40 |
| style R² | 0.71 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.89 | **0.46** | -0.03 | 0.90 | 0.84 |
| unsmoothed (h0) | 0.55 | 0.04 | 0.02 | 0.48 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.35 | -0.00 | -0.11 | 0.07 | 0.21 | -0.60 | -0.46 | -0.23 | -0.32 | 0.28 | 0.36 | 0.25 | 0.26 | -0.14 | 0.71 | -1.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.55 | 0.55 | -15.51% | 16.79% | 133.2% |
| 2 | -1.97 | 0.89 | -7.23% | 10.24% | 81.3% |
| 5 | -0.97 | 0.88 | -3.81% | 7.00% | 55.6% |
| 10 | -0.52 | 0.83 | -2.05% | 5.11% | 40.5% |
| 20 | -0.33 | 0.64 | -1.34% | 3.70% | 29.4% |
| 40 | -0.30 | 0.40 | -1.28% | 2.71% | 21.5% |
| 60 | -0.33 | 0.25 | -1.46% | 2.29% | 18.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.01 | 0.14 | -0.18 | -0.15 | -0.01 | -0.04 | -0.01 | -0.22 | -0.12 | 0.09 | 0.08 | 0.13 | -0.14 | -0.12 | 0.03 | 0.05 | 0.02 | -0.03 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.63 | 3.16 | -2.93 | 2.77 | -8.07 | 1.92 | 0.91 |
| 2013 | 0.19 | 2.36 | -4.68 | 1.66 | -11.83 | 0.17 | -1.07 |
| 2014 | -0.43 | -0.39 | -4.79 | -1.62 | -11.73 | -0.34 | -1.25 |
| 2015 | 0.17 | 0.53 | -3.42 | 0.36 | -7.47 | -1.28 | -1.92 |
| 2016 | -0.18 | -0.05 | -4.27 | 0.60 | -7.12 | 1.71 | 0.69 |
| 2017 | 0.04 | 1.13 | -4.25 | 0.54 | -9.56 | 0.47 | -0.58 |
| 2018 | 0.35 | 1.65 | -3.15 | 1.89 | -7.49 | -0.34 | -1.26 |
| 2019 | -0.57 | -0.72 | -5.12 | -1.18 | -10.37 | 1.40 | 0.48 |
| 2020 | 0.38 | 2.18 | 0.94 | 1.34 | -1.45 | 0.63 | 0.30 |
| 2021 | -0.34 | 0.09 | -2.13 | -0.24 | -4.77 | 0.41 | -0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.89

- Top 1% of name-days: 78% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 3.26% against 3.26%).
- Against the market: long side 1.84% a year (Sharpe 0.88), short side 1.42% (Sharpe 0.82; positive = its names lagged the market); long share 56%. Raw: long 9.71%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.67% | 0.49 | 0.34 |
| mid | 41% | 1.34% | 0.89 | 0.34 |
| high | 38% | 1.25% | 0.83 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.069% | -2.1% | 2285 |
| BZH@2004-01-02 | BZH | 0.031% | 0.9% | 2307 |
| VRX@2004-01-02 | BHC | 0.030% | 0.9% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.028% | 0.9% | 2390 |
| CVI@2007-10-23 | CVI | -0.028% | -0.9% | 2517 |
| SLCA@2012-02-01 | SLCA | 0.028% | 0.9% | 1740 |
| XONE@2013-02-07 |  | -0.026% | -0.8% | 1189 |
| GCO@2004-01-02 | GCO | 0.026% | 0.8% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.026% | 0.8% | 1491 |
| BWS@2004-01-02 | CAL | 0.025% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00152 | 171.6% | 0.2604% | 0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00182 | 134.8% | -0.2450% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00174 | 95.2% | -0.1655% | -0.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00058 | 281.1% | -0.1623% | -0.5% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00389 | -41.2% | 0.1601% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00053 | 295.4% | 0.1557% | 0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00106 | 146.0% | 0.1552% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00159 | 95.1% | -0.1515% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00104 | 145.0% | 0.1501% | 0.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00217 | 67.9% | -0.1471% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: 48% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.52% against 1.53%).
- Against the market: long side 0.87% a year (Sharpe 0.54), short side 0.66% (Sharpe 0.48; positive = its names lagged the market); long share 57%. Raw: long 8.75%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.49% | 0.43 | 0.34 |
| mid | 39% | 0.59% | 0.46 | 0.33 |
| high | 29% | 0.44% | 0.39 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.086% | -5.7% | 2285 |
| WATT@2014-03-28 | WATT | 0.031% | 2.0% | 669 |
| ZAGG@2009-11-10 | ZAGG | 0.029% | 1.9% | 1087 |
| BWS@2004-01-02 | CAL | 0.028% | 1.8% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.026% | 1.7% | 2390 |
| TSRO@2012-06-28 |  | 0.026% | 1.7% | 1401 |
| SAH@2004-01-02 | SAH | 0.025% | 1.7% | 2517 |
| LCI@2004-01-02 | LCI | 0.025% | 1.6% | 1639 |
| CHRS@2014-11-06 | CHRS | 0.025% | 1.6% | 1491 |
| SCTY@2012-12-13 |  | -0.024% | -1.6% | 751 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 230.9% | -0.2083% | -1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00117 | 168.1% | 0.1961% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00111 | 171.6% | 0.1905% | 1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00115 | 134.8% | -0.1546% | -1.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00139 | 103.9% | -0.1442% | -0.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00051 | 281.1% | -0.1429% | -0.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00111 | 124.5% | 0.1385% | 0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00094 | 145.0% | 0.1363% | 0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00098 | 130.0% | -0.1269% | -0.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00121 | 92.7% | -0.1126% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.02 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **56,422**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
