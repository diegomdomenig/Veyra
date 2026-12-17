# r2_pa3_voltime_resid_s__sqrt_vs

__sqrt sized by risk (scale vol).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.29** |
| Sharpe, gross, unsmoothed | 1.16 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.06 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.33 / 1.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 10% / 4% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.49 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.94 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 8.0% |
| cost-model cost a year | 1.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.64% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.29 | 1.18 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.16 | 1.04 |
| residual Sharpe after momentum and reversal | 1.06 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 1.33 | 1.22 |
| rank IC x 100 | 0.12 | 0.13 |
| IC t-stat | 1.49 | 1.54 |
| P&L t-stat, gross, unsmoothed | 2.94 | 2.90 |
| Sharpe, gross, best-net half-life | 0.92 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.21 |
| best-net half-life | 20 | 20 |
| style R² | 0.31 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.29 | **1.06** | -0.01 | 0.21 | 0.33 |
| unsmoothed (h0) | 1.16 | 0.88 | 0.01 | 0.23 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.30 | -0.01 | -0.12 | 0.06 | 0.15 | -0.19 | -0.42 | -0.04 | -0.22 | 0.09 | 0.18 | 0.16 | 0.05 | -0.06 | 0.31 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.91 | 1.16 | -2.86% | 4.35% | 34.6% |
| 2 | -0.35 | 1.29 | -0.48% | 2.00% | 15.9% |
| 5 | -0.04 | 1.20 | -0.05% | 1.43% | 11.4% |
| 10 | 0.04 | 1.07 | 0.05% | 1.18% | 9.4% |
| 20 | 0.06 | 0.92 | 0.09% | 1.01% | 8.0% |
| 40 | 0.05 | 0.77 | 0.08% | 0.88% | 7.0% |
| 60 | 0.05 | 0.70 | 0.08% | 0.81% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.15 | 0.19 | 0.19 | 0.19 | 0.16 | 0.14 | 0.14 | 0.12 | 0.14 | 0.14 | 0.08 | 0.07 | 0.02 | 0.05 | 0.04 | 0.04 | -0.02 | -0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 1.07 | -1.26 | 1.27 | -3.63 | 2.10 | 0.93 |
| 2013 | 0.26 | 1.59 | -1.31 | 1.63 | -4.19 | 1.38 | -0.16 |
| 2014 | 0.33 | 1.36 | -0.94 | 1.30 | -3.22 | -0.17 | -1.34 |
| 2015 | 0.18 | 1.63 | -0.70 | 2.02 | -2.48 | -0.72 | -1.89 |
| 2016 | -0.15 | 0.37 | -1.59 | -0.24 | -4.23 | 1.51 | 0.38 |
| 2017 | 0.42 | 2.20 | -0.61 | 2.16 | -3.58 | 2.40 | 0.90 |
| 2018 | 0.32 | 1.91 | -0.15 | 2.50 | -1.62 | -0.25 | -1.37 |
| 2019 | -0.39 | 0.42 | -1.85 | -0.40 | -5.02 | 1.16 | 0.03 |
| 2020 | 0.15 | 1.35 | 0.58 | 1.28 | -0.09 | 1.11 | 0.71 |
| 2021 | 0.09 | 2.52 | 1.03 | 2.04 | -0.79 | 1.85 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.29

- Top 1% of name-days: 39% of the gross P&L (10% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.33 (return a year 1.80% against 1.78%).
- Against the market: long side 1.00% a year (Sharpe 0.83), short side 0.77% (Sharpe 0.50; positive = its names lagged the market); long share 57%. Raw: long 8.86%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.44% | 0.62 | 0.32 |
| mid | 42% | 0.75% | 1.13 | 0.33 |
| high | 33% | 0.58% | 0.79 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMTC@2004-01-02 | SMTC | 0.024% | 1.3% | 2474 |
| ASF@2004-01-02 | NSP | -0.022% | -1.2% | 2517 |
| INSM@2004-01-02 | INSM | 0.021% | 1.2% | 2050 |
| TGI@2004-01-02 | TGI | 0.021% | 1.2% | 2510 |
| TPL@2004-01-02 | TPL | -0.019% | -1.1% | 1300 |
| CAH@2004-01-02 | CAH | 0.019% | 1.1% | 2517 |
| WRLD@2004-01-02 | WRLD | 0.018% | 1.0% | 2475 |
| LYB@2010-10-14 | LYB | 0.018% | 1.0% | 2510 |
| SPLK@2012-04-19 | SPLK | 0.018% | 1.0% | 2184 |
| MED@2004-01-02 | MED | -0.018% | -1.0% | 2513 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00052 | 281.1% | -0.1471% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00069 | 171.6% | 0.1179% | 0.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00123 | 92.6% | -0.1138% | -0.6% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00142 | 62.9% | -0.0894% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00039 | 193.5% | -0.0762% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00054 | 130.4% | 0.0710% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00072 | 95.1% | -0.0685% | -0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00029 | 230.9% | -0.0681% | -0.4% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00089 | 76.2% | 0.0678% | 0.4% |  |
| 2020-10-08 | EV@2004-01-02 | EV | -0.00133 | 48.1% | -0.0638% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.16

- Top 1% of name-days: 41% of the gross P&L (10% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 1.80% against 1.75%).
- Against the market: long side 1.02% a year (Sharpe 0.81), short side 0.73% (Sharpe 0.47; positive = its names lagged the market); long share 58%. Raw: long 8.87%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.55% | 0.77 | 0.32 |
| mid | 35% | 0.61% | 0.88 | 0.33 |
| high | 33% | 0.58% | 0.75 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMCL@2004-01-02 | OMCL | 0.023% | 1.3% | 2517 |
| LYB@2010-10-14 | LYB | 0.023% | 1.3% | 2505 |
| ASF@2004-01-02 | NSP | -0.022% | -1.3% | 2497 |
| SMTC@2004-01-02 | SMTC | 0.022% | 1.3% | 2422 |
| CAH@2004-01-02 | CAH | 0.021% | 1.2% | 2509 |
| INSM@2004-01-02 | INSM | 0.019% | 1.1% | 2037 |
| TGI@2004-01-02 | TGI | 0.019% | 1.1% | 2471 |
| SPWRA@2008-09-30 | SPWR | 0.018% | 1.0% | 2318 |
| TPL@2004-01-02 | TPL | -0.018% | -1.0% | 1298 |
| CSTE@2012-03-22 | CSTE | 0.018% | 1.0% | 1678 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00049 | 281.1% | -0.1369% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00056 | 171.6% | 0.0957% | 0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00101 | 92.6% | -0.0939% | -0.5% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00138 | 62.9% | -0.0871% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00055 | 130.4% | 0.0717% | 0.4% |  |
| 2021-03-15 | SJR@2004-01-02 | SJR | -0.00167 | 41.4% | -0.0693% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00073 | 95.1% | -0.0691% | -0.4% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00178 | -38.6% | 0.0688% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00053 | 119.6% | 0.0636% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00043 | 145.0% | 0.0621% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.06 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **3,250**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
