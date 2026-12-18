# r2_pa26_sparse_basket_coint__d5_1530_k3

__d5_1530 with at most 3 names in the basket.

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.56** |
| Sharpe, gross, unsmoothed | 1.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.45 / 1.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.64 / 1.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 11% / 4% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.38 |
| IC t-stat (Newey-West, 10 lags) | 3.39 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 3.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.00 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.69 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -1.34 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 14.0% |
| cost-model cost a year | 4.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.14% / 1.04% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.56 | 1.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.56 | 1.41 |
| residual Sharpe after momentum and reversal | 1.45 | 1.37 |
| Sharpe, gross, returns clipped at ±30% | 1.64 | 1.49 |
| rank IC x 100 | 0.36 | 0.35 |
| IC t-stat | 3.39 | 3.15 |
| P&L t-stat, gross, unsmoothed | 4.00 | 3.80 |
| Sharpe, gross, best-net half-life | 1.07 | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.19 |
| best-net half-life | 20 | 20 |
| style R² | 0.50 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.56 | **1.45** | 0.01 | 0.49 | 0.55 |
| unsmoothed (h0) | 1.56 | 1.45 | 0.01 | 0.49 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.33 | -0.01 | -0.11 | 0.08 | 0.22 | -0.40 | -0.47 | -0.08 | -0.34 | 0.17 | 0.24 | 0.15 | 0.16 | -0.06 | 0.50 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.69 | 1.56 | -4.12% | 7.67% | 60.9% |
| 2 | -0.60 | 1.38 | -1.40% | 4.35% | 34.5% |
| 5 | -0.21 | 1.39 | -0.45% | 3.20% | 25.4% |
| 10 | -0.14 | 1.19 | -0.29% | 2.51% | 19.9% |
| 20 | 0.09 | 1.07 | 0.18% | 1.77% | 14.0% |
| 40 | -0.03 | 0.65 | -0.07% | 1.25% | 9.9% |
| 60 | 0.02 | 0.58 | 0.04% | 1.04% | 8.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | -0.03 | -0.01 | 0.02 | -0.04 | -0.02 | -0.04 | -0.01 | -0.02 | 0.02 | 0.02 | 0.02 | -0.03 | -0.02 | -0.03 | -0.04 | 0.00 | -0.10 | -0.16 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 3.63 | -2.67 | 3.63 | -2.67 | 3.15 | 1.95 |
| 2013 | 0.36 | 2.40 | -5.63 | 2.40 | -5.63 | 0.74 | -0.91 |
| 2014 | 0.52 | 2.41 | -3.38 | 2.41 | -3.38 | 1.02 | -0.42 |
| 2015 | 0.45 | 1.56 | -4.16 | 1.56 | -4.16 | -0.53 | -1.77 |
| 2016 | 0.14 | 1.47 | -3.60 | 1.47 | -3.60 | 1.12 | -0.17 |
| 2017 | 0.59 | 2.64 | -4.63 | 2.64 | -4.63 | 1.01 | -0.38 |
| 2018 | 0.30 | 2.67 | -3.15 | 2.67 | -3.15 | -0.55 | -1.87 |
| 2019 | -0.02 | 0.52 | -5.07 | 0.52 | -5.07 | 0.38 | -0.81 |
| 2020 | 0.66 | 2.03 | 0.72 | 2.03 | 0.72 | 1.80 | 1.30 |
| 2021 | 0.06 | 1.31 | -1.61 | 1.31 | -1.61 | 1.93 | 1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.56

- Top 1% of name-days: 47% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.64 (return a year 3.70% against 3.80%).
- Against the market: long side 2.15% a year (Sharpe 1.45), short side 1.65% (Sharpe 1.38; positive = its names lagged the market); long share 57%. Raw: long 10.03%, short -6.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 1.61% | 1.47 | 0.30 |
| mid | 28% | 1.07% | 0.99 | 0.34 |
| high | 29% | 1.12% | 1.19 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.061% | 1.6% | 1134 |
| GIII@2004-01-02 | GIII | 0.042% | 1.1% | 2223 |
| WYNw@2006-07-19 | TNL | 0.039% | 1.0% | 2155 |
| CLF@2004-01-02 | CLF | -0.035% | -0.9% | 1662 |
| ARWR@2004-09-03 | ARWR | -0.032% | -0.8% | 1005 |
| PDC@2004-01-05 | PES | 0.032% | 0.8% | 815 |
| CWEI@2004-01-02 |  | -0.031% | -0.8% | 685 |
| CSTM@2013-05-23 | CSTM | 0.030% | 0.8% | 1425 |
| DENN@2005-05-10 | DENN | 0.029% | 0.8% | 1616 |
| HOLI@2008-08-01 | HOLI | 0.029% | 0.8% | 1888 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00142 | 230.9% | 0.3270% | 0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00132 | 146.0% | 0.1929% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00145 | 124.5% | 0.1799% | 0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00157 | 99.8% | 0.1568% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00124 | 119.6% | 0.1480% | 0.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00140 | 103.9% | -0.1454% | -0.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00126 | 106.0% | 0.1330% | 0.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00132 | 95.9% | 0.1264% | 0.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00109 | 112.4% | -0.1226% | -0.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00128 | 95.2% | -0.1216% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.13 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **60,944**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
