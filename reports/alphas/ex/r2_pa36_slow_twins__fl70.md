# r2_pa36_slow_twins__fl70

PA36 with the weekly correlation floor at 0.7.

Family PX-A, catalogue idea PA36; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.01** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.73 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.02 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 13% / -10% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.09 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.03 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.01% |
| daily turnover | 8.8% |
| cost-model cost a year | 3.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 1.19% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.91 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.00 | 0.85 |
| residual Sharpe after momentum and reversal | 0.73 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.93 |
| rank IC x 100 | 0.15 | 0.13 |
| IC t-stat | 1.09 | 0.91 |
| P&L t-stat, gross, unsmoothed | 2.46 | 2.41 |
| Sharpe, gross, best-net half-life | 0.57 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.01 | **0.73** | -0.05 | 0.36 | 0.34 |
| unsmoothed (h0) | 1.00 | 0.67 | -0.02 | 0.38 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.22 | -0.06 | -0.01 | 0.05 | 0.12 | -0.44 | -0.23 | -0.11 | -0.21 | 0.21 | 0.24 | 0.18 | 0.16 | -0.14 | 0.32 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.54 | 1.00 | -5.92% | 7.99% | 63.5% |
| 2 | -1.03 | 1.01 | -2.39% | 4.47% | 35.5% |
| 5 | -0.51 | 0.98 | -1.22% | 3.31% | 26.2% |
| 10 | -0.34 | 0.86 | -0.82% | 2.62% | 20.8% |
| 20 | -0.14 | 0.80 | -0.33% | 1.95% | 15.5% |
| 40 | -0.10 | 0.59 | -0.24% | 1.37% | 10.8% |
| 60 | -0.00 | 0.57 | -0.01% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.10 | 0.13 | 0.04 | -0.01 | 0.04 | 0.10 | 0.09 | 0.10 | 0.16 | 0.08 | 0.17 | 0.15 | 0.13 | 0.09 | 0.10 | -0.02 | -0.17 | -0.11 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 1.27 | -0.76 | 1.54 | -1.89 | 1.01 | 0.40 |
| 2013 | 0.67 | 1.12 | -1.48 | 0.97 | -3.47 | 0.86 | 0.01 |
| 2014 | -0.27 | -0.23 | -2.75 | -0.61 | -5.06 | -0.34 | -0.95 |
| 2015 | 0.63 | 1.24 | -0.78 | 1.30 | -2.56 | -0.49 | -1.08 |
| 2016 | -0.41 | -0.51 | -2.87 | -1.28 | -5.62 | 0.84 | 0.21 |
| 2017 | 0.01 | 1.01 | -2.58 | 0.93 | -5.54 | 0.39 | -0.41 |
| 2018 | -0.12 | 2.22 | -0.99 | 1.90 | -3.94 | 0.19 | -0.50 |
| 2019 | -0.12 | 1.82 | -1.38 | 0.81 | -4.90 | 1.23 | 0.50 |
| 2020 | 0.57 | 1.60 | 0.52 | 2.21 | 0.41 | 1.66 | 1.29 |
| 2021 | 0.12 | 1.04 | -1.05 | 1.36 | -2.40 | -0.18 | -0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.01

