# r2_pa26_sparse_basket_coint__1530_trend

__trend with the spread at 15:30 of t.

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.39** |
| Sharpe, gross, unsmoothed | 1.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.15 / 1.15 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.46 / 1.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 13% / 10% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 2.41 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 2.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.18 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.98 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -1.27 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 11.4% |
| cost-model cost a year | 3.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 0.87% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.39 | 1.31 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.39 | 1.31 |
| residual Sharpe after momentum and reversal | 1.15 | 1.15 |
| Sharpe, gross, returns clipped at ±30% | 1.46 | 1.38 |
| rank IC x 100 | 0.25 | 0.24 |
| IC t-stat | 2.41 | 2.33 |
| P&L t-stat, gross, unsmoothed | 3.18 | 3.14 |
| Sharpe, gross, best-net half-life | 1.18 | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.19 |
| best-net half-life | 5 | 10 |
| style R² | 0.35 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.39 | **1.15** | 0.00 | 0.31 | 0.39 |
| unsmoothed (h0) | 1.39 | 1.15 | 0.00 | 0.31 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.30 | 0.05 | -0.11 | 0.08 | 0.21 | -0.05 | -0.49 | 0.06 | -0.29 | 0.06 | 0.15 | 0.10 | 0.08 | 0.02 | 0.35 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.98 | 1.39 | -1.80% | 4.14% | 32.9% |
| 2 | 0.08 | 1.39 | 0.14% | 2.09% | 16.6% |
| 5 | 0.14 | 1.18 | 0.22% | 1.44% | 11.4% |
| 10 | 0.11 | 0.91 | 0.17% | 0.98% | 7.8% |
| 20 | -0.02 | 0.61 | -0.03% | 0.73% | 5.8% |
| 40 | -0.27 | 0.23 | -0.45% | 0.58% | 4.6% |
| 60 | -0.23 | 0.21 | -0.40% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.11 | 0.09 | 0.07 | 0.09 | 0.08 | 0.09 | 0.08 | 0.04 | 0.03 | 0.02 | 0.07 | 0.01 | 0.01 | 0.02 | 0.01 | -0.03 | -0.07 | -0.10 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 2.37 | -1.30 | 2.37 | -1.30 | 2.31 | 1.04 |
| 2013 | 0.41 | 1.83 | -2.42 | 1.83 | -2.42 | 0.46 | -1.18 |
| 2014 | 0.25 | 0.34 | -3.08 | 0.34 | -3.08 | 0.23 | -1.14 |
| 2015 | -0.11 | -0.76 | -4.34 | -0.76 | -4.34 | -0.50 | -1.92 |
| 2016 | 0.58 | 2.61 | -0.39 | 2.61 | -0.39 | 2.32 | 1.10 |
| 2017 | 0.29 | 1.01 | -2.73 | 1.01 | -2.73 | 0.26 | -1.24 |
| 2018 | -0.10 | 0.80 | -3.05 | 0.80 | -3.05 | -0.11 | -1.65 |
| 2019 | 0.07 | -0.44 | -3.58 | -0.44 | -3.58 | 0.73 | -0.60 |
| 2020 | 0.61 | 3.06 | 1.87 | 3.06 | 1.87 | 2.38 | 1.82 |
| 2021 | 0.00 | 1.79 | -0.02 | 1.79 | -0.02 | 2.09 | 1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.39

- Top 1% of name-days: 60% of the gross P&L (13% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.46 (return a year 2.65% against 2.59%).
- Against the market: long side 1.50% a year (Sharpe 1.27), short side 1.09% (Sharpe 1.02; positive = its names lagged the market); long share 58%. Raw: long 9.38%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.75% | 0.85 | 0.31 |
| mid | 36% | 0.94% | 0.87 | 0.34 |
| high | 35% | 0.90% | 1.10 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LKQX@2004-01-02 | LKQ | 0.058% | 2.2% | 2006 |
| LFUS@2004-01-02 | LFUS | 0.050% | 1.9% | 1653 |
| HUBS@2014-10-09 | HUBS | 0.045% | 1.8% | 1302 |
| ZUMZ@2005-05-06 | ZUMZ | -0.041% | -1.6% | 1982 |
| MOV@2004-01-02 | MOV | 0.039% | 1.5% | 1908 |
| FMC@2004-01-02 | FMC | 0.038% | 1.5% | 2100 |
| DCPH@2017-09-28 | DCPH | 0.038% | 1.5% | 616 |
| KRA@2009-12-17 | KRA | -0.037% | -1.4% | 1917 |
| BMI@2004-01-02 | BMI | 0.036% | 1.4% | 1944 |
| NSTG@2013-06-26 | NSTG | 0.036% | 1.4% | 559 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | MYGN@2004-01-02 | MYGN | 0.01482 | 25.2% | 0.3730% | 1.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00108 | 281.1% | -0.3029% | -1.2% |  |
| 2020-04-06 | RNT@2004-01-02 | AAN | -0.01550 | 18.9% | -0.2930% | -1.1% |  |
| 2020-04-06 | ELF@2016-09-22 | ELF | 0.01878 | 15.5% | 0.2906% | 1.1% |  |
| 2020-04-06 | DCPH@2017-09-28 | DCPH | 0.01871 | 14.0% | 0.2621% | 1.0% |  |
| 2020-03-24 | SGMS@2004-01-02 | SGMS | -0.01066 | 22.2% | -0.2368% | -0.9% |  |
| 2020-04-06 | SPLK@2012-04-19 | SPLK | 0.01397 | 15.9% | 0.2224% | 0.9% |  |
| 2020-03-18 | AGS@2018-01-26 | AGS | 0.00510 | -41.3% | -0.2109% | -0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00173 | 121.7% | 0.2109% | 0.8% |  |
| 2020-04-06 | ARWR@2004-09-03 | ARWR | 0.01913 | 10.8% | 0.2066% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.16 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **60,650**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
