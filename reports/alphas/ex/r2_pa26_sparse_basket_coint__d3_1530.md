# r2_pa26_sparse_basket_coint__d3_1530

__d5_1530 over 3 sessions (2 full sessions and the partial day).

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.54** |
| Sharpe, gross, unsmoothed | 1.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.35 / 1.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.67 / 1.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.68 |
| IC t-stat (Newey-West, 10 lags) | 3.87 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 3.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.00 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.76 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -1.91 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 17.8% |
| cost-model cost a year | 6.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / 0.99% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.54 | 1.31 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.54 | 1.31 |
| residual Sharpe after momentum and reversal | 1.35 | 1.16 |
| Sharpe, gross, returns clipped at ±30% | 1.67 | 1.43 |
| rank IC x 100 | 0.43 | 0.40 |
| IC t-stat | 3.87 | 3.60 |
| P&L t-stat, gross, unsmoothed | 4.00 | 3.85 |
| Sharpe, gross, best-net half-life | 1.03 | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.53 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.54 | **1.35** | 0.01 | 0.41 | 0.43 |
| unsmoothed (h0) | 1.54 | 1.35 | 0.01 | 0.41 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.31 | -0.01 | -0.12 | 0.10 | 0.21 | -0.36 | -0.53 | -0.08 | -0.33 | 0.16 | 0.24 | 0.17 | 0.17 | -0.05 | 0.53 | -1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.76 | 1.54 | -6.45% | 9.80% | 77.8% |
| 2 | -1.00 | 1.49 | -2.44% | 5.82% | 46.2% |
| 5 | -0.46 | 1.45 | -1.06% | 4.16% | 33.0% |
| 10 | -0.30 | 1.25 | -0.67% | 3.17% | 25.2% |
| 20 | -0.13 | 1.03 | -0.28% | 2.25% | 17.8% |
| 40 | -0.22 | 0.61 | -0.49% | 1.60% | 12.7% |
| 60 | -0.17 | 0.51 | -0.39% | 1.33% | 10.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.10 | -0.02 | -0.08 | -0.06 | -0.02 | 0.10 | 0.01 | -0.13 | -0.09 | 0.02 | 0.10 | -0.03 | -0.05 | -0.02 | 0.01 | 0.01 | -0.02 | -0.03 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.70 | 4.56 | -4.08 | 4.56 | -4.08 | 2.66 | 1.12 |
| 2013 | 0.39 | 2.05 | -7.38 | 2.05 | -7.38 | 1.07 | -0.98 |
| 2014 | 0.49 | 1.43 | -5.85 | 1.43 | -5.85 | 0.77 | -0.71 |
| 2015 | 0.66 | 1.94 | -5.85 | 1.94 | -5.85 | 0.21 | -1.27 |
| 2016 | 0.36 | 2.63 | -4.17 | 2.63 | -4.17 | 1.92 | 0.40 |
| 2017 | 0.66 | 3.97 | -5.80 | 3.97 | -5.80 | 0.75 | -1.13 |
| 2018 | 0.53 | 3.09 | -4.24 | 3.09 | -4.24 | -0.10 | -1.70 |
| 2019 | 0.17 | 0.47 | -6.36 | 0.47 | -6.36 | 0.03 | -1.34 |
| 2020 | 0.75 | 1.96 | 0.22 | 1.96 | 0.22 | 1.49 | 0.92 |
| 2021 | -0.43 | -0.14 | -3.99 | -0.14 | -3.99 | 1.64 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.54

- Top 1% of name-days: 43% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.67 (return a year 3.65% against 3.60%).
- Against the market: long side 1.86% a year (Sharpe 1.30), short side 1.74% (Sharpe 1.51; positive = its names lagged the market); long share 52%. Raw: long 9.75%, short -6.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.67% | 1.67 | 0.30 |
| mid | 24% | 0.85% | 0.77 | 0.34 |
| high | 30% | 1.08% | 1.17 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SAH@2004-01-02 | SAH | 0.037% | 1.0% | 2307 |
| CSTM@2013-05-23 | CSTM | 0.037% | 1.0% | 1509 |
| BWS@2004-01-02 | CAL | 0.034% | 0.9% | 2179 |
| ARWR@2004-09-03 | ARWR | -0.032% | -0.9% | 1194 |
| HRTX@2014-01-23 | HRTX | 0.032% | 0.9% | 1551 |
| LCI@2004-01-02 | LCI | 0.032% | 0.9% | 1041 |
| LACO@2004-01-02 | GDEN | 0.032% | 0.9% | 582 |
| AVAN@2008-04-07 | CLDX | -0.031% | -0.9% | 879 |
| GIII@2004-01-02 | GIII | 0.031% | 0.8% | 2265 |
| MTRX@2004-01-02 | MTRX | 0.030% | 0.8% | 1824 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00082 | 281.1% | -0.2294% | -0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00119 | 146.0% | 0.1740% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00138 | 124.5% | 0.1716% | 0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00156 | 99.8% | 0.1561% | 0.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00125 | 106.0% | 0.1325% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00120 | 108.0% | 0.1292% | 0.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00131 | 96.0% | -0.1254% | -0.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00125 | 95.2% | -0.1191% | -0.3% |  |
| 2020-03-24 | LACO@2004-01-02 | GDEN | 0.00227 | 51.8% | 0.1175% | 0.3% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00151 | 76.6% | -0.1157% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.23 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **60,874**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
