# r2_nw1_nonews_reversal__1530

[1530] minus today's industry-adjusted close(t-1)->15:30 move over sigma63, where no article at all is known by 15:30 of t (published since 15:30 of t-1).

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.52 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.96 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 14% / 2% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 1.32 |
| IC t-stat (Newey-West, 10 lags) | 3.24 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0056 / 3.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.83 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -1.90 |
| annual return, net of 5 bps | -1.02% |
| daily turnover | 25.7% |
| cost-model cost a year | 9.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.41% / 1.07% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.62 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.61 | 0.27 |
| residual Sharpe after momentum and reversal | 0.52 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.64 |
| rank IC x 100 | 0.51 | 0.57 |
| IC t-stat | 3.24 | 3.00 |
| P&L t-stat, gross, unsmoothed | 1.65 | 0.85 |
| Sharpe, gross, best-net half-life | 0.67 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.23 |
| best-net half-life | 20 | 40 |
| style R² | 0.65 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.93 | **0.52** | -0.01 | 0.80 | 0.65 |
| unsmoothed (h0) | 0.61 | 0.39 | 0.05 | 0.24 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.36 | 0.10 | -0.12 | 0.08 | 0.22 | -0.28 | -0.69 | -0.06 | -0.30 | 0.17 | 0.26 | 0.16 | 0.17 | -0.02 | 0.65 | -1.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.02 | 0.61 | -16.90% | 18.72% | 148.5% |
| 2 | -1.77 | 0.93 | -6.40% | 9.50% | 75.4% |
| 5 | -0.83 | 0.93 | -3.05% | 6.23% | 49.5% |
| 10 | -0.43 | 0.87 | -1.56% | 4.48% | 35.6% |
| 20 | -0.28 | 0.67 | -1.02% | 3.23% | 25.7% |
| 40 | -0.30 | 0.41 | -1.09% | 2.38% | 18.9% |
| 60 | -0.35 | 0.25 | -1.33% | 2.02% | 16.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | -0.05 | -0.06 | 0.11 | -0.18 | -0.14 | -0.03 | -0.00 | -0.02 | -0.21 | -0.07 | 0.06 | 0.09 | 0.15 | -0.13 | -0.11 | 0.02 | 0.04 | -0.03 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 1.96 | -1.57 | 0.02 | -10.03 | 2.22 | 0.64 |
| 2013 | 0.42 | 1.80 | -2.20 | 0.96 | -10.12 | 0.84 | -1.01 |
| 2014 | 0.45 | -0.39 | -2.54 | -0.17 | -7.62 | -0.71 | -1.71 |
| 2015 | 0.90 | 0.98 | -1.17 | 0.95 | -5.62 | -0.12 | -1.13 |
| 2016 | 1.37 | 1.37 | -0.83 | 2.43 | -3.34 | 1.40 | 0.18 |
| 2017 | 0.80 | 1.36 | -1.78 | 1.37 | -7.63 | 0.85 | -0.66 |
| 2018 | 0.11 | 1.62 | -1.44 | 1.02 | -7.71 | 0.22 | -1.16 |
| 2019 | 0.14 | 0.19 | -2.31 | -0.32 | -7.86 | 1.19 | -0.23 |
| 2020 | 0.38 | 1.49 | 0.66 | 0.30 | -2.48 | 1.09 | 0.61 |
| 2021 | 0.57 | 0.67 | -0.66 | 0.54 | -3.94 | 0.75 | -0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.93

- Top 1% of name-days: 45% of the gross P&L (14% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 3.47% against 3.43%).
- Against the market: long side 1.85% a year (Sharpe 0.94), short side 1.59% (Sharpe 0.84; positive = its names lagged the market); long share 54%. Raw: long 9.72%, short -6.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 1.44% | 0.95 | 0.35 |
| mid | 32% | 1.09% | 0.72 | 0.35 |
| high | 26% | 0.89% | 0.67 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.038% | -1.1% | 2014 |
| INSM@2004-01-02 | INSM | 0.037% | 1.1% | 2055 |
| MGNX@2013-10-10 | MGNX | 0.036% | 1.1% | 1742 |
| MBI@2004-01-02 | MBI | -0.035% | -1.0% | 2517 |
| BZH@2004-01-02 | BZH | 0.034% | 1.0% | 2307 |
| ALLK@2018-07-19 | ALLK | 0.032% | 0.9% | 610 |
| ARNA@2004-01-02 | ARNA | 0.030% | 0.9% | 1614 |
| HOLI@2008-08-01 | HOLI | 0.029% | 0.8% | 2390 |
| UNFI@2004-01-02 | UNFI | -0.027% | -0.8% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.027% | -0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00315 | 110.5% | 0.3476% | 1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00110 | 281.1% | -0.3087% | -0.9% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00297 | -58.4% | -0.1734% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00129 | 130.4% | 0.1679% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00137 | 119.6% | 0.1640% | 0.5% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | 0.00392 | 41.2% | 0.1614% | 0.5% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00300 | 53.7% | 0.1611% | 0.5% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00200 | 80.4% | 0.1611% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00162 | 95.1% | -0.1543% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00100 | 145.0% | 0.1450% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.61

- Top 1% of name-days: -41% of the gross P&L (14% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 2.16% against 2.07%).
- Against the market: long side 0.88% a year (Sharpe 0.49), short side 1.18% (Sharpe 0.60; positive = its names lagged the market); long share 43%. Raw: long 8.77%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 115% | 2.37% | 1.55 | 0.36 |
| mid | 4% | 0.09% | 0.06 | 0.35 |
| high | -19% | -0.40% | -0.33 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TCB@2004-01-02 |  | 0.044% | 2.1% | 2191 |
| SCHN@2004-01-02 | SCHN | 0.041% | 2.0% | 2320 |
| MBI@2004-01-02 | MBI | -0.040% | -2.0% | 2230 |
| BAS@2005-12-09 | BAS | -0.039% | -1.9% | 1243 |
| PRTA@2012-12-21 | PRTA | 0.037% | 1.8% | 1710 |
| ASPS@2009-08-10 | ASPS | -0.036% | -1.7% | 2068 |
| ANK@2004-01-02 | ATNI | 0.034% | 1.6% | 2199 |
| WRLD@2004-01-02 | WRLD | -0.034% | -1.6% | 2304 |
| EXTN@2015-11-04 | EXTN | -0.033% | -1.6% | 734 |
| VSTO@2015-02-10 | VSTO | -0.033% | -1.6% | 1300 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00183 | 171.6% | -0.3137% | -1.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00280 | 92.6% | 0.2590% | 1.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00240 | 108.0% | 0.2590% | 1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00195 | 130.0% | -0.2540% | -1.2% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00450 | 55.7% | -0.2506% | -1.2% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00279 | 72.4% | -0.2020% | -1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00069 | 281.1% | -0.1954% | -0.9% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00308 | 62.9% | 0.1937% | 0.9% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00347 | 53.7% | 0.1862% | 0.9% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00225 | 79.9% | 0.1799% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.82 | 0.18 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **15,094**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
