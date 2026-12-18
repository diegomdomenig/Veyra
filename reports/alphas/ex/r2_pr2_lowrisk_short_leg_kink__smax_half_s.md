# r2_pr2_lowrisk_short_leg_kink__smax_half_s

SMAX hinge in the less liquid half only.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.87 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.01 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -23% / 15% / 4% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.81 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.10 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -1.25 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 9.1% |
| cost-model cost a year | 4.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 1.18% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.87 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.80 | 0.73 |
| residual Sharpe after momentum and reversal | 0.87 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.89 |
| rank IC x 100 | 0.10 | 0.08 |
| IC t-stat | 0.81 | 0.61 |
| P&L t-stat, gross, unsmoothed | 2.10 | 1.96 |
| Sharpe, gross, best-net half-life | 0.90 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.25 |
| best-net half-life | 10 | 10 |
| style R² | 0.24 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.98 | **0.87** | -0.10 | 0.19 | 0.15 |
| unsmoothed (h0) | 0.80 | 0.46 | -0.03 | 0.36 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.16 | -0.02 | -0.07 | 0.02 | 0.17 | -0.25 | -0.23 | -0.02 | -0.32 | 0.13 | 0.19 | 0.10 | 0.13 | -0.03 | 0.24 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | 0.80 | -1.77% | 3.48% | 27.7% |
| 2 | -0.03 | 0.94 | -0.06% | 1.97% | 15.6% |
| 5 | 0.19 | 0.98 | 0.41% | 1.45% | 11.5% |
| 10 | 0.22 | 0.90 | 0.46% | 1.15% | 9.1% |
| 20 | 0.07 | 0.62 | 0.14% | 0.91% | 7.2% |
| 40 | -0.14 | 0.30 | -0.32% | 0.72% | 5.7% |
| 60 | -0.24 | 0.14 | -0.56% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.12 | 0.12 | 0.09 | 0.05 | 0.07 | -0.00 | -0.02 | 0.00 | -0.02 | -0.08 | -0.04 | -0.06 | -0.08 | -0.07 | -0.10 | -0.10 | -0.11 | -0.10 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 1.93 | 0.94 | 2.32 | 0.07 | 1.98 | 1.17 |
| 2013 | 0.25 | -0.97 | -2.10 | -1.65 | -4.06 | -0.66 | -1.60 |
| 2014 | -0.17 | 1.76 | 0.52 | 0.94 | -1.43 | 1.45 | 0.44 |
| 2015 | -0.22 | -0.02 | -0.94 | -0.51 | -2.52 | 0.10 | -0.62 |
| 2016 | 0.52 | 1.78 | 0.81 | 0.95 | -1.10 | 1.29 | 0.48 |
| 2017 | -0.06 | -0.28 | -1.09 | -0.45 | -2.26 | -0.18 | -0.86 |
| 2018 | 0.10 | -0.14 | -0.99 | 0.32 | -1.48 | 0.02 | -0.67 |
| 2019 | 0.09 | 0.85 | 0.01 | 1.32 | -0.55 | 0.49 | -0.22 |
| 2020 | 0.32 | 2.33 | 1.86 | 2.06 | 1.30 | 2.15 | 1.72 |
| 2021 | -0.19 | 1.69 | 0.96 | 1.08 | -0.53 | 1.56 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.98

- Top 1% of name-days: -23% of the gross P&L (15% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 2.09% against 2.11%).
- Against the market: long side 0.73% a year (Sharpe 0.39), short side 1.40% (Sharpe 0.58; positive = its names lagged the market); long share 34%. Raw: long 8.60%, short -6.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 1.09% | 0.67 | 0.64 |
| mid | 46% | 0.97% | 0.70 | 0.36 |
| high | 2% | 0.05% | 0.61 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.070% | -3.3% | 1528 |
| ASF@2004-01-02 | NSP | -0.056% | -2.6% | 2517 |
| ASPS@2009-08-10 | ASPS | 0.054% | 2.6% | 2177 |
| ZONA@2004-01-02 | RPRX | 0.052% | 2.5% | 673 |
| ECYT@2011-02-04 |  | 0.050% | 2.4% | 938 |
| AEL@2004-01-02 | AEL | 0.049% | 2.3% | 2517 |
| FARO@2004-01-02 | FARO | 0.049% | 2.3% | 2517 |
| GERN@2004-01-02 | GERN | 0.048% | 2.3% | 59 |
| LXU@2004-01-02 | LXU | -0.048% | -2.3% | 1592 |
| CWEI@2004-01-02 |  | -0.046% | -2.2% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00363 | 172.2% | -0.6259% | -3.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00315 | 193.5% | -0.6096% | -2.9% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00473 | -62.9% | 0.2974% | 1.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00315 | 87.7% | -0.2764% | -1.3% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00312 | 84.4% | -0.2631% | -1.2% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00372 | -68.8% | 0.2561% | 1.2% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00449 | 55.7% | -0.2498% | -1.2% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00331 | 74.1% | -0.2457% | -1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00204 | 112.4% | -0.2289% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00133 | 170.8% | 0.2274% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.80

- Top 1% of name-days: -42% of the gross P&L (14% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 2.11% against 1.97%).
- Against the market: long side 0.62% a year (Sharpe 0.32), short side 1.38% (Sharpe 0.48; positive = its names lagged the market); long share 31%. Raw: long 8.49%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.66% | 0.38 | 0.64 |
| mid | 65% | 1.27% | 0.81 | 0.36 |
| high | 2% | 0.03% | 0.50 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.097% | -4.9% | 1290 |
| CARA@2014-01-31 | CARA | 0.062% | 3.2% | 1211 |
| PTCT@2013-06-20 | PTCT | 0.059% | 3.0% | 1158 |
| AXK@2004-01-02 | AXDX | -0.057% | -2.9% | 1256 |
| MED@2004-01-02 | MED | -0.057% | -2.9% | 2074 |
| ANGI@2011-11-17 | ANGI | -0.057% | -2.9% | 1712 |
| TSRA@2004-01-02 | XPER | 0.057% | 2.9% | 2517 |
| PCR@2004-01-02 | TPC | 0.056% | 2.8% | 2517 |
| AEL@2004-01-02 | AEL | 0.055% | 2.8% | 2448 |
| GBX@2004-01-02 | GBX | 0.054% | 2.7% | 2181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00371 | 172.2% | -0.6388% | -3.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00330 | 193.5% | -0.6379% | -3.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00190 | 230.9% | -0.4383% | -2.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00337 | 112.4% | -0.3792% | -1.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00379 | 99.8% | 0.3784% | 1.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00373 | 85.3% | -0.3179% | -1.6% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00558 | 55.7% | -0.3108% | -1.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00316 | 95.1% | -0.3006% | -1.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00341 | 87.7% | -0.2994% | -1.5% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00516 | 57.0% | 0.2942% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.28 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **8,612**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
