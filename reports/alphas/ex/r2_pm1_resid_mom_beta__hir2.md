# r2_pm1_resid_mom_beta__hir2

Main, only the half with high R^2 on market+industry.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.15 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.38 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -86% / 15% / 34% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 1.41 |
| IC t-stat (Newey-West, 10 lags) | 4.53 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0081 / 4.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.08 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.39 | 0.08 |
| residual Sharpe after momentum and reversal | 0.15 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.07 |
| rank IC x 100 | 0.49 | 0.51 |
| IC t-stat | 4.53 | 3.73 |
| P&L t-stat, gross, unsmoothed | 1.27 | 0.25 |
| Sharpe, gross, best-net half-life | 0.40 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.77 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.15** | 0.61 | -0.00 | 0.80 |
| unsmoothed (h0) | 0.39 | 0.14 | 0.70 | -0.02 | 0.84 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.16 | 0.10 | 0.01 | -0.02 | -0.04 | 0.84 | 0.01 | 0.43 | 0.14 | -0.30 | -0.37 | -0.25 | -0.18 | 0.32 | 0.77 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.39 | -0.40% | 1.51% | 12.0% |
| 2 | 0.10 | 0.38 | 0.33% | 0.72% | 5.7% |
| 5 | 0.14 | 0.36 | 0.47% | 0.51% | 4.1% |
| 10 | 0.15 | 0.35 | 0.51% | 0.41% | 3.3% |
| 20 | 0.17 | 0.35 | 0.55% | 0.35% | 2.7% |
| 40 | 0.19 | 0.37 | 0.62% | 0.30% | 2.4% |
| 60 | 0.23 | 0.40 | 0.71% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.47 | 0.46 | 0.45 | 0.45 | 0.46 | 0.46 | 0.47 | 0.47 | 0.45 | 0.46 | 0.45 | 0.43 | 0.43 | 0.42 | 0.43 | 0.42 | 0.44 | 0.42 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 0.44 | 0.22 | 0.09 | -0.58 | 0.44 | 0.22 |
| 2013 | 0.33 | 0.76 | 0.48 | 0.74 | -0.11 | 0.76 | 0.48 |
| 2014 | 0.36 | 0.84 | 0.56 | 0.55 | -0.23 | 0.84 | 0.56 |
| 2015 | 1.38 | 2.10 | 1.95 | 2.23 | 1.80 | 2.10 | 1.95 |
| 2016 | -0.06 | -1.57 | -1.74 | -1.13 | -1.68 | -1.57 | -1.74 |
| 2017 | 0.44 | 0.14 | -0.11 | 0.38 | -0.35 | 0.14 | -0.11 |
| 2018 | 0.71 | 0.40 | 0.20 | 0.77 | 0.21 | 0.40 | 0.20 |
| 2019 | -0.01 | -0.63 | -0.79 | -0.50 | -0.99 | -0.63 | -0.79 |
| 2020 | 0.59 | 0.36 | 0.24 | 0.06 | -0.24 | 0.36 | 0.24 |
| 2021 | 0.71 | 1.66 | 1.48 | 1.15 | 0.57 | 1.66 | 1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: -86% of the gross P&L (15% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.19% against 1.25%).
- Against the market: long side 1.06% a year (Sharpe 0.59), short side 0.20% (Sharpe 0.08; positive = its names lagged the market); long share 84%. Raw: long 8.90%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.22% | 0.25 | 0.28 |
| mid | 53% | 0.66% | 0.50 | 0.34 |
| high | 29% | 0.37% | 0.22 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLT@2004-01-02 | WLT | 0.065% | 5.2% | 670 |
| MPWR@2004-11-19 | MPWR | 0.056% | 4.5% | 2517 |
| WAL@2005-06-30 | WAL | 0.056% | 4.4% | 2517 |
| BCEI@2011-12-15 |  | 0.053% | 4.3% | 1372 |
| ODFL@2004-01-02 | ODFL | 0.053% | 4.3% | 2517 |
| PDC@2004-01-05 | PES | -0.051% | -4.1% | 817 |
| RNG@2013-09-27 | RNG | 0.049% | 3.9% | 1483 |
| EXXI@2007-08-01 | EXXI | 0.048% | 3.9% | 733 |
| SCST@2004-01-02 | SAIA | 0.047% | 3.7% | 2162 |
| NVDA@2004-01-02 | NVDA | 0.045% | 3.6% | 2483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00178 | 146.0% | -0.2605% | -2.1% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00318 | 69.2% | 0.2200% | 1.8% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00250 | 72.9% | 0.1820% | 1.5% |  |
| 2020-03-17 | CEIXw@2017-11-14 | CEIX | -0.00325 | 50.0% | -0.1627% | -1.3% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | 0.00381 | 36.0% | 0.1374% | 1.1% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00176 | 76.2% | -0.1340% | -1.1% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00179 | 70.0% | 0.1257% | 1.0% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00147 | 85.2% | -0.1255% | -1.0% |  |
| 2020-11-09 | PKw@2016-12-13 | PK | -0.00301 | 40.3% | -0.1213% | -1.0% |  |
| 2014-11-28 | EXXI@2007-08-01 | EXXI | -0.00327 | -36.7% | 0.1197% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: -104% of the gross P&L (12% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.27% against 1.36%).
- Against the market: long side 1.36% a year (Sharpe 0.65), short side 0.00% (Sharpe 0.00; positive = its names lagged the market); long share 100%. Raw: long 9.20%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.23% | 0.22 | 0.28 |
| mid | 75% | 1.01% | 0.69 | 0.35 |
| high | 9% | 0.12% | 0.06 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LL@2007-11-09 | LL | 0.075% | 5.5% | 1626 |
| WLT@2004-01-02 | WLT | 0.052% | 3.9% | 670 |
| GTLS@2006-07-26 | GTLS | 0.051% | 3.8% | 2264 |
| AMBA@2012-10-10 | AMBA | 0.051% | 3.7% | 655 |
| BCEI@2011-12-15 |  | 0.049% | 3.6% | 1372 |
| SCST@2004-01-02 | SAIA | 0.049% | 3.6% | 2162 |
| PENN@2004-01-02 | PENN | 0.048% | 3.5% | 1850 |
| MPWR@2004-11-19 | MPWR | 0.046% | 3.4% | 2441 |
| EXXI@2007-08-01 | EXXI | 0.044% | 3.3% | 733 |
| BTU@2017-04-04 | BTU | 0.043% | 3.2% | 459 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00257 | 146.0% | -0.3754% | -2.8% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00352 | 72.9% | 0.2564% | 1.9% |  |
| 2020-03-17 | CEIXw@2017-11-14 | CEIX | -0.00362 | 50.0% | -0.1810% | -1.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00142 | 121.7% | 0.1725% | 1.3% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00194 | -68.8% | 0.1336% | 1.0% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | 0.00369 | 36.0% | 0.1329% | 1.0% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00151 | -86.4% | 0.1301% | 1.0% | yes |
| 2020-03-18 | ATKR@2016-06-10 | ATKR | 0.00307 | -40.8% | -0.1253% | -0.9% |  |
| 2014-06-24 | VRTX@2004-01-02 | VRTX | -0.00309 | 40.4% | -0.1249% | -0.9% |  |
| 2020-03-09 | CDIS@2004-01-02 | HLX | 0.00280 | -44.3% | -0.1240% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.63 | 0.61 |

## Trials

Trials in this window, every evaluation counted: **1,850**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
