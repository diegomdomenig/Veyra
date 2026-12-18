# r2_pm1_resid_mom_beta__hir2

Main, only the half with high R^2 on market+industry.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.14 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.38 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -84% / 15% / 36% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 4.33 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0078 / 4.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 0.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.06 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.06 |
| residual Sharpe after momentum and reversal | 0.14 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.05 |
| rank IC x 100 | 0.46 | 0.49 |
| IC t-stat | 4.33 | 3.65 |
| P&L t-stat, gross, unsmoothed | 1.23 | 0.20 |
| Sharpe, gross, best-net half-life | 0.40 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.77 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.14** | 0.61 | -0.01 | 0.80 |
| unsmoothed (h0) | 0.38 | 0.11 | 0.70 | -0.01 | 0.84 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.11 | 0.02 | -0.02 | -0.06 | 0.83 | 0.01 | 0.42 | 0.14 | -0.37 | -0.39 | -0.23 | -0.29 | 0.30 | 0.77 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.38 | -0.47% | 1.51% | 12.0% |
| 2 | 0.08 | 0.36 | 0.26% | 0.72% | 5.7% |
| 5 | 0.12 | 0.35 | 0.41% | 0.51% | 4.1% |
| 10 | 0.14 | 0.34 | 0.46% | 0.41% | 3.3% |
| 20 | 0.16 | 0.34 | 0.51% | 0.35% | 2.8% |
| 40 | 0.19 | 0.36 | 0.59% | 0.31% | 2.4% |
| 60 | 0.22 | 0.40 | 0.68% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.44 | 0.45 | 0.43 | 0.44 | 0.44 | 0.45 | 0.45 | 0.44 | 0.44 | 0.44 | 0.43 | 0.40 | 0.40 | 0.40 | 0.40 | 0.40 | 0.41 | 0.42 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 0.37 | 0.14 | -0.01 | -0.68 | 0.37 | 0.14 |
| 2013 | 0.36 | 0.77 | 0.49 | 0.83 | -0.02 | 0.77 | 0.49 |
| 2014 | 0.35 | 0.79 | 0.50 | 0.56 | -0.23 | 0.79 | 0.50 |
| 2015 | 1.32 | 2.11 | 1.95 | 2.22 | 1.78 | 2.11 | 1.95 |
| 2016 | -0.01 | -1.39 | -1.56 | -1.02 | -1.57 | -1.39 | -1.56 |
| 2017 | 0.41 | 0.26 | 0.01 | 0.43 | -0.31 | 0.26 | 0.01 |
| 2018 | 0.72 | 0.30 | 0.09 | 0.75 | 0.18 | 0.30 | 0.09 |
| 2019 | -0.03 | -0.67 | -0.83 | -0.54 | -1.03 | -0.67 | -0.83 |
| 2020 | 0.50 | 0.31 | 0.19 | -0.04 | -0.33 | 0.31 | 0.19 |
| 2021 | 0.64 | 1.67 | 1.49 | 1.17 | 0.58 | 1.67 | 1.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: -84% of the gross P&L (15% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.15% against 1.22%).
- Against the market: long side 1.02% a year (Sharpe 0.57), short side 0.21% (Sharpe 0.08; positive = its names lagged the market); long share 83%. Raw: long 8.89%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.26% | 0.29 | 0.28 |
| mid | 51% | 0.62% | 0.47 | 0.34 |
| high | 28% | 0.34% | 0.20 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SCST@2004-01-02 | SAIA | 0.068% | 5.6% | 2517 |
| WLT@2004-01-02 | WLT | 0.064% | 5.3% | 670 |
| WAL@2005-06-30 | WAL | 0.058% | 4.8% | 2517 |
| MPWR@2004-11-19 | MPWR | 0.056% | 4.6% | 2517 |
| BCEI@2011-12-15 |  | 0.056% | 4.6% | 1374 |
| PDC@2004-01-05 | PES | -0.051% | -4.2% | 817 |
| ODFL@2004-01-02 | ODFL | 0.051% | 4.1% | 2517 |
| RNG@2013-09-27 | RNG | 0.048% | 3.9% | 1483 |
| EXXI@2007-08-01 | EXXI | 0.048% | 3.9% | 733 |
| NVDA@2004-01-02 | NVDA | 0.046% | 3.8% | 2483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00182 | 146.0% | -0.2656% | -2.2% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00320 | 69.2% | 0.2213% | 1.8% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00253 | 72.9% | 0.1840% | 1.5% |  |
| 2020-03-17 | CEIXw@2017-11-14 | CEIX | -0.00326 | 50.0% | -0.1631% | -1.3% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00183 | 76.2% | -0.1395% | -1.1% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | 0.00385 | 36.0% | 0.1385% | 1.1% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00154 | 85.2% | -0.1315% | -1.1% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00179 | 70.0% | 0.1254% | 1.0% |  |
| 2020-11-09 | PKw@2016-12-13 | PK | -0.00303 | 40.3% | -0.1220% | -1.0% |  |
| 2014-11-28 | EXXI@2007-08-01 | EXXI | -0.00325 | -36.7% | 0.1189% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: -115% of the gross P&L (12% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.21% against 1.30%).
- Against the market: long side 1.33% a year (Sharpe 0.63), short side -0.02% (Sharpe -0.01; positive = its names lagged the market); long share 102%. Raw: long 9.20%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.24% | 0.23 | 0.28 |
| mid | 74% | 0.95% | 0.65 | 0.35 |
| high | 8% | 0.10% | 0.05 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LL@2007-11-09 | LL | 0.078% | 6.0% | 1621 |
| SCST@2004-01-02 | SAIA | 0.071% | 5.5% | 2517 |
| WLT@2004-01-02 | WLT | 0.055% | 4.2% | 670 |
| GTLS@2006-07-26 | GTLS | 0.052% | 4.0% | 2233 |
| BCEI@2011-12-15 |  | 0.052% | 4.0% | 1374 |
| AMBA@2012-10-10 | AMBA | 0.050% | 3.9% | 651 |
| PENN@2004-01-02 | PENN | 0.050% | 3.8% | 1876 |
| MPWR@2004-11-19 | MPWR | 0.046% | 3.5% | 2442 |
| RDFN@2017-07-28 | RDFN | 0.045% | 3.5% | 479 |
| EXXI@2007-08-01 | EXXI | 0.045% | 3.5% | 733 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00251 | 146.0% | -0.3672% | -2.8% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00351 | 72.9% | 0.2555% | 2.0% |  |
| 2020-03-17 | CEIXw@2017-11-14 | CEIX | -0.00359 | 50.0% | -0.1795% | -1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00140 | 121.7% | 0.1700% | 1.3% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | 0.00368 | 36.0% | 0.1325% | 1.0% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00191 | -68.8% | 0.1315% | 1.0% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00152 | -86.4% | 0.1314% | 1.0% | yes |
| 2020-03-18 | ATKR@2016-06-10 | ATKR | 0.00317 | -40.8% | -0.1293% | -1.0% |  |
| 2017-06-27 | CBI@2004-01-02 | CBI | -0.00324 | 39.0% | -0.1266% | -1.0% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00200 | -62.3% | 0.1246% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.60 | 0.57 |

## Trials

Trials in this window, every evaluation counted: **7,786**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
