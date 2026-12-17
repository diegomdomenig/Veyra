# r2_ps6_rev_ex_jump__t4

PS6 main with jump threshold |z| > 4.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.63 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.29 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.20 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.50 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 13.3% |
| cost-model cost a year | 4.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.18% / 0.85% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.74 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.89 | 0.74 |
| residual Sharpe after momentum and reversal | 0.63 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.76 |
| rank IC x 100 | 0.04 | 0.16 |
| IC t-stat | 0.29 | 0.85 |
| P&L t-stat, gross, unsmoothed | 2.20 | 1.89 |
| Sharpe, gross, best-net half-life | 0.57 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.04 |
| best-net half-life | 20 | 20 |
| style R² | 0.54 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.89 | **0.63** | 0.02 | 0.82 | 0.94 |
| unsmoothed (h0) | 0.89 | 0.63 | 0.02 | 0.82 | 0.94 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.34 | 0.02 | -0.12 | 0.06 | 0.21 | -0.43 | -0.48 | -0.16 | -0.29 | 0.19 | 0.30 | 0.22 | 0.08 | -0.11 | 0.54 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.50 | 0.89 | -4.78% | 7.38% | 58.6% |
| 2 | -0.53 | 0.83 | -1.72% | 4.16% | 33.0% |
| 5 | -0.19 | 0.79 | -0.63% | 2.99% | 23.7% |
| 10 | 0.01 | 0.75 | 0.03% | 2.26% | 17.9% |
| 20 | 0.02 | 0.57 | 0.08% | 1.68% | 13.3% |
| 40 | -0.08 | 0.32 | -0.31% | 1.26% | 10.0% |
| 60 | -0.16 | 0.18 | -0.62% | 1.09% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.08 | 0.04 | -0.02 | -0.07 | -0.07 | -0.05 | 0.01 | 0.05 | 0.12 | 0.07 | 0.03 | -0.03 | -0.07 | -0.06 | -0.03 | -0.10 | -0.12 | -0.12 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 2.13 | -2.88 | 2.13 | -2.88 | 2.03 | 1.18 |
| 2013 | 0.45 | 3.28 | -2.44 | 3.28 | -2.44 | 0.56 | -0.53 |
| 2014 | -0.22 | -0.43 | -4.21 | -0.43 | -4.21 | -0.88 | -1.54 |
| 2015 | -0.22 | 0.39 | -3.02 | 0.39 | -3.02 | -0.99 | -1.57 |
| 2016 | -0.51 | -0.67 | -4.18 | -0.67 | -4.18 | 1.25 | 0.46 |
| 2017 | 0.45 | 1.54 | -2.71 | 1.54 | -2.71 | 1.28 | 0.37 |
| 2018 | 0.07 | 0.63 | -3.29 | 0.63 | -3.29 | -0.04 | -0.83 |
| 2019 | -0.44 | -0.28 | -3.87 | -0.28 | -3.87 | 2.20 | 1.44 |
| 2020 | 0.54 | 2.13 | 1.08 | 2.13 | 1.08 | 0.59 | 0.34 |
| 2021 | 0.18 | 0.76 | -1.23 | 0.76 | -1.23 | 1.10 | 0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.89

- Top 1% of name-days: 65% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 2.84% against 2.85%).
- Against the market: long side 1.48% a year (Sharpe 0.87), short side 1.38% (Sharpe 0.86; positive = its names lagged the market); long share 52%. Raw: long 9.33%, short -6.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.62% | 0.49 | 0.34 |
| mid | 38% | 1.09% | 0.85 | 0.34 |
| high | 40% | 1.14% | 0.87 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.038% | -1.3% | 2013 |
| GME@2004-01-02 | GME | -0.037% | -1.3% | 2285 |
| TLRY@2018-07-19 | TLRY | -0.035% | -1.2% | 588 |
| MGNX@2013-10-10 | MGNX | 0.031% | 1.1% | 1742 |
| BWS@2004-01-02 | CAL | 0.031% | 1.1% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.030% | 1.1% | 1491 |
| NAHC@2005-04-21 | HOLI | 0.029% | 1.0% | 2390 |
| CWEI@2004-01-02 |  | -0.026% | -0.9% | 1338 |
| LRN@2007-12-13 | LRN | -0.026% | -0.9% | 2517 |
| PLNT@2015-08-06 | PLNT | 0.024% | 0.9% | 1342 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00081 | 281.1% | -0.2264% | -0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00145 | 121.7% | -0.1769% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00161 | 99.8% | -0.1605% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00091 | 171.6% | 0.1561% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00152 | 95.2% | -0.1444% | -0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00064 | 199.7% | -0.1278% | -0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00091 | 140.1% | 0.1273% | 0.4% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00053 | 229.0% | -0.1207% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00078 | 145.0% | 0.1132% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00094 | 119.6% | 0.1119% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.02 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **2,242**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
