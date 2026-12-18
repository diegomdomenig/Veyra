# r2_pa3_voltime_resid_s__sqrt_vs

__sqrt sized by risk (scale vol).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.29** |
| Sharpe, gross, unsmoothed | 1.18 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.05 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.33 / 1.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 10% / 4% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.35 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | 0.00% |
| daily turnover | 6.5% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 0.41% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.29 | 1.21 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.18 | 1.14 |
| residual Sharpe after momentum and reversal | 1.05 | 1.07 |
| Sharpe, gross, returns clipped at ±30% | 1.33 | 1.25 |
| rank IC x 100 | 0.11 | 0.13 |
| IC t-stat | 1.35 | 1.50 |
| P&L t-stat, gross, unsmoothed | 2.81 | 2.85 |
| Sharpe, gross, best-net half-life | 0.65 | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.14 |
| best-net half-life | 60 | 10 |
| style R² | 0.37 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.29 | **1.05** | -0.01 | 0.21 | 0.32 |
| unsmoothed (h0) | 1.18 | 0.88 | 0.00 | 0.26 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.30 | -0.05 | -0.10 | 0.09 | 0.14 | -0.38 | -0.33 | -0.10 | -0.28 | 0.19 | 0.23 | 0.22 | 0.17 | -0.13 | 0.37 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.81 | 1.18 | -2.77% | 4.34% | 34.5% |
| 2 | -0.32 | 1.29 | -0.45% | 2.00% | 15.9% |
| 5 | -0.06 | 1.19 | -0.08% | 1.43% | 11.3% |
| 10 | -0.01 | 1.02 | -0.02% | 1.18% | 9.3% |
| 20 | -0.01 | 0.85 | -0.02% | 1.01% | 8.0% |
| 40 | -0.00 | 0.72 | -0.00% | 0.88% | 7.0% |
| 60 | 0.00 | 0.65 | 0.00% | 0.81% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.14 | 0.17 | 0.17 | 0.17 | 0.14 | 0.12 | 0.12 | 0.09 | 0.12 | 0.13 | 0.09 | 0.07 | 0.02 | 0.03 | 0.03 | 0.03 | -0.03 | -0.02 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 1.12 | -1.24 | 1.30 | -3.61 | 3.13 | 2.26 |
| 2013 | 0.28 | 1.66 | -1.25 | 1.70 | -4.09 | 0.46 | -0.68 |
| 2014 | 0.22 | 0.91 | -1.36 | 0.78 | -3.62 | -0.45 | -1.34 |
| 2015 | 0.19 | 1.62 | -0.75 | 2.12 | -2.50 | -1.46 | -2.28 |
| 2016 | -0.11 | 0.60 | -1.52 | 0.14 | -4.25 | 1.45 | 0.58 |
| 2017 | 0.42 | 2.39 | -0.42 | 2.44 | -3.42 | 1.96 | 0.80 |
| 2018 | 0.32 | 1.79 | -0.25 | 2.56 | -1.56 | -0.96 | -1.72 |
| 2019 | -0.41 | 0.33 | -1.87 | -0.58 | -5.05 | 1.02 | 0.24 |
| 2020 | 0.11 | 1.50 | 0.76 | 1.49 | 0.21 | 0.91 | 0.60 |
| 2021 | 0.10 | 2.49 | 0.97 | 1.83 | -1.07 | 1.31 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.29

- Top 1% of name-days: 40% of the gross P&L (10% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.33 (return a year 1.82% against 1.80%).
- Against the market: long side 1.03% a year (Sharpe 0.87), short side 0.77% (Sharpe 0.50; positive = its names lagged the market); long share 57%. Raw: long 8.91%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.39% | 0.48 | 0.32 |
| mid | 41% | 0.75% | 1.12 | 0.33 |
| high | 37% | 0.67% | 0.97 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.022% | 1.2% | 2053 |
| TGI@2004-01-02 | TGI | 0.022% | 1.2% | 2510 |
| ASF@2004-01-02 | NSP | -0.021% | -1.2% | 2517 |
| SMTC@2004-01-02 | SMTC | 0.021% | 1.2% | 2482 |
| GB@2004-01-02 | ITGR | 0.019% | 1.0% | 2509 |
| SPLK@2012-04-19 | SPLK | 0.019% | 1.0% | 2184 |
| TPL@2004-01-02 | TPL | -0.019% | -1.0% | 1300 |
| MED@2004-01-02 | MED | -0.018% | -1.0% | 2512 |
| WRLD@2004-01-02 | WRLD | 0.018% | 1.0% | 2517 |
| MCHP@2004-01-02 | MCHP | 0.018% | 1.0% | 2503 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00053 | 281.1% | -0.1486% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00066 | 171.6% | 0.1136% | 0.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00122 | 92.6% | -0.1133% | -0.6% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00136 | 62.9% | -0.0856% | -0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00062 | 124.5% | 0.0767% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00037 | 193.5% | -0.0710% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00054 | 130.4% | 0.0707% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00072 | 95.1% | -0.0686% | -0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00028 | 230.9% | -0.0646% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00053 | 119.6% | 0.0639% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.18

- Top 1% of name-days: 44% of the gross P&L (10% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.23 (return a year 1.85% against 1.82%).
- Against the market: long side 1.09% a year (Sharpe 0.89), short side 0.74% (Sharpe 0.47; positive = its names lagged the market); long share 60%. Raw: long 8.97%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.39% | 0.48 | 0.31 |
| mid | 39% | 0.71% | 1.03 | 0.33 |
| high | 39% | 0.72% | 0.96 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASF@2004-01-02 | NSP | -0.022% | -1.2% | 2494 |
| SMTC@2004-01-02 | SMTC | 0.021% | 1.2% | 2428 |
| CAH@2004-01-02 | CAH | 0.020% | 1.1% | 2501 |
| OMCL@2004-01-02 | OMCL | 0.020% | 1.1% | 2510 |
| INSM@2004-01-02 | INSM | 0.020% | 1.1% | 2040 |
| LYB@2010-10-14 | LYB | 0.020% | 1.1% | 2508 |
| TEX@2004-01-02 | TEX | 0.019% | 1.0% | 2481 |
| TGI@2004-01-02 | TGI | 0.019% | 1.0% | 2462 |
| GB@2004-01-02 | ITGR | 0.018% | 1.0% | 2468 |
| SNCR@2006-06-15 | SNCR | -0.018% | -1.0% | 1598 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00049 | 281.1% | -0.1368% | -0.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00103 | 92.6% | -0.0953% | -0.5% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00149 | 62.9% | -0.0940% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00053 | 171.6% | 0.0904% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00060 | 124.5% | 0.0753% | 0.4% |  |
| 2021-03-15 | SJR@2004-01-02 | SJR | -0.00178 | 41.4% | -0.0736% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00054 | 130.4% | 0.0703% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00074 | 95.1% | -0.0701% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00054 | 119.6% | 0.0646% | 0.4% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00088 | -72.3% | -0.0638% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.06 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **11,090**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
