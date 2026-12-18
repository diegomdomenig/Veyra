# r2_nw1_nonews_reversal__avw

Main weighted by volume without news: -z[t-1] x ln(dollar volume of t-1 over its 63-session mean), floored at 0, on NONEWS names.

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.10** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.78 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.16 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 20% / 0% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.90 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 66% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.78 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.87 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -2.06 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 17.3% |
| cost-model cost a year | 6.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 1.14% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.90 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.62 | 0.39 |
| residual Sharpe after momentum and reversal | 0.78 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 1.16 | 0.97 |
| rank IC x 100 | -0.10 | 0.04 |
| IC t-stat | -0.90 | 0.34 |
| P&L t-stat, gross, unsmoothed | 1.78 | 1.24 |
| Sharpe, gross, best-net half-life | 0.75 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.08 |
| best-net half-life | 20 | 20 |
| style R² | 0.50 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.10 | **0.78** | 0.02 | 0.63 | 0.67 |
| unsmoothed (h0) | 0.62 | 0.21 | 0.01 | 0.48 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.28 | 0.01 | -0.07 | 0.07 | 0.24 | -0.18 | -0.60 | 0.01 | -0.26 | 0.12 | 0.20 | 0.17 | 0.14 | 0.03 | 0.50 | -1.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.85 | 0.62 | -18.55% | 20.26% | 160.8% |
| 2 | -1.87 | 1.10 | -5.34% | 8.22% | 65.3% |
| 5 | -0.78 | 1.08 | -2.08% | 4.70% | 37.3% |
| 10 | -0.36 | 0.97 | -0.91% | 3.13% | 24.8% |
| 20 | -0.23 | 0.75 | -0.56% | 2.18% | 17.3% |
| 40 | -0.28 | 0.46 | -0.71% | 1.62% | 12.9% |
| 60 | -0.34 | 0.31 | -0.88% | 1.42% | 11.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.16 | 0.02 | 0.00 | 0.02 | 0.13 | 0.02 | 0.07 | 0.08 | 0.08 | 0.06 | -0.05 | -0.08 | 0.05 | 0.06 | 0.09 | 0.19 | -0.12 | -0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 2.46 | -2.40 | 2.57 | -7.12 | 1.66 | 0.35 |
| 2013 | -0.04 | 2.74 | -2.98 | 1.23 | -8.98 | 0.73 | -0.93 |
| 2014 | -1.20 | -0.89 | -4.38 | -2.01 | -9.36 | -0.96 | -1.83 |
| 2015 | 0.41 | 2.03 | -1.89 | 2.41 | -5.47 | 0.66 | -0.49 |
| 2016 | 0.29 | 0.42 | -3.55 | 0.92 | -6.88 | 0.23 | -1.09 |
| 2017 | -0.17 | 0.40 | -3.98 | -0.89 | -9.60 | 1.45 | 0.15 |
| 2018 | 0.09 | 2.15 | -2.20 | 1.97 | -6.72 | 0.31 | -1.03 |
| 2019 | -0.83 | -0.08 | -4.13 | -1.91 | -9.68 | 0.62 | -0.70 |
| 2020 | 0.15 | 1.97 | 0.55 | 1.46 | -2.15 | 1.48 | 0.95 |
| 2021 | 0.19 | 0.90 | -1.46 | 0.64 | -4.06 | 1.46 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.10

- Top 1% of name-days: 63% of the gross P&L (20% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.16 (return a year 3.24% against 3.14%).
- Against the market: long side 1.32% a year (Sharpe 0.94), short side 1.82% (Sharpe 0.84; positive = its names lagged the market); long share 42%. Raw: long 9.19%, short -6.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.80% | 0.58 | 0.38 |
| mid | 41% | 1.29% | 0.91 | 0.35 |
| high | 33% | 1.05% | 0.96 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.090% | -2.9% | 2014 |
| ZONA@2004-01-02 | RPRX | -0.064% | -2.0% | 673 |
| HA@2004-01-02 | HA | -0.048% | -1.5% | 2370 |
| ITCI@2014-01-31 | ITCI | 0.044% | 1.4% | 1595 |
| NNBR@2004-02-06 | NNBR | 0.042% | 1.3% | 1153 |
| GCO@2004-01-02 | GCO | 0.041% | 1.3% | 2517 |
| WNC@2004-01-02 | WNC | 0.041% | 1.3% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.041% | 1.3% | 1897 |
| ACHC@2011-11-01 | ACHC | 0.040% | 1.3% | 2264 |
| CLF@2004-01-02 | CLF | -0.039% | -1.2% | 2223 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00312 | 281.1% | -0.8781% | -2.8% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | -0.00743 | 53.2% | -0.3956% | -1.3% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00462 | 84.4% | 0.3894% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00196 | 193.5% | 0.3789% | 1.2% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | 0.00560 | -55.6% | -0.3111% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00203 | 145.0% | 0.2937% | 0.9% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00346 | 74.1% | 0.2569% | 0.8% |  |
| 2020-05-08 | CWH@2016-10-07 | CWH | -0.00748 | 29.5% | -0.2207% | -0.7% |  |
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.00312 | -65.9% | -0.2052% | -0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00215 | 95.1% | -0.2048% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.62

- Top 1% of name-days: 52% of the gross P&L (25% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 2.07% against 1.96%).
- Against the market: long side 0.75% a year (Sharpe 0.40), short side 1.21% (Sharpe 0.47; positive = its names lagged the market); long share 38%. Raw: long 8.63%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.76% | 0.42 | 0.39 |
| mid | 25% | 0.49% | 0.29 | 0.35 |
| high | 36% | 0.71% | 0.57 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.107% | -5.5% | 1435 |
| ITCI@2014-01-31 | ITCI | 0.079% | 4.0% | 1317 |
| ZONA@2004-01-02 | RPRX | -0.066% | -3.3% | 569 |
| BLUE@2013-06-19 | BLUE | -0.064% | -3.2% | 1306 |
| CRR@2004-01-02 | CRR | 0.059% | 3.0% | 1536 |
| GCO@2004-01-02 | GCO | 0.054% | 2.8% | 2179 |
| FOSL@2004-01-02 | FOSL | -0.054% | -2.8% | 1625 |
| WRLD@2004-01-02 | WRLD | -0.051% | -2.6% | 2251 |
| BBIO@2019-06-27 | BBIO | -0.050% | -2.6% | 187 |
| RGS@2004-01-02 | RGS | 0.049% | 2.5% | 2173 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00466 | 281.1% | -1.3102% | -6.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00505 | 193.5% | 0.9768% | 5.0% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00812 | -72.0% | -0.5846% | -3.0% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00625 | 84.4% | 0.5276% | 2.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00570 | 74.1% | 0.4226% | 2.2% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00522 | 72.4% | -0.3776% | -1.9% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00568 | 65.5% | -0.3723% | -1.9% |  |
| 2013-12-30 | PZZA@2004-01-02 | PZZA | -0.00754 | -48.9% | 0.3685% | 1.9% |  |
| 2016-08-01 | FLTX@2012-10-05 | FLTX | -0.00951 | 38.7% | -0.3682% | -1.9% |  |
| 2020-05-08 | CWH@2016-10-07 | CWH | -0.01179 | 29.5% | -0.3480% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.02 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **16,494**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
