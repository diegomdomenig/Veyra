# r2_pr2_lowrisk_short_leg_kink__smax_half_s

SMAX hinge in the less liquid half only.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.88 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.97 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -19% / 16% / 14% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.88 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -1.27 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 9.1% |
| cost-model cost a year | 4.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / 1.14% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.88 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.82 | 0.76 |
| residual Sharpe after momentum and reversal | 0.88 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.87 |
| rank IC x 100 | 0.11 | 0.09 |
| IC t-stat | 0.88 | 0.64 |
| P&L t-stat, gross, unsmoothed | 2.18 | 2.07 |
| Sharpe, gross, best-net half-life | 0.86 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.24 |
| best-net half-life | 10 | 10 |
| style R² | 0.23 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.98 | **0.88** | -0.10 | 0.18 | 0.15 |
| unsmoothed (h0) | 0.82 | 0.51 | -0.03 | 0.36 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.16 | -0.00 | -0.08 | 0.01 | 0.14 | -0.27 | -0.21 | -0.04 | -0.31 | 0.13 | 0.19 | 0.10 | 0.06 | -0.04 | 0.23 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | 0.82 | -1.74% | 3.49% | 27.7% |
| 2 | -0.04 | 0.94 | -0.10% | 1.97% | 15.6% |
| 5 | 0.17 | 0.98 | 0.37% | 1.45% | 11.5% |
| 10 | 0.18 | 0.86 | 0.37% | 1.15% | 9.1% |
| 20 | 0.01 | 0.56 | 0.01% | 0.91% | 7.2% |
| 40 | -0.20 | 0.24 | -0.44% | 0.72% | 5.7% |
| 60 | -0.27 | 0.11 | -0.64% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.08 | 0.09 | 0.05 | 0.08 | 0.03 | -0.01 | 0.01 | -0.04 | -0.07 | -0.05 | -0.05 | -0.08 | -0.08 | -0.08 | -0.10 | -0.11 | -0.11 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 1.88 | 0.88 | 2.43 | 0.12 | 1.89 | 1.09 |
| 2013 | 0.29 | -1.21 | -2.33 | -1.86 | -4.33 | -0.91 | -1.85 |
| 2014 | -0.08 | 1.95 | 0.79 | 1.51 | -0.79 | 1.66 | 0.69 |
| 2015 | -0.29 | -0.29 | -1.21 | -1.02 | -3.00 | -0.07 | -0.80 |
| 2016 | 0.55 | 1.83 | 0.82 | 1.01 | -1.12 | 1.37 | 0.53 |
| 2017 | -0.12 | 0.03 | -0.83 | -0.28 | -2.23 | 0.10 | -0.61 |
| 2018 | 0.07 | -0.19 | -1.04 | 0.41 | -1.41 | -0.14 | -0.83 |
| 2019 | 0.15 | 0.61 | -0.22 | 1.07 | -0.72 | 0.26 | -0.44 |
| 2020 | 0.33 | 2.38 | 1.89 | 2.03 | 1.26 | 2.14 | 1.70 |
| 2021 | -0.12 | 1.73 | 1.00 | 1.35 | -0.24 | 1.50 | 0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.98

- Top 1% of name-days: -19% of the gross P&L (16% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 2.00% against 2.07%).
- Against the market: long side 0.69% a year (Sharpe 0.36), short side 1.40% (Sharpe 0.58; positive = its names lagged the market); long share 33%. Raw: long 8.53%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.96% | 0.59 | 0.63 |
| mid | 51% | 1.05% | 0.75 | 0.36 |
| high | 3% | 0.06% | 0.63 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASF@2004-01-02 | NSP | -0.057% | -2.8% | 2517 |
| ASPS@2009-08-10 | ASPS | 0.054% | 2.6% | 2134 |
| ECYT@2011-02-04 |  | 0.052% | 2.5% | 938 |
| ZONA@2004-01-02 | RPRX | 0.051% | 2.5% | 628 |
| GERN@2004-01-02 | GERN | 0.050% | 2.4% | 59 |
| FARO@2004-01-02 | FARO | 0.050% | 2.4% | 2517 |
| LXU@2004-01-02 | LXU | -0.050% | -2.4% | 1571 |
| AEL@2004-01-02 | AEL | 0.049% | 2.4% | 2517 |
| CARA@2014-01-31 | CARA | 0.046% | 2.2% | 1335 |
| INSM@2004-01-02 | INSM | 0.043% | 2.1% | 2009 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00318 | 193.5% | -0.6152% | -3.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00193 | 170.8% | 0.3300% | 1.6% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00491 | -62.9% | 0.3087% | 1.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00319 | 87.7% | -0.2795% | -1.4% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00383 | -68.8% | 0.2632% | 1.3% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00464 | 55.7% | -0.2583% | -1.3% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00306 | 84.4% | -0.2583% | -1.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00225 | 112.4% | -0.2526% | -1.2% |  |
| 2017-03-20 | ESPR@2004-01-02 | ESPR | -0.00331 | 74.1% | -0.2451% | -1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00159 | 146.0% | -0.2329% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.82

- Top 1% of name-days: -45% of the gross P&L (14% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 2.08% against 2.00%).
- Against the market: long side 0.64% a year (Sharpe 0.33), short side 1.39% (Sharpe 0.49; positive = its names lagged the market); long share 31%. Raw: long 8.48%, short -6.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.63% | 0.37 | 0.64 |
| mid | 67% | 1.35% | 0.84 | 0.36 |
| high | 1% | 0.03% | 0.39 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CARA@2014-01-31 | CARA | 0.064% | 3.2% | 1211 |
| ANGI@2011-11-17 | ANGI | -0.060% | -3.0% | 1674 |
| AXK@2004-01-02 | AXDX | -0.059% | -3.0% | 1256 |
| TSRA@2004-01-02 | XPER | 0.058% | 2.9% | 2517 |
| PCR@2004-01-02 | TPC | 0.055% | 2.8% | 2517 |
| AEL@2004-01-02 | AEL | 0.054% | 2.7% | 2452 |
| PTCT@2013-06-20 | PTCT | 0.054% | 2.7% | 1160 |
| GBX@2004-01-02 | GBX | 0.053% | 2.7% | 2181 |
| MED@2004-01-02 | MED | -0.052% | -2.6% | 2073 |
| ECPG@2004-01-02 | ECPG | 0.050% | 2.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00330 | 193.5% | -0.6382% | -3.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00186 | 230.9% | -0.4304% | -2.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00342 | 112.4% | -0.3841% | -1.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00191 | 170.8% | 0.3254% | 1.6% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00577 | 55.7% | -0.3212% | -1.6% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00496 | 64.4% | -0.3191% | -1.6% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00550 | 57.0% | 0.3131% | 1.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00362 | 85.3% | -0.3085% | -1.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00322 | 95.1% | -0.3060% | -1.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00347 | 87.7% | -0.3048% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.31 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **2,284**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
