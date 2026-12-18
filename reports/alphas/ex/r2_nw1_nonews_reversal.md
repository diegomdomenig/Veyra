# r2_nw1_nonews_reversal

Minus the industry-adjusted standardised move of t-1 (z, clipped +-6) where t-1 had no article (NONEWS: no non-LIST and no LIST article in its close-to-close window) and no non-LIST article is known by 15:30 of t; 0 elsewhere (catalogue variant a).

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.49 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.93 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 14% / -0% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.34 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.55 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.00 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -1.59 |
| annual return, net of 5 bps | -0.94% |
| daily turnover | 19.0% |
| cost-model cost a year | 7.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 0.71% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.71 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.55 | 0.25 |
| residual Sharpe after momentum and reversal | 0.49 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.74 |
| rank IC x 100 | -0.04 | 0.04 |
| IC t-stat | -0.34 | 0.22 |
| P&L t-stat, gross, unsmoothed | 1.55 | 0.82 |
| Sharpe, gross, best-net half-life | 0.46 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.15 |
| best-net half-life | 40 | 40 |
| style R² | 0.66 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.89 | **0.49** | -0.05 | 0.81 | 0.79 |
| unsmoothed (h0) | 0.55 | 0.06 | 0.03 | 0.49 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.32 | 0.00 | -0.10 | 0.06 | 0.22 | -0.55 | -0.47 | -0.21 | -0.30 | 0.27 | 0.35 | 0.26 | 0.25 | -0.12 | 0.66 | -1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.79 | 0.55 | -17.32% | 18.72% | 148.6% |
| 2 | -2.05 | 0.88 | -6.82% | 9.51% | 75.5% |
| 5 | -1.00 | 0.89 | -3.41% | 6.20% | 49.2% |
| 10 | -0.51 | 0.86 | -1.76% | 4.45% | 35.3% |
| 20 | -0.30 | 0.69 | -1.06% | 3.23% | 25.6% |
| 40 | -0.26 | 0.46 | -0.94% | 2.39% | 19.0% |
| 60 | -0.28 | 0.33 | -1.06% | 2.05% | 16.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.06 | 0.18 | -0.18 | -0.14 | 0.04 | -0.02 | 0.02 | -0.20 | -0.08 | 0.06 | 0.09 | 0.14 | -0.14 | -0.08 | 0.04 | 0.06 | 0.01 | -0.08 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | 2.23 | -1.21 | 2.80 | -7.68 | 2.16 | 1.11 |
| 2013 | -0.02 | 1.98 | -2.30 | 1.31 | -11.56 | 0.57 | -0.69 |
| 2014 | -0.61 | -0.33 | -2.69 | -2.01 | -11.00 | -0.43 | -1.26 |
| 2015 | 0.30 | 0.61 | -1.69 | 1.03 | -6.52 | -1.01 | -1.62 |
| 2016 | -0.21 | -0.05 | -2.61 | 0.36 | -7.20 | 1.07 | 0.07 |
| 2017 | -0.03 | 1.54 | -1.54 | 0.84 | -9.03 | 0.87 | -0.11 |
| 2018 | 0.40 | 1.22 | -1.77 | 2.37 | -6.60 | -0.40 | -1.26 |
| 2019 | -0.65 | 0.02 | -2.76 | -2.00 | -10.78 | 1.04 | 0.15 |
| 2020 | 0.22 | 1.67 | 0.80 | 1.14 | -1.97 | 0.69 | 0.31 |
| 2021 | -0.24 | 0.95 | -0.56 | 0.25 | -4.57 | 1.04 | 0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.89

- Top 1% of name-days: 70% of the gross P&L (14% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 3.10% against 3.04%).
- Against the market: long side 1.66% a year (Sharpe 0.90), short side 1.39% (Sharpe 0.80; positive = its names lagged the market); long share 55%. Raw: long 9.54%, short -6.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.43% | 0.30 | 0.36 |
| mid | 49% | 1.48% | 1.04 | 0.35 |
| high | 37% | 1.13% | 0.90 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.043% | -1.4% | 2014 |
| INSM@2004-01-02 | INSM | 0.037% | 1.2% | 2055 |
| ARNA@2004-01-02 | ARNA | 0.035% | 1.2% | 1613 |
| CVI@2007-10-23 | CVI | -0.035% | -1.2% | 2517 |
| BZH@2004-01-02 | BZH | 0.033% | 1.1% | 2307 |
| ARVN@2018-09-27 | ARVN | -0.033% | -1.1% | 522 |
| ACHC@2011-11-01 | ACHC | 0.031% | 1.0% | 2264 |
| BTE@2006-03-27 | BTE | -0.030% | -1.0% | 983 |
| CWEI@2004-01-02 |  | -0.029% | -1.0% | 1340 |
| SPPI@2004-01-02 | SPPI | 0.029% | 1.0% | 1591 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00122 | 281.1% | -0.3426% | -1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00240 | 110.5% | 0.2647% | 0.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00210 | 95.1% | -0.1993% | -0.7% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | -0.00331 | 53.2% | -0.1761% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00115 | 145.0% | 0.1669% | 0.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00203 | -75.9% | 0.1541% | 0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00134 | 112.4% | -0.1506% | -0.5% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00258 | -58.4% | -0.1505% | -0.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00176 | 84.4% | 0.1483% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00104 | 140.1% | 0.1453% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: 54% of the gross P&L (14% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.68% against 1.65%).
- Against the market: long side 0.96% a year (Sharpe 0.59), short side 0.70% (Sharpe 0.40; positive = its names lagged the market); long share 58%. Raw: long 8.84%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.64% | 0.45 | 0.38 |
| mid | 36% | 0.60% | 0.41 | 0.35 |
| high | 25% | 0.41% | 0.38 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.043% | -2.6% | 1435 |
| WATT@2014-03-28 | WATT | 0.040% | 2.4% | 523 |
| ZAGG@2009-11-10 | ZAGG | 0.037% | 2.3% | 890 |
| ACHC@2011-11-01 | ACHC | 0.036% | 2.2% | 1936 |
| FLXN@2014-02-12 |  | 0.034% | 2.1% | 974 |
| BAS@2005-12-09 | BAS | 0.034% | 2.0% | 1157 |
| ITCI@2014-01-31 | ITCI | 0.032% | 1.9% | 1317 |
| EGHT@2004-01-02 | EGHT | 0.031% | 1.9% | 1948 |
| MED@2004-01-02 | MED | -0.031% | -1.9% | 2253 |
| HOLI@2008-08-01 | HOLI | 0.030% | 1.8% | 2185 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00145 | 281.1% | -0.4087% | -2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00175 | 193.5% | 0.3378% | 2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00192 | 168.1% | 0.3233% | 2.0% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00285 | 69.6% | -0.1983% | -1.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00178 | 110.5% | 0.1966% | 1.2% |  |
| 2020-03-16 | EXTN@2015-11-04 | EXTN | -0.00516 | -35.2% | 0.1814% | 1.1% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00226 | 76.2% | 0.1724% | 1.0% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00291 | -54.0% | -0.1573% | -1.0% |  |
| 2020-03-18 | ATKR@2016-06-10 | ATKR | 0.00374 | -40.8% | -0.1524% | -0.9% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00203 | -72.0% | -0.1464% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.01 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **14,940**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
