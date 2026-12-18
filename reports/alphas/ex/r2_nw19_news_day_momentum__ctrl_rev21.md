# r2_nw19_news_day_momentum__ctrl_rev21

Control: minus z of the sum of the industry-adjusted return over t-21 .. t-1 within size half (1-month reversal on the main's names).

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.89 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 84% / 16% / -1% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.28 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.34 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 1.60% |
| daily turnover | 14.6% |
| cost-model cost a year | 4.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.17% / 1.53% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.83 | 0.57 |
| residual Sharpe after momentum and reversal | 0.52 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.61 |
| rank IC x 100 | 0.05 | 0.10 |
| IC t-stat | 0.28 | 0.51 |
| P&L t-stat, gross, unsmoothed | 2.34 | 1.87 |
| Sharpe, gross, best-net half-life | 0.83 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.22 |
| best-net half-life | 2 | 2 |
| style R² | 0.43 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.83 | **0.52** | -0.20 | 0.87 | 0.51 |
| unsmoothed (h0) | 0.83 | 0.52 | -0.20 | 0.87 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.33 | 0.01 | -0.09 | 0.04 | 0.22 | -0.22 | -0.49 | -0.02 | -0.30 | 0.15 | 0.26 | 0.15 | 0.18 | -0.03 | 0.43 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.83 | -0.18% | 3.83% | 30.4% |
| 2 | 0.36 | 0.83 | 1.60% | 1.84% | 14.6% |
| 5 | 0.33 | 0.70 | 1.47% | 1.35% | 10.7% |
| 10 | 0.17 | 0.47 | 0.78% | 1.08% | 8.6% |
| 20 | -0.10 | 0.13 | -0.49% | 0.86% | 6.8% |
| 40 | -0.40 | -0.21 | -1.99% | 0.71% | 5.6% |
| 60 | -0.54 | -0.37 | -2.76% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.03 | 0.04 | 0.04 | 0.02 | -0.04 | -0.09 | -0.09 | -0.09 | -0.14 | -0.12 | -0.24 | -0.24 | -0.29 | -0.27 | -0.28 | -0.30 | -0.36 | -0.43 | -0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 2.47 | 0.90 | 2.47 | 0.90 | 2.29 | 1.50 |
| 2013 | 0.15 | 0.03 | -1.58 | 0.03 | -1.58 | -0.16 | -0.97 |
| 2014 | -0.21 | -0.56 | -1.64 | -0.56 | -1.64 | -0.64 | -1.18 |
| 2015 | -0.71 | 0.06 | -0.92 | 0.06 | -0.92 | 0.12 | -0.38 |
| 2016 | 0.55 | 1.47 | 0.41 | 1.47 | 0.41 | 1.64 | 1.09 |
| 2017 | 0.39 | 1.02 | -0.37 | 1.02 | -0.37 | 0.87 | 0.16 |
| 2018 | -0.41 | 0.63 | -0.71 | 0.63 | -0.71 | 0.30 | -0.38 |
| 2019 | 0.26 | 1.14 | 0.07 | 1.14 | 0.07 | 1.51 | 0.95 |
| 2020 | 0.22 | 1.75 | 1.29 | 1.75 | 1.29 | 1.45 | 1.19 |
| 2021 | -0.11 | 0.43 | -0.25 | 0.43 | -0.25 | 0.90 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.83

- Top 1% of name-days: 84% of the gross P&L (16% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 4.02% against 3.90%).
- Against the market: long side 2.29% a year (Sharpe 0.65), short side 1.62% (Sharpe 0.53; positive = its names lagged the market); long share 59%. Raw: long 10.15%, short -6.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.49% | 0.43 | 0.15 |
| mid | 39% | 1.51% | 0.82 | 0.33 |
| high | 49% | 1.91% | 0.58 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.108% | -2.8% | 2285 |
| AMC@2013-12-18 | AMC | -0.093% | -2.4% | 1491 |
| PTCT@2013-06-20 | PTCT | 0.092% | 2.4% | 1820 |
| MGNX@2013-10-10 | MGNX | 0.082% | 2.1% | 1351 |
| TGI@2004-01-02 | TGI | 0.075% | 1.9% | 2260 |
| MNK@2013-07-01 | MNK | -0.067% | -1.7% | 1302 |
| UAUA@2006-02-02 | UAL | 0.062% | 1.6% | 2517 |
| ARRY@2004-01-02 |  | -0.062% | -1.6% | 970 |
| ICPT@2012-10-11 | ICPT | -0.062% | -1.6% | 2014 |
| GLNG@2004-01-02 | GLNG | 0.059% | 1.5% | 1769 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00266 | 281.1% | -0.7479% | -1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00304 | 193.5% | -0.5882% | -1.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00395 | 130.4% | 0.5150% | 1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00509 | 95.2% | -0.4849% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00258 | 170.8% | 0.4412% | 1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00289 | 140.1% | 0.4043% | 1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00131 | 295.4% | -0.3872% | -1.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00497 | 74.6% | 0.3708% | 1.0% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00455 | 74.1% | -0.3372% | -0.9% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00378 | 88.3% | 0.3340% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.43 | -0.00 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **70,492**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