- Top 1% of name-days: 45% of the gross P&L (13% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 2.35% against 2.33%).
- Against the market: long side 0.79% a year (Sharpe 0.20), short side 1.56% (Sharpe 0.41; positive = its names lagged the market); long share 34%. Raw: long 8.66%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.04% | -0.04 | 0.19 |
| mid | 33% | 0.78% | 0.52 | 0.28 |
| high | 68% | 1.59% | 0.87 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WNR@2006-01-19 |  | 0.199% | 8.5% | 1196 |
| CDE@2004-01-02 | CDE | -0.187% | -8.0% | 1949 |
| UAUA@2006-02-02 | UAL | 0.183% | 7.8% | 1973 |
| HOC@2004-01-02 | HFC | -0.180% | -7.7% | 1804 |
| EGO@2004-01-02 | EGO | -0.147% | -6.3% | 1180 |
| PTEN@2004-01-02 | PTEN | 0.137% | 5.9% | 1619 |
| BTE@2006-03-27 | BTE | -0.133% | -5.7% | 198 |
| RIG@2004-01-02 | RIG | 0.123% | 5.3% | 1185 |
| TRGP@2010-12-07 | TRGP | -0.114% | -4.9% | 940 |
| MRO@2004-01-02 | MRO | -0.113% | -4.8% | 1501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-26 | TEX@2004-01-02 | TEX | 0.02149 | 29.2% | 0.6275% | 2.7% |  |
| 2020-03-09 | HAL@2004-01-02 | HAL | 0.01168 | -37.6% | -0.4396% | -1.9% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.00879 | -45.8% | -0.4028% | -1.7% |  |
| 2012-11-06 | CDE@2004-01-02 | CDE | -0.01875 | -20.6% | 0.3871% | 1.7% |  |
| 2020-04-06 | KBH@2004-01-02 | KBH | -0.01824 | 19.4% | -0.3539% | -1.5% |  |
| 2016-05-26 | TDW@2004-01-02 | TDW | 0.00929 | -36.2% | -0.3362% | -1.4% |  |
| 2015-02-02 | CRK@2004-01-02 | CRK | 0.01329 | 25.2% | 0.3355% | 1.4% |  |
| 2020-03-09 | PTEN@2004-01-02 | PTEN | -0.00746 | -44.7% | 0.3330% | 1.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00359 | 92.6% | -0.3323% | -1.4% |  |
| 2020-03-09 | GLNG@2004-01-02 | GLNG | -0.01546 | -21.5% | 0.3323% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.00

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 2.33% against 2.32%).
- Against the market: long side 0.71% a year (Sharpe 0.18), short side 1.62% (Sharpe 0.41; positive = its names lagged the market); long share 30%. Raw: long 8.59%, short -6.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.03% | -0.03 | 0.19 |
| mid | 52% | 1.22% | 0.81 | 0.28 |
| high | 49% | 1.13% | 0.61 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOC@2004-01-02 | HFC | -0.232% | -10.0% | 1764 |
| WNR@2006-01-19 |  | 0.225% | 9.7% | 1176 |
| CDE@2004-01-02 | CDE | -0.167% | -7.2% | 1949 |
| EGO@2004-01-02 | EGO | -0.164% | -7.1% | 1176 |
| EXK@2007-01-29 | EXK | 0.157% | 6.7% | 375 |
| PTEN@2004-01-02 | PTEN | 0.146% | 6.3% | 1579 |
| SSRI@2004-01-02 | SSRM | -0.137% | -5.9% | 2282 |
| UAUA@2006-02-02 | UAL | 0.122% | 5.2% | 1933 |
| ABX@2004-01-02 | GOLD | -0.109% | -4.7% | 2503 |
| MTG@2004-01-02 | MTG | -0.106% | -4.5% | 1592 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-26 | TEX@2004-01-02 | TEX | 0.01740 | 29.2% | 0.5080% | 2.2% |  |
| 2020-03-09 | HAL@2004-01-02 | HAL | 0.01156 | -37.6% | -0.4353% | -1.9% |  |
| 2020-03-09 | PTEN@2004-01-02 | PTEN | -0.00949 | -44.7% | 0.4239% | 1.8% |  |
| 2020-03-24 | KBH@2004-01-02 | KBH | 0.01038 | 37.6% | 0.3905% | 1.7% |  |
| 2020-03-09 | PXD@2004-01-02 | PXD | 0.01019 | -36.9% | -0.3763% | -1.6% |  |
| 2012-11-06 | CDE@2004-01-02 | CDE | -0.01817 | -20.6% | 0.3752% | 1.6% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.00808 | -45.8% | -0.3706% | -1.6% |  |
| 2014-09-16 | GRT@2004-01-02 | GRT | 0.01125 | 29.8% | 0.3357% | 1.4% |  |
| 2012-07-26 | PHM@2004-01-02 | PHM | 0.01805 | 18.4% | 0.3314% | 1.4% |  |
| 2020-03-09 | PE@2014-05-23 | PE | -0.00849 | -39.0% | 0.3311% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.72 | 0.34 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **78,514**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
