# r2_sh79_flow_in_constrained_names__a10_ctrl

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; Control: the plain -M_10(a) (no weight) on the names with a CI: the book the weight must beat (SH26's __a10_ctrl on the same sample).

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.39 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 11% / -0% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.39 |
| IC t-stat (Newey-West, 10 lags) | -1.11 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -1.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.56 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -1.19 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 6.4% |
| cost-model cost a year | 2.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / -0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.43 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.43 |
| residual Sharpe after momentum and reversal | 0.39 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.58 |
| rank IC x 100 | -0.06 | -0.05 |
| IC t-stat | -1.11 | -0.89 |
| P&L t-stat, gross, unsmoothed | 1.51 | 1.33 |
| Sharpe, gross, best-net half-life | 0.39 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.39** | 0.01 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.50 | 0.39 | 0.01 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.20 | -0.04 | 0.02 | -0.00 | 0.00 | 0.01 | -0.13 | -0.08 | 0.17 | -0.02 | -0.03 | -0.02 | -0.02 | 0.01 | 0.11 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.56 | 0.50 | -2.73% | 3.01% | 23.9% |
| 2 | -1.62 | 0.34 | -1.75% | 1.87% | 14.8% |
| 5 | -1.16 | 0.36 | -1.30% | 1.45% | 11.5% |
| 10 | -0.87 | 0.36 | -1.01% | 1.18% | 9.4% |
| 20 | -0.64 | 0.35 | -0.80% | 0.99% | 7.8% |
| 40 | -0.47 | 0.34 | -0.64% | 0.86% | 6.8% |
| 60 | -0.32 | 0.39 | -0.48% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.07 | -0.08 | -0.07 | -0.05 | -0.03 | -0.01 | -0.01 | -0.00 | 0.01 | 0.02 | 0.00 | 0.01 | 0.02 | 0.03 | 0.04 | 0.04 | 0.05 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.33 | 0.80 | -3.14 | 0.80 | -3.14 | 0.97 | 0.09 |
| 2013 | 0.28 | 1.29 | -3.27 | 1.29 | -3.27 | 0.64 | -0.35 |
| 2014 | 0.57 | 3.07 | -0.36 | 3.07 | -0.36 | 0.49 | -0.06 |
| 2015 | 0.15 | 1.12 | -2.26 | 1.12 | -2.26 | -1.39 | -2.22 |
| 2016 | -0.27 | -0.11 | -3.31 | -0.11 | -3.31 | 0.61 | -0.24 |
| 2017 | 0.08 | 1.74 | -1.90 | 1.74 | -1.90 | 0.57 | -0.28 |
| 2018 | -0.39 | -0.11 | -3.28 | -0.11 | -3.28 | 1.03 | 0.22 |
| 2019 | -0.37 | -1.85 | -4.78 | -1.85 | -4.78 | 0.04 | -0.73 |
| 2020 | -0.14 | 0.28 | -1.72 | 0.28 | -1.72 | -0.29 | -0.80 |
| 2021 | -0.23 | -0.21 | -2.67 | -0.21 | -2.67 | 1.44 | 0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: 62% of the gross P&L (11% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 0.70% against 0.53%).
- Against the market: long side 0.73% a year (Sharpe 1.15), short side -0.20% (Sharpe -0.30; positive = its names lagged the market); long share 138%. Raw: long 8.61%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.04% | 0.06 | 0.33 |
| mid | 54% | 0.29% | 0.41 | 0.33 |
| high | 38% | 0.20% | 0.35 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.038% | -7.1% | 1574 |
| HP@2004-01-02 | HP | 0.035% | 6.6% | 2517 |
| GME@2004-01-02 | GME | 0.029% | 5.5% | 2252 |
| YELL@2004-01-02 | YRCW | -0.027% | -5.1% | 1386 |
| CTMX@2015-10-08 | CTMX | -0.027% | -5.0% | 946 |
| IIVI@2004-01-02 | IIVI | 0.026% | 5.0% | 2517 |
| AERI@2013-10-25 | AERI | 0.026% | 5.0% | 1723 |
| SNTA@2007-02-06 | MDGL | -0.026% | -4.9% | 1319 |
| MGNX@2013-10-10 | MGNX | -0.026% | -4.9% | 1742 |
| AGIO@2013-07-24 | AGIO | 0.026% | 4.8% | 1868 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00111 | 230.9% | -0.2564% | -4.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00088 | 281.1% | -0.2485% | -4.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00098 | 193.5% | -0.1903% | -3.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00130 | 146.0% | -0.1899% | -3.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00106 | 119.6% | -0.1272% | -2.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00112 | 112.2% | -0.1261% | -2.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00100 | 114.4% | 0.1145% | 2.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00109 | 101.1% | 0.1104% | 2.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00104 | 95.2% | -0.0994% | -1.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00110 | 87.3% | 0.0964% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.00 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **81,643**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
