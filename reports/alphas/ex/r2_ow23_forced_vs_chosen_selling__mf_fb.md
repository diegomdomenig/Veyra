# r2_ow23_forced_vs_chosen_selling__mf_fb

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, forced sales minus forced purchases.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.60 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.48 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 19% / 2% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.59 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 2.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.67 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.59% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.50 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.24 | 0.17 |
| residual Sharpe after momentum and reversal | 0.60 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.49 |
| rank IC x 100 | 0.28 | 0.12 |
| IC t-stat | 2.59 | 1.41 |
| P&L t-stat, gross, unsmoothed | 0.67 | 0.49 |
| Sharpe, gross, best-net half-life | 0.49 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.49 | **0.60** | -0.08 | -0.02 | 0.04 |
| unsmoothed (h0) | 0.24 | 0.35 | -0.09 | -0.03 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.06 | -0.39 | 0.02 | 0.06 | -0.20 | -0.23 | 0.02 | -0.21 | 0.10 | 0.10 | 0.15 | 0.22 | 0.23 | -0.19 | 0.27 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.24 | -0.68% | 0.95% | 7.6% |
| 2 | -0.18 | 0.25 | -0.40% | 0.70% | 5.6% |
| 5 | -0.09 | 0.30 | -0.20% | 0.59% | 4.7% |
| 10 | -0.02 | 0.34 | -0.05% | 0.52% | 4.1% |
| 20 | 0.05 | 0.39 | 0.11% | 0.45% | 3.6% |
| 40 | 0.14 | 0.46 | 0.29% | 0.39% | 3.1% |
| 60 | 0.19 | 0.49 | 0.37% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.27 | 0.24 | 0.17 | 0.23 | 0.23 | 0.21 | 0.24 | 0.22 | 0.22 | 0.25 | 0.28 | 0.29 | 0.29 | 0.32 | 0.30 | 0.29 | 0.26 | 0.28 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | -0.04 | -0.47 | 0.13 | -0.67 | -0.04 | -0.47 |
| 2013 | 0.28 | -0.39 | -0.86 | -0.18 | -0.94 | -0.39 | -0.86 |
| 2014 | 0.40 | 1.79 | 1.34 | 1.07 | 0.31 | 1.79 | 1.34 |
| 2015 | -0.04 | 0.37 | -0.04 | 0.79 | 0.02 | 0.37 | -0.04 |
| 2016 | 0.73 | 0.69 | 0.28 | 1.07 | 0.35 | 0.69 | 0.28 |
| 2017 | 0.09 | 1.25 | 0.78 | 1.52 | 0.82 | 1.25 | 0.78 |
| 2018 | 0.36 | 0.12 | -0.28 | -0.26 | -0.88 | 0.12 | -0.28 |
| 2019 | 0.09 | 1.35 | 0.98 | 1.40 | 0.83 | 1.35 | 0.98 |
| 2020 | 0.54 | -1.84 | -2.11 | -2.82 | -3.25 | -1.84 | -2.11 |
| 2021 | 0.07 | 1.84 | 1.68 | 1.10 | 0.79 | 1.84 | 1.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.49

- Top 1% of name-days: 66% of the gross P&L (19% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.94% against 0.98%).
- Against the market: long side 0.33% a year (Sharpe 0.25), short side 0.59% (Sharpe 0.34; positive = its names lagged the market); long share 35%. Raw: long 8.19%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.23% | 0.22 | 0.33 |
| mid | 26% | 0.25% | 0.20 | 0.36 |
| high | 51% | 0.50% | 0.46 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTB@2004-01-02 |  | 0.053% | 5.4% | 2390 |
| OMCL@2004-01-02 | OMCL | 0.051% | 5.2% | 2517 |
| SSYS@2004-01-02 | SSYS | -0.046% | -4.7% | 2517 |
| OIS@2004-01-02 | OIS | 0.046% | 4.6% | 2075 |
| CLVS@2011-11-16 | CLVS | -0.045% | -4.6% | 1913 |
| PACB@2010-10-27 | PACB | -0.045% | -4.5% | 881 |
| WAL@2005-06-30 | WAL | 0.045% | 4.5% | 2517 |
| VRM@2020-06-09 | VRM | 0.044% | 4.5% | 149 |
| ARCT@2017-11-16 | ARCT | -0.043% | -4.3% | 357 |
| NBIX@2004-01-02 | NBIX | -0.042% | -4.3% | 2454 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00213 | 193.5% | 0.4115% | 4.2% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.00586 | -54.2% | 0.3176% | 3.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00108 | 230.9% | 0.2498% | 2.5% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00366 | 67.6% | -0.2476% | -2.5% |  |
| 2020-11-09 | ARCT@2017-11-16 | ARCT | -0.00538 | -45.4% | 0.2440% | 2.5% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.00352 | -68.8% | -0.2421% | -2.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00257 | 92.6% | -0.2377% | -2.4% |  |
| 2020-02-06 | UIS@2004-01-02 | UIS | 0.00469 | 45.9% | 0.2153% | 2.2% |  |
| 2021-01-07 | ARCT@2017-11-16 | ARCT | -0.00596 | 35.6% | -0.2123% | -2.2% |  |
| 2021-06-21 | RAVN@2004-01-02 | RAVN | -0.00414 | 49.3% | -0.2038% | -2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: 54% of the gross P&L (23% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.40% against 0.52%).
- Against the market: long side 0.34% a year (Sharpe 0.20), short side 0.09% (Sharpe 0.05; positive = its names lagged the market); long share 78%. Raw: long 8.21%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.19% | 0.14 | 0.33 |
| mid | 27% | 0.14% | 0.09 | 0.36 |
| high | 36% | 0.19% | 0.16 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.108% | 20.9% | 1595 |
| CLVS@2011-11-16 | CLVS | -0.100% | -19.3% | 1913 |
| SSYS@2004-01-02 | SSYS | -0.078% | -15.0% | 2517 |
| AVII@2004-01-02 | SRPT | 0.056% | 10.7% | 2328 |
| ENTA@2013-03-21 | ENTA | 0.055% | 10.5% | 1953 |
| AM@2014-11-05 | AM | -0.054% | -10.4% | 589 |
| CTB@2004-01-02 |  | 0.053% | 10.2% | 2390 |
| LXU@2004-01-02 | LXU | 0.049% | 9.5% | 1592 |
| CPA@2005-12-15 | CPA | -0.049% | -9.5% | 2517 |
| CDXS@2010-04-22 | CDXS | -0.049% | -9.4% | 756 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00487 | 193.5% | 0.9431% | 18.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00321 | 145.0% | 0.4651% | 9.0% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00443 | 92.5% | 0.4096% | 7.9% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00396 | 92.6% | -0.3667% | -7.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00141 | 230.9% | 0.3257% | 6.3% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00424 | -69.6% | -0.2952% | -5.7% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00491 | 59.9% | 0.2939% | 5.7% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00404 | 71.6% | 0.2889% | 5.6% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.00475 | -54.2% | 0.2573% | 5.0% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00351 | 72.4% | -0.2544% | -4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.20 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **26,588**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
