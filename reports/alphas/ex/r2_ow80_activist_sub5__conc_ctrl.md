# r2_ow80_activist_sub5__conc_ctrl

Control for OW80: the same positions (1% <= Own < 5%, w >= 2%, shares not reduced, value Own (1 + 1{shares up >= 20%})) of 13F filers with 10-60 share positions that are not in A(t) with at least 1 subject (any 13D intent).

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 127% / 12% / 33% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.45 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 69% |
| event IC (scored names only), mean / t-stat | -0.0011 / -1.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.76 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.65 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.61 | 0.65 |
| residual Sharpe after momentum and reversal | 0.46 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.66 |
| rank IC x 100 | 0.03 | -0.10 |
| IC t-stat | 0.45 | -1.43 |
| P&L t-stat, gross, unsmoothed | 1.76 | 1.89 |
| Sharpe, gross, best-net half-life | 0.56 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.27 |
| best-net half-life | 40 | 40 |
| style R² | 0.28 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.61 | **0.46** | 0.04 | 0.05 | 0.04 |
| unsmoothed (h0) | 0.61 | 0.46 | 0.04 | 0.04 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.02 | 0.10 | 0.09 | -0.13 | 0.36 | 0.12 | -0.20 | 0.15 | 0.03 | -0.24 | -0.08 | -0.16 | 0.04 | 0.26 | 0.28 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.61 | 0.11% | 0.41% | 3.3% |
| 2 | 0.12 | 0.61 | 0.15% | 0.38% | 3.0% |
| 5 | 0.11 | 0.57 | 0.14% | 0.35% | 2.8% |
| 10 | 0.10 | 0.55 | 0.14% | 0.33% | 2.6% |
| 20 | 0.14 | 0.56 | 0.18% | 0.31% | 2.5% |
| 40 | 0.17 | 0.56 | 0.24% | 0.29% | 2.3% |
| 60 | 0.16 | 0.54 | 0.22% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.04 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.02 | 0.03 | 0.03 | 0.03 | 0.02 | 0.02 | 0.01 | 0.01 | 0.01 | 0.00 | 0.01 | 0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 1.07 | 0.47 | 0.99 | 0.34 | 1.65 | 1.16 |
| 2013 | -0.37 | 0.34 | -0.24 | 0.53 | -0.10 | 0.56 | 0.08 |
| 2014 | 0.03 | -0.24 | -0.83 | -0.24 | -0.87 | -0.54 | -1.00 |
| 2015 | 0.06 | -0.31 | -0.92 | -0.40 | -1.03 | -1.05 | -1.55 |
| 2016 | 0.01 | 0.06 | -0.48 | -0.02 | -0.59 | -0.44 | -0.85 |
| 2017 | -0.02 | 0.45 | -0.12 | 0.33 | -0.26 | 1.17 | 0.71 |
| 2018 | -0.22 | -0.03 | -0.57 | -0.01 | -0.58 | 0.52 | 0.08 |
| 2019 | 0.39 | 3.48 | 2.97 | 3.50 | 2.96 | 3.10 | 2.67 |
| 2020 | 0.06 | 0.64 | 0.31 | 0.67 | 0.32 | 0.62 | 0.36 |
| 2021 | 0.29 | 0.56 | 0.11 | 0.58 | 0.09 | 0.32 | -0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.61

- Top 1% of name-days: 127% of the gross P&L (12% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 0.79% against 0.78%).
- Against the market: long side 0.80% a year (Sharpe 0.74), short side 0.02% (Sharpe 0.03; positive = its names lagged the market); long share 98%. Raw: long 8.64%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -46% | -0.36% | -0.33 | 0.33 |
| mid | 77% | 0.60% | 0.77 | 0.34 |
| high | 69% | 0.54% | 0.72 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | 0.040% | 5.1% | 926 |
| TDG@2006-03-15 | TDG | 0.036% | 4.6% | 2517 |
| Z@2011-07-20 | Z | 0.035% | 4.5% | 2391 |
| WHR@2004-01-02 | WHR | 0.031% | 4.0% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.030% | -3.9% | 2517 |
| HCA@2011-03-10 | HCA | 0.029% | 3.7% | 2476 |
| CLF@2004-01-02 | CLF | 0.029% | 3.7% | 2223 |
| STMP@2004-01-02 |  | 0.028% | 3.6% | 2475 |
| THC@2004-01-02 | THC | 0.028% | 3.6% | 2472 |
| TWLO@2016-06-23 | TWLO | 0.028% | 3.6% | 1133 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00059 | 295.4% | -0.1732% | -2.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00118 | 120.1% | 0.1421% | 1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00064 | 199.7% | -0.1287% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00054 | 230.9% | -0.1255% | -1.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00044 | 281.1% | -0.1227% | -1.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00123 | 99.8% | 0.1226% | 1.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00108 | 110.5% | 0.1198% | 1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00088 | 130.0% | 0.1146% | 1.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00108 | 106.0% | 0.1145% | 1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00059 | 193.5% | -0.1138% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.61

- Top 1% of name-days: 138% of the gross P&L (12% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 0.78% against 0.77%).
- Against the market: long side 0.80% a year (Sharpe 0.74), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 99%. Raw: long 8.64%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -46% | -0.36% | -0.32 | 0.33 |
| mid | 80% | 0.62% | 0.79 | 0.34 |
| high | 66% | 0.51% | 0.69 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | 0.039% | 5.1% | 926 |
| TDG@2006-03-15 | TDG | 0.035% | 4.5% | 2517 |
| Z@2011-07-20 | Z | 0.035% | 4.5% | 2391 |
| THC@2004-01-02 | THC | 0.030% | 3.9% | 2472 |
| SGMS@2004-01-02 | SGMS | -0.030% | -3.9% | 2517 |
| WHR@2004-01-02 | WHR | 0.029% | 3.8% | 2517 |
| HCA@2011-03-10 | HCA | 0.029% | 3.8% | 2476 |
| CWH@2016-10-07 | CWH | 0.029% | 3.7% | 1070 |
| ENPH@2012-03-30 | ENPH | 0.028% | 3.7% | 989 |
| TWLO@2016-06-23 | TWLO | 0.028% | 3.6% | 1133 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00056 | 295.4% | -0.1661% | -2.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00111 | 120.1% | 0.1331% | 1.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00065 | 199.7% | -0.1297% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00054 | 230.9% | -0.1256% | -1.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00044 | 281.1% | -0.1231% | -1.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00122 | 99.8% | 0.1218% | 1.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00108 | 110.5% | 0.1192% | 1.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00107 | 106.0% | 0.1139% | 1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00087 | 130.0% | 0.1136% | 1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00059 | 193.5% | -0.1134% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.10 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **71,731**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
