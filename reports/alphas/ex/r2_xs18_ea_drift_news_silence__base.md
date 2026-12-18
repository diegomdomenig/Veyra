# r2_xs18_ea_drift_news_silence__base

SEC seasonal surprise S (mean cross-sectional z of a new eps_sue / revenue_sue, release-dated) from two sessions after the release, no multiplier (the base: plain SUE drift), decayed over 40 sessions.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.23 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.55 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -100% / 15% / 9% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.74 |
| IC t-stat (Newey-West, 10 lags) | 5.08 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0055 / 4.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.81% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.40% / -0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.31 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.27 | 0.22 |
| residual Sharpe after momentum and reversal | 0.23 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.38 |
| rank IC x 100 | 0.42 | 0.51 |
| IC t-stat | 5.08 | 5.30 |
| P&L t-stat, gross, unsmoothed | 0.84 | 0.71 |
| Sharpe, gross, best-net half-life | 0.48 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.74 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.23** | 0.50 | 0.04 | 0.61 |
| unsmoothed (h0) | 0.27 | -0.04 | 0.47 | 0.03 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.17 | 0.18 | 0.04 | -0.05 | 0.06 | 0.70 | -0.07 | 0.47 | 0.11 | -0.42 | -0.41 | -0.23 | -0.30 | 0.54 | 0.74 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.27 | -1.63% | 2.17% | 17.3% |
| 2 | -0.24 | 0.32 | -0.72% | 1.40% | 11.1% |
| 5 | -0.06 | 0.37 | -0.16% | 0.96% | 7.6% |
| 10 | 0.09 | 0.40 | 0.25% | 0.66% | 5.2% |
| 20 | 0.19 | 0.44 | 0.55% | 0.47% | 3.8% |
| 40 | 0.25 | 0.46 | 0.73% | 0.37% | 3.0% |
| 60 | 0.28 | 0.48 | 0.81% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.42 | 0.43 | 0.42 | 0.43 | 0.44 | 0.40 | 0.40 | 0.39 | 0.40 | 0.42 | 0.40 | 0.38 | 0.37 | 0.34 | 0.35 | 0.34 | 0.31 | 0.32 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.50 | 0.20 | 1.28 | -0.08 | 0.50 | 0.20 |
| 2013 | -0.14 | -1.18 | -1.60 | -1.81 | -3.28 | -1.18 | -1.60 |
| 2014 | 0.43 | 1.68 | 1.23 | 0.33 | -1.25 | 1.68 | 1.23 |
| 2015 | 0.78 | 1.65 | 1.43 | 1.27 | 0.36 | 1.65 | 1.43 |
| 2016 | 0.19 | -1.44 | -1.64 | -1.92 | -2.84 | -1.44 | -1.64 |
| 2017 | 0.77 | 1.28 | 1.02 | 2.09 | 1.02 | 1.28 | 1.02 |
| 2018 | 0.64 | 1.51 | 1.25 | 0.97 | -0.26 | 1.51 | 1.25 |
| 2019 | 0.36 | -0.47 | -0.69 | -0.01 | -0.93 | -0.47 | -0.69 |
| 2020 | 0.30 | 0.86 | 0.74 | 0.14 | -0.27 | 0.86 | 0.74 |
| 2021 | 0.78 | 0.67 | 0.50 | 0.67 | -0.05 | 0.67 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: -100% of the gross P&L (15% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.60% against 1.40%).
- Against the market: long side 1.40% a year (Sharpe 0.69), short side -0.02% (Sharpe -0.01; positive = its names lagged the market); long share 101%. Raw: long 9.27%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.31% | 0.31 | 0.30 |
| mid | 57% | 0.79% | 0.59 | 0.34 |
| high | 21% | 0.29% | 0.18 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.122% | -8.7% | 2257 |
| DXCM@2005-04-14 | DXCM | 0.061% | 4.4% | 2430 |
| NVAX@2004-01-02 | NVAX | -0.053% | -3.8% | 919 |
| STRP@2013-08-01 |  | -0.053% | -3.8% | 556 |
| VEEV@2013-10-16 | VEEV | 0.051% | 3.7% | 1784 |
| EPAM@2012-02-08 | EPAM | 0.050% | 3.6% | 2048 |
| DVAX@2004-02-19 | DVAX | 0.048% | 3.5% | 986 |
| HUBS@2014-10-09 | HUBS | 0.047% | 3.4% | 1547 |
| FTNT@2009-11-18 | FTNT | 0.047% | 3.4% | 2372 |
| SQ@2015-11-19 | SQ | 0.045% | 3.2% | 1172 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00267 | 134.8% | -0.3601% | -2.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00268 | 92.7% | -0.2489% | -1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00158 | 151.2% | -0.2394% | -1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00227 | 103.9% | -0.2356% | -1.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00190 | 108.0% | -0.2049% | -1.5% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00272 | -69.4% | -0.1885% | -1.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00273 | 68.6% | -0.1873% | -1.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00215 | -84.5% | 0.1815% | 1.3% | yes |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00265 | 67.9% | -0.1802% | -1.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00179 | 98.0% | 0.1753% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: -142% of the gross P&L (19% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.97% against 0.80%).
- Against the market: long side 1.29% a year (Sharpe 0.55), short side -0.52% (Sharpe -0.25; positive = its names lagged the market); long share 168%. Raw: long 9.16%, short -8.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | 0.70% | 0.57 | 0.30 |
| mid | -15% | -0.12% | -0.08 | 0.33 |
| high | 27% | 0.22% | 0.13 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.161% | -20.1% | 1294 |
| STRP@2013-08-01 | STRP | -0.113% | -14.1% | 347 |
| CVM@2004-01-02 | CVM | 0.094% | 11.8% | 312 |
| DBRN@2004-01-02 | ASNA | -0.075% | -9.4% | 786 |
| QSC@2004-01-02 |  | 0.066% | 8.3% | 384 |
| PRGS@2004-01-02 | PRGS | -0.064% | -8.0% | 1600 |
| TSRO@2012-06-28 | TSRO | -0.063% | -7.9% | 880 |
| BBBY@2004-01-02 | BBBY | -0.062% | -7.8% | 1408 |
| AXSM@2015-11-19 | AXSM | -0.061% | -7.6% | 435 |
| ADBE@2004-01-02 | ADBE | 0.060% | 7.5% | 1601 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00429 | 151.2% | -0.6489% | -8.1% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.01952 | 22.9% | 0.4477% | 5.6% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.02889 | 14.1% | -0.4062% | -5.1% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.02025 | 20.1% | 0.4060% | 5.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00355 | 108.0% | -0.3837% | -4.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00406 | 92.7% | -0.3767% | -4.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00362 | 98.0% | 0.3551% | 4.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00263 | 134.8% | -0.3548% | -4.4% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00612 | 57.4% | -0.3511% | -4.4% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00675 | 51.1% | -0.3450% | -4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.37 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **26,112**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
