# r2_ps18_lowvol_move_rev__slow_volrev

Interaction with its paying sign: - sum clip(av, -1, 1) z / sqrt 3 over the last 3 days (fade the heavy-volume part, follow the thin part), slowest third.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.39** |
| Sharpe, gross, unsmoothed | 1.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.17 / 1.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.41 / 1.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 10% / 9% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 3.04 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 3.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.66 |
| Sharpe, net, traded one session later | -1.44 |
| Sharpe, net of the cost model ($100M) | -2.22 |
| annual return, net of 5 bps | -1.42% |
| daily turnover | 8.8% |
| cost-model cost a year | 2.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / -0.28% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.39 | 1.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.39 | 1.21 |
| residual Sharpe after momentum and reversal | 1.17 | 1.03 |
| Sharpe, gross, returns clipped at ±30% | 1.41 | 1.23 |
| rank IC x 100 | 0.11 | 0.12 |
| IC t-stat | 3.04 | 2.74 |
| P&L t-stat, gross, unsmoothed | 4.25 | 3.67 |
| Sharpe, gross, best-net half-life | -0.06 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.25 | -0.97 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.39 | **1.17** | -0.00 | 0.14 | 0.20 |
| unsmoothed (h0) | 1.39 | 1.17 | -0.00 | 0.14 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.19 | -0.12 | 0.01 | -0.06 | 0.14 | -0.40 | -0.14 | -0.13 | -0.15 | 0.22 | 0.23 | 0.17 | 0.19 | -0.12 | 0.26 | -1.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.66 | 1.39 | -7.94% | 9.35% | 74.2% |
| 2 | -3.53 | 1.26 | -4.31% | 5.60% | 44.4% |
| 5 | -2.30 | 1.04 | -2.82% | 3.84% | 30.4% |
| 10 | -1.75 | 0.77 | -2.09% | 2.76% | 21.9% |
| 20 | -1.45 | 0.44 | -1.68% | 1.93% | 15.3% |
| 40 | -1.30 | 0.11 | -1.47% | 1.35% | 10.7% |
| 60 | -1.25 | -0.06 | -1.42% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.05 | 0.05 | 0.03 | 0.07 | 0.00 | 0.02 | 0.02 | 0.00 | 0.05 | 0.04 | 0.07 | 0.06 | 0.04 | 0.03 | -0.04 | 0.02 | 0.00 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 1.42 | -8.99 | 1.42 | -8.99 | 0.22 | -1.11 |
| 2013 | 0.08 | 0.88 | -10.04 | 0.88 | -10.04 | -0.57 | -2.08 |
| 2014 | 0.27 | 1.96 | -9.11 | 1.96 | -9.11 | -1.49 | -2.91 |
| 2015 | 0.13 | 0.99 | -9.55 | 0.99 | -9.55 | -0.99 | -2.19 |
| 2016 | 0.02 | -0.03 | -8.33 | -0.03 | -8.33 | -0.76 | -2.14 |
| 2017 | 0.08 | 2.39 | -9.58 | 2.39 | -9.58 | -0.79 | -2.33 |
| 2018 | 0.22 | 2.33 | -7.73 | 2.33 | -7.73 | -1.24 | -2.58 |
| 2019 | 0.27 | 3.26 | -6.90 | 3.26 | -6.90 | 2.29 | 0.97 |
| 2020 | -0.02 | 1.54 | -2.44 | 1.54 | -2.44 | 1.13 | 0.41 |
| 2021 | -0.05 | 0.86 | -7.96 | 0.86 | -7.96 | 0.19 | -1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.39

- Top 1% of name-days: 46% of the gross P&L (10% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.41 (return a year 1.68% against 1.66%).
- Against the market: long side 1.07% a year (Sharpe 0.36), short side 0.60% (Sharpe 0.18; positive = its names lagged the market); long share 64%. Raw: long 8.95%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.83% | 1.01 | 0.42 |
| mid | 34% | 0.56% | 0.78 | 0.28 |
| high | 16% | 0.27% | 0.40 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HAYN@2007-03-20 | HAYN | -0.044% | -2.7% | 989 |
| TCB@2004-01-02 |  | 0.044% | 2.6% | 1521 |
| CINF@2004-01-02 | CINF | 0.037% | 2.3% | 2398 |
| SEIC@2004-01-02 | SEIC | 0.036% | 2.2% | 2383 |
| COLM@2004-01-02 | COLM | 0.034% | 2.1% | 1811 |
| AIMC@2006-12-15 | AIMC | 0.034% | 2.1% | 1102 |
| GEF@2004-01-02 | GEF | 0.034% | 2.0% | 1570 |
| CMCO@2004-01-02 | CMCO | 0.034% | 2.0% | 669 |
| BAC@2004-01-02 | BAC | -0.033% | -2.0% | 1530 |
| UPS@2004-01-02 | UPS | -0.033% | -2.0% | 2435 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00305 | 92.6% | 0.2826% | 1.7% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00298 | 62.9% | -0.1877% | -1.1% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00330 | 47.2% | -0.1557% | -0.9% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00197 | 71.5% | -0.1407% | -0.9% |  |
| 2021-03-15 | SJR@2004-01-02 | SJR | -0.00316 | 41.4% | -0.1308% | -0.8% |  |
| 2019-11-08 | UBNT@2011-10-14 | UI | 0.00346 | 36.0% | 0.1243% | 0.8% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | -0.00188 | 65.8% | -0.1239% | -0.7% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00156 | 69.6% | -0.1088% | -0.7% |  |
| 2016-10-04 | ENH@2004-01-02 | ENH | 0.00296 | 35.3% | 0.1043% | 0.6% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00261 | -38.6% | 0.1010% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.16 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **21,030**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
