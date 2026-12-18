# r2_fl49_shelf_runup_hazard__auto

FL49 shelf run-up hazard: minus Open x max(U, 0); Open = the firm's latest non-automatic shelf (S-3, F-3, known by 15:30) known in the last 252 sessions with no offering prospectus (424B2/4/5, no note programmes) known since; U = z over the universe of the industry-adjusted log return over the 63 sessions to t-1; others 0, sessions with no live name NaN; automatic shelves (S-3ASR, F-3ASR) filed in the last 1,095 days (755 sessions) with no offering since also count as open.

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -72% / 18% / -46% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.11 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.54 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.49 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.06% / 0.65% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.48 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.48 |
| residual Sharpe after momentum and reversal | 0.51 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.50 |
| rank IC x 100 | -0.02 | -0.20 |
| IC t-stat | -0.11 | -1.74 |
| P&L t-stat, gross, unsmoothed | 1.54 | 1.44 |
| Sharpe, gross, best-net half-life | 0.42 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.03 |
| best-net half-life | 5 | 5 |
| style R² | 0.32 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.56 | **0.51** | -0.16 | 0.18 | 0.33 |
| unsmoothed (h0) | 0.56 | 0.51 | -0.16 | 0.18 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.21 | -0.04 | -0.07 | 0.06 | 0.14 | -0.44 | -0.17 | -0.06 | -0.26 | 0.17 | 0.21 | 0.22 | 0.12 | -0.11 | 0.32 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.56 | -0.85% | 1.57% | 12.4% |
| 2 | -0.13 | 0.48 | -0.22% | 0.78% | 6.2% |
| 5 | -0.06 | 0.42 | -0.10% | 0.55% | 4.4% |
| 10 | -0.09 | 0.33 | -0.15% | 0.44% | 3.5% |
| 20 | -0.17 | 0.22 | -0.27% | 0.36% | 2.9% |
| 40 | -0.25 | 0.12 | -0.37% | 0.31% | 2.4% |
| 60 | -0.29 | 0.08 | -0.42% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.06 | -0.02 | -0.04 | -0.07 | -0.07 | -0.07 | -0.06 | -0.04 | -0.03 | -0.02 | 0.01 | -0.00 | 0.05 | 0.04 | -0.04 | -0.03 | -0.04 | -0.07 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | 0.44 | -0.83 | 0.44 | -0.83 | 0.45 | -0.09 |
| 2013 | -0.26 | -0.68 | -2.37 | -0.68 | -2.37 | -1.57 | -2.29 |
| 2014 | 0.75 | 0.54 | -0.87 | 0.54 | -0.87 | 0.46 | -0.15 |
| 2015 | 0.13 | -0.93 | -2.05 | -0.93 | -2.05 | -0.80 | -1.27 |
| 2016 | -0.17 | 1.05 | -0.26 | 1.05 | -0.26 | 1.70 | 1.09 |
| 2017 | 0.06 | 0.48 | -0.83 | 0.48 | -0.83 | 0.90 | 0.31 |
| 2018 | -0.39 | -0.65 | -2.03 | -0.65 | -2.03 | 0.02 | -0.57 |
| 2019 | 0.38 | 0.51 | -0.57 | 0.51 | -0.57 | 0.89 | 0.38 |
| 2020 | -0.35 | 2.09 | 1.46 | 2.09 | 1.46 | 1.23 | 0.92 |
| 2021 | -0.09 | 0.75 | -0.24 | 0.75 | -0.24 | 0.12 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.56

- Top 1% of name-days: -72% of the gross P&L (18% of the absolute contributions); top 10 names: -46%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.04% against 0.97%).
- Against the market: long side 0.12% a year (Sharpe 0.12), short side 0.86% (Sharpe 0.45; positive = its names lagged the market); long share 12%. Raw: long 7.98%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 0.80% | 0.91 | 0.26 |
| mid | -17% | -0.17% | -0.18 | 0.33 |
| high | 35% | 0.34% | 0.36 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLL@2004-01-02 | WLL | -0.064% | -6.6% | 2077 |
| DY@2004-01-02 | DY | -0.062% | -6.4% | 2517 |
| DXCM@2005-04-14 | DXCM | -0.061% | -6.3% | 2517 |
| TTD@2016-09-21 | TTD | -0.061% | -6.3% | 1028 |
| ITCI@2014-01-31 | ITCI | -0.060% | -6.2% | 1553 |
| LCC@2005-09-27 | AAL | 0.056% | 5.8% | 2516 |
| MASI@2007-08-08 | MASI | -0.053% | -5.5% | 2517 |
| LULU@2007-07-30 | LULU | -0.048% | -4.9% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.046% | -4.7% | 985 |
| CLVS@2011-11-16 | CLVS | -0.045% | -4.6% | 1871 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00280 | 193.5% | -0.5415% | -5.6% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00292 | 64.4% | -0.1877% | -1.9% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.00249 | -74.4% | 0.1850% | 1.9% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00226 | 79.9% | -0.1807% | -1.9% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.00294 | 59.0% | -0.1732% | -1.8% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00240 | 70.5% | -0.1693% | -1.7% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | -0.00259 | 65.4% | -0.1692% | -1.7% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00270 | 62.5% | -0.1691% | -1.7% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | -0.00272 | 61.9% | -0.1683% | -1.7% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | -0.00235 | 67.1% | -0.1579% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | -0.22 | -0.30 |

## Trials

Trials in this window, every evaluation counted: **49,268**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
