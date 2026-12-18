# r2_nw1_nonews_reversal__half

Main standardised within size half (catalogue variant e): z-scored separately among the live names of each half.

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.52 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.94 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 14% / -0% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.28 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.55 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.00 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -1.59 |
| annual return, net of 5 bps | -0.93% |
| daily turnover | 19.0% |
| cost-model cost a year | 7.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 0.72% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.77 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.55 | 0.30 |
| residual Sharpe after momentum and reversal | 0.52 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.80 |
| rank IC x 100 | -0.03 | 0.05 |
| IC t-stat | -0.28 | 0.36 |
| P&L t-stat, gross, unsmoothed | 1.55 | 0.98 |
| Sharpe, gross, best-net half-life | 0.47 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.18 |
| best-net half-life | 40 | 40 |
| style R² | 0.66 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.90 | **0.52** | -0.06 | 0.81 | 0.79 |
| unsmoothed (h0) | 0.55 | 0.06 | 0.03 | 0.49 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.32 | 0.01 | -0.09 | 0.05 | 0.23 | -0.55 | -0.47 | -0.21 | -0.30 | 0.27 | 0.35 | 0.26 | 0.25 | -0.12 | 0.66 | -1.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.82 | 0.55 | -17.32% | 18.72% | 148.6% |
| 2 | -2.06 | 0.89 | -6.80% | 9.51% | 75.5% |
| 5 | -1.00 | 0.90 | -3.39% | 6.20% | 49.2% |
| 10 | -0.51 | 0.87 | -1.75% | 4.45% | 35.4% |
| 20 | -0.30 | 0.70 | -1.05% | 3.23% | 25.6% |
| 40 | -0.25 | 0.47 | -0.93% | 2.39% | 19.0% |
| 60 | -0.28 | 0.33 | -1.05% | 2.05% | 16.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.06 | 0.17 | -0.18 | -0.13 | 0.04 | -0.01 | 0.03 | -0.20 | -0.09 | 0.07 | 0.07 | 0.14 | -0.14 | -0.08 | 0.04 | 0.07 | 0.00 | -0.07 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 2.26 | -1.22 | 2.78 | -7.90 | 2.12 | 1.08 |
| 2013 | -0.04 | 1.92 | -2.40 | 1.25 | -11.76 | 0.52 | -0.74 |
| 2014 | -0.58 | -0.35 | -2.72 | -2.07 | -11.22 | -0.48 | -1.31 |
| 2015 | 0.30 | 0.61 | -1.69 | 1.02 | -6.54 | -1.03 | -1.64 |
| 2016 | -0.16 | -0.04 | -2.61 | 0.35 | -7.27 | 1.10 | 0.12 |
| 2017 | 0.01 | 1.64 | -1.45 | 0.84 | -9.00 | 0.90 | -0.08 |
| 2018 | 0.39 | 1.30 | -1.69 | 2.32 | -6.63 | -0.36 | -1.22 |
| 2019 | -0.67 | 0.08 | -2.71 | -1.99 | -10.81 | 1.11 | 0.23 |
| 2020 | 0.27 | 1.70 | 0.82 | 1.21 | -1.91 | 0.70 | 0.32 |
| 2021 | -0.27 | 0.92 | -0.60 | 0.22 | -4.60 | 1.02 | 0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.90

- Top 1% of name-days: 69% of the gross P&L (14% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 3.12% against 3.06%).
- Against the market: long side 1.67% a year (Sharpe 0.90), short side 1.40% (Sharpe 0.82; positive = its names lagged the market); long share 54%. Raw: long 9.54%, short -6.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.40% | 0.29 | 0.36 |
| mid | 50% | 1.52% | 1.07 | 0.35 |
| high | 37% | 1.14% | 0.89 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.044% | -1.4% | 2014 |
| INSM@2004-01-02 | INSM | 0.038% | 1.2% | 2055 |
| CVI@2007-10-23 | CVI | -0.035% | -1.2% | 2517 |
| ARNA@2004-01-02 | ARNA | 0.035% | 1.1% | 1613 |
| ARVN@2018-09-27 | ARVN | -0.033% | -1.1% | 522 |
| BZH@2004-01-02 | BZH | 0.032% | 1.1% | 2307 |
| BTE@2006-03-27 | BTE | -0.031% | -1.0% | 983 |
| ACHC@2011-11-01 | ACHC | 0.031% | 1.0% | 2264 |
| SPPI@2004-01-02 | SPPI | 0.030% | 1.0% | 1591 |
| CWEI@2004-01-02 |  | -0.029% | -1.0% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00128 | 281.1% | -0.3596% | -1.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00273 | 110.5% | 0.3012% | 1.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00206 | 95.1% | -0.1962% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00127 | 145.0% | 0.1836% | 0.6% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | -0.00336 | 53.2% | -0.1785% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00137 | 112.4% | -0.1537% | -0.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00179 | 84.4% | 0.1513% | 0.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00197 | -75.9% | 0.1497% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00105 | 140.1% | 0.1475% | 0.5% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00246 | -58.4% | -0.1438% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: 53% of the gross P&L (14% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.68% against 1.64%).
- Against the market: long side 0.97% a year (Sharpe 0.60), short side 0.68% (Sharpe 0.39; positive = its names lagged the market); long share 59%. Raw: long 8.86%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.64% | 0.46 | 0.38 |
| mid | 36% | 0.59% | 0.40 | 0.35 |
| high | 25% | 0.42% | 0.38 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.043% | -2.6% | 1435 |
| WATT@2014-03-28 | WATT | 0.039% | 2.4% | 523 |
| ACHC@2011-11-01 | ACHC | 0.035% | 2.1% | 1936 |
| ZAGG@2009-11-10 | ZAGG | 0.035% | 2.1% | 890 |
| FLXN@2014-02-12 |  | 0.035% | 2.1% | 974 |
| BAS@2005-12-09 | BAS | 0.034% | 2.1% | 1157 |
| EGHT@2004-01-02 | EGHT | 0.033% | 2.0% | 1948 |
| ITCI@2014-01-31 | ITCI | 0.032% | 1.9% | 1317 |
| MBI@2004-01-02 | MBI | -0.030% | -1.9% | 2113 |
| CSTM@2013-05-23 | CSTM | 0.030% | 1.8% | 1482 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00148 | 281.1% | -0.4158% | -2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00171 | 193.5% | 0.3301% | 2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00196 | 168.1% | 0.3287% | 2.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00196 | 110.5% | 0.2165% | 1.3% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00294 | 69.6% | -0.2047% | -1.2% |  |
| 2020-03-16 | EXTN@2015-11-04 | EXTN | -0.00510 | -35.2% | 0.1795% | 1.1% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00229 | 76.2% | 0.1746% | 1.1% |  |
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.00238 | -65.9% | -0.1567% | -1.0% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00285 | -54.0% | -0.1538% | -0.9% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00180 | 84.4% | 0.1518% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.01 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **15,290**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
