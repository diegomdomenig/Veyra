# r2_fc10_cash_vs_accrual_growth__ctrl_cfo

Control, the cash part alone (the old cash-flow surprise shape): SUR(cfo_q / assets[1]); held 60 sessions from the 10-Q.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.77 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -68% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0055 |
| IC information ratio, annualised | 2.51 |
| IC t-stat (Newey-West, 10 lags) | 7.10 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0055 / 7.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.00 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 0.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.51 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.51 |
| residual Sharpe after momentum and reversal | 0.55 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.62 |
| rank IC x 100 | 0.55 | 0.56 |
| IC t-stat | 7.10 | 6.95 |
| P&L t-stat, gross, unsmoothed | 2.00 | 1.59 |
| Sharpe, gross, best-net half-life | 0.48 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | -0.14 |
| best-net half-life | 40 | 40 |
| style R² | 0.35 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.55** | 0.16 | -0.01 | 0.26 |
| unsmoothed (h0) | 0.66 | 0.55 | 0.16 | -0.01 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.14 | 0.02 | -0.00 | -0.02 | -0.11 | 0.51 | 0.02 | 0.15 | 0.11 | -0.16 | -0.19 | -0.04 | -0.12 | 0.28 | 0.35 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 0.66 | -0.35% | 1.02% | 8.1% |
| 2 | -0.27 | 0.45 | -0.38% | 0.75% | 6.0% |
| 5 | -0.22 | 0.40 | -0.31% | 0.63% | 5.0% |
| 10 | -0.10 | 0.41 | -0.14% | 0.47% | 3.7% |
| 20 | 0.01 | 0.47 | 0.01% | 0.42% | 3.3% |
| 40 | 0.07 | 0.48 | 0.10% | 0.38% | 3.0% |
| 60 | 0.04 | 0.43 | 0.06% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.55 | 0.44 | 0.39 | 0.39 | 0.38 | 0.37 | 0.36 | 0.37 | 0.37 | 0.38 | 0.38 | 0.36 | 0.37 | 0.38 | 0.36 | 0.38 | 0.37 | 0.36 | 0.36 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.98 | 1.85 | 0.91 | 1.85 | 0.91 | 2.62 | 2.13 |
| 2013 | 0.21 | -0.63 | -2.05 | -0.63 | -2.05 | 0.53 | -0.06 |
| 2014 | 0.59 | 1.77 | 0.59 | 1.77 | 0.59 | 0.56 | -0.02 |
| 2015 | 0.96 | 2.54 | 1.48 | 2.54 | 1.48 | 1.65 | 1.19 |
| 2016 | 0.65 | 0.38 | -0.67 | 0.38 | -0.67 | -0.26 | -0.72 |
| 2017 | 0.79 | 0.65 | -0.41 | 0.65 | -0.41 | 0.54 | 0.15 |
| 2018 | 0.71 | 2.16 | 1.06 | 2.16 | 1.06 | 1.46 | 0.98 |
| 2019 | -0.18 | -1.35 | -2.48 | -1.35 | -2.48 | -1.57 | -2.05 |
| 2020 | -0.13 | -1.63 | -2.15 | -1.63 | -2.15 | -1.43 | -1.72 |
| 2021 | 0.90 | 2.96 | 2.07 | 2.96 | 2.07 | 2.22 | 1.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: -68% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.05% against 0.92%).
- Against the market: long side 0.53% a year (Sharpe 0.50), short side 0.38% (Sharpe 0.36; positive = its names lagged the market); long share 58%. Raw: long 8.40%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.33% | 0.46 | 0.29 |
| mid | 16% | 0.15% | 0.20 | 0.32 |
| high | 48% | 0.44% | 0.53 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.063% | -6.9% | 2087 |
| HPQ@2004-01-02 | HPQ | 0.045% | 4.9% | 2334 |
| NVAX@2004-01-02 | NVAX | 0.044% | 4.8% | 878 |
| ANR@2005-02-15 | ANR | 0.042% | 4.6% | 503 |
| CSC@2004-01-02 |  | -0.041% | -4.5% | 994 |
| STRP@2013-08-01 |  | -0.039% | -4.3% | 505 |
| TSRO@2012-06-28 |  | -0.038% | -4.1% | 1026 |
| PRTA@2012-12-21 | PRTA | -0.035% | -3.9% | 1519 |
| CONN@2004-01-02 | CONN | 0.034% | 3.7% | 1466 |
| KMRT@2004-01-02 | SHLD | 0.033% | 3.6% | 1333 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00279 | 103.9% | -0.2898% | -3.2% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.01214 | 18.5% | -0.2252% | -2.5% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | 0.00429 | -49.1% | -0.2106% | -2.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00101 | 193.5% | -0.1957% | -2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00125 | 134.8% | -0.1692% | -1.8% |  |
| 2014-02-20 | CONN@2004-01-02 | CONN | -0.00354 | -42.8% | 0.1517% | 1.7% |  |
| 2012-02-14 | BKS@2004-01-02 | BKS | 0.01587 | 9.3% | 0.1473% | 1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00097 | 151.2% | -0.1471% | -1.6% |  |
| 2018-02-09 | WAIR@2011-07-28 | WAIR | -0.00476 | 27.5% | -0.1309% | -1.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00112 | 114.4% | -0.1286% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.60 | 0.51 | 0.60 |

## Trials

Trials in this window, every evaluation counted: **47,658**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
