# r2_pr17_predicted_jump_premium__annual_q12_runup

As __annual_q12_w14 with window -14..-1: the run-up only.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.84 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.81 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 101% / 14% / 24% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 2.19 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 2.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.07 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / -0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.82 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.70 | 0.66 |
| residual Sharpe after momentum and reversal | 0.84 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.74 |
| rank IC x 100 | 0.23 | 0.25 |
| IC t-stat | 2.19 | 2.57 |
| P&L t-stat, gross, unsmoothed | 2.05 | 1.88 |
| Sharpe, gross, best-net half-life | 0.35 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.90 | **0.84** | -0.00 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.70 | 0.66 | -0.01 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.11 | -0.15 | 0.02 | 0.02 | 0.05 | -0.19 | 0.02 | -0.33 | 0.11 | 0.10 | 0.13 | 0.21 | 0.18 | -0.16 | 0.18 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.86 | 0.70 | -2.19% | 2.76% | 21.9% |
| 2 | -1.07 | 0.90 | -1.27% | 2.08% | 16.5% |
| 5 | -0.99 | 0.65 | -1.19% | 1.73% | 13.7% |
| 10 | -1.00 | 0.36 | -1.22% | 1.41% | 11.2% |
| 20 | -0.82 | 0.24 | -1.05% | 1.11% | 8.8% |
| 40 | -0.47 | 0.29 | -0.66% | 0.82% | 6.5% |
| 60 | -0.27 | 0.35 | -0.40% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.18 | 0.14 | 0.16 | 0.09 | 0.06 | -0.04 | -0.11 | -0.09 | -0.18 | -0.24 | -0.26 | -0.23 | -0.24 | -0.26 | -0.29 | -0.29 | -0.22 | -0.20 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 2.24 | 0.01 | 2.40 | -0.58 | -0.53 | -1.29 |
| 2013 | 0.16 | -0.50 | -3.26 | -0.48 | -4.05 | 1.28 | 0.46 |
| 2014 | 0.41 | -0.00 | -2.54 | -0.99 | -4.18 | 0.27 | -0.53 |
| 2015 | 0.44 | 0.68 | -1.50 | 0.83 | -2.07 | -0.03 | -0.67 |
| 2016 | 0.40 | 1.69 | -0.44 | 0.91 | -1.81 | 2.23 | 1.66 |
| 2017 | 0.04 | 1.06 | -1.08 | 0.75 | -1.97 | -0.97 | -1.66 |
| 2018 | -0.25 | -0.28 | -2.43 | -0.65 | -3.45 | -0.97 | -1.70 |
| 2019 | 0.04 | 0.85 | -1.22 | 1.19 | -1.46 | -0.71 | -1.39 |
| 2020 | 0.26 | 2.34 | 1.06 | 1.99 | 0.33 | -0.17 | -0.68 |
| 2021 | 0.30 | -0.04 | -1.73 | -0.03 | -2.38 | 2.18 | 1.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.90

- Top 1% of name-days: 101% of the gross P&L (14% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 0.91% against 1.07%).
- Against the market: long side 1.05% a year (Sharpe 0.98), short side 0.03% (Sharpe 0.05; positive = its names lagged the market); long share 97%. Raw: long 8.91%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.50% | 0.60 | 0.32 |
| mid | 40% | 0.43% | 0.56 | 0.33 |
| high | 13% | 0.14% | 0.22 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.051% | -4.8% | 2420 |
| ITCI@2014-01-31 | ITCI | 0.042% | 3.9% | 1412 |
| VNDA@2006-04-12 | VNDA | 0.039% | 3.6% | 2098 |
| PLAY@2014-10-10 | PLAY | 0.039% | 3.6% | 1391 |
| AL@2011-04-19 | AL | 0.033% | 3.1% | 2271 |
| SYNA@2004-01-02 | SYNA | 0.032% | 3.0% | 2517 |
| HA@2004-01-02 | HA | 0.031% | 2.9% | 2370 |
| VSTO@2015-02-10 | VSTO | 0.031% | 2.9% | 1308 |
| NFLX@2004-01-02 | NFLX | 0.030% | 2.8% | 2517 |
| VECO@2004-01-02 | VECO | 0.030% | 2.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00213 | 193.5% | 0.4122% | 3.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00271 | 146.0% | 0.3952% | 3.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00133 | 171.6% | 0.2275% | 2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 230.9% | 0.2177% | 2.0% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00266 | 78.7% | 0.2094% | 2.0% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00244 | 76.6% | 0.1871% | 1.8% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00194 | -82.8% | -0.1606% | -1.5% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00169 | 92.4% | 0.1558% | 1.5% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | 0.00270 | 57.1% | 0.1543% | 1.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00136 | 112.2% | 0.1528% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.70

- Top 1% of name-days: 108% of the gross P&L (14% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 0.72% against 0.82%).
- Against the market: long side 0.92% a year (Sharpe 0.81), short side -0.10% (Sharpe -0.15; positive = its names lagged the market); long share 112%. Raw: long 8.78%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.30% | 0.36 | 0.32 |
| mid | 42% | 0.35% | 0.44 | 0.33 |
| high | 21% | 0.17% | 0.26 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.060% | 7.3% | 1412 |
| TDSC@2004-01-02 | DDD | -0.054% | -6.6% | 2420 |
| AL@2011-04-19 | AL | 0.046% | 5.7% | 2271 |
| RRGB@2004-01-02 | RRGB | -0.040% | -4.9% | 2517 |
| SYNA@2004-01-02 | SYNA | 0.034% | 4.1% | 2517 |
| LE@2014-04-07 | LE | 0.033% | 4.1% | 1518 |
| HA@2004-01-02 | HA | 0.032% | 3.9% | 2370 |
| ADNT@2016-10-31 | ADNT | 0.032% | 3.9% | 865 |
| SPWRA@2008-09-30 | SPWR | 0.031% | 3.8% | 2331 |
| CYTK@2004-04-29 | CYTK | -0.030% | -3.7% | 972 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00267 | 193.5% | 0.5174% | 6.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00258 | 146.0% | 0.3771% | 4.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00145 | 230.9% | 0.3347% | 4.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00134 | 171.6% | 0.2297% | 2.8% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00247 | 86.9% | 0.2145% | 2.6% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00260 | 76.6% | 0.1989% | 2.4% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00214 | 78.7% | 0.1688% | 2.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00135 | 124.5% | -0.1681% | -2.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00120 | 130.0% | 0.1565% | 1.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00139 | 112.2% | 0.1558% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.17 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **6,652**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
