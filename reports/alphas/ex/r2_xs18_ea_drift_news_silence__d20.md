# r2_xs18_ea_drift_news_silence__d20

As main, decayed over 20 sessions.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.31 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.60 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -83% / 15% / 6% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.60 |
| IC t-stat (Newey-West, 10 lags) | 4.77 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0058 / 3.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.87% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.50% / -0.00% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.34 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.08 | 0.10 |
| residual Sharpe after momentum and reversal | 0.31 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.39 |
| rank IC x 100 | 0.30 | 0.29 |
| IC t-stat | 4.77 | 3.98 |
| P&L t-stat, gross, unsmoothed | 0.25 | 0.33 |
| Sharpe, gross, best-net half-life | 0.52 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.52 | **0.31** | 0.49 | 0.04 | 0.61 |
| unsmoothed (h0) | 0.08 | -0.14 | 0.41 | 0.01 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.18 | 0.18 | 0.04 | -0.04 | 0.06 | 0.69 | -0.07 | 0.45 | 0.12 | -0.41 | -0.41 | -0.22 | -0.29 | 0.53 | 0.72 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | 0.08 | -3.84% | 3.87% | 30.7% |
| 2 | -0.59 | 0.15 | -2.05% | 2.34% | 18.6% |
| 5 | -0.24 | 0.33 | -0.72% | 1.46% | 11.6% |
| 10 | 0.02 | 0.44 | 0.06% | 0.91% | 7.2% |
| 20 | 0.19 | 0.49 | 0.53% | 0.60% | 4.8% |
| 40 | 0.27 | 0.52 | 0.78% | 0.44% | 3.5% |
| 60 | 0.30 | 0.52 | 0.87% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.23 | 0.22 | 0.25 | 0.25 | 0.27 | 0.29 | 0.28 | 0.29 | 0.26 | 0.24 | 0.21 | 0.20 | 0.20 | 0.23 | 0.25 | 0.26 | 0.24 | 0.25 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 0.39 | 0.05 | -0.14 | -1.55 | 0.39 | 0.05 |
| 2013 | 0.04 | -0.93 | -1.40 | -0.42 | -2.28 | -0.93 | -1.40 |
| 2014 | 0.10 | 1.43 | 0.95 | -1.62 | -3.37 | 1.43 | 0.95 |
| 2015 | 0.50 | 1.71 | 1.46 | 1.38 | 0.19 | 1.71 | 1.46 |
| 2016 | 0.18 | -1.29 | -1.52 | -0.95 | -2.29 | -1.29 | -1.52 |
| 2017 | 0.80 | 1.53 | 1.25 | 2.15 | 0.93 | 1.53 | 1.25 |
| 2018 | 0.50 | 1.57 | 1.27 | 1.72 | 0.24 | 1.57 | 1.27 |
| 2019 | 0.40 | -0.62 | -0.87 | -1.18 | -2.24 | -0.62 | -0.87 |
| 2020 | -0.10 | 0.71 | 0.58 | -0.57 | -1.21 | 0.71 | 0.58 |
| 2021 | 0.65 | 1.10 | 0.91 | 0.55 | -0.33 | 1.10 | 0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.52

- Top 1% of name-days: -83% of the gross P&L (15% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.68% against 1.51%).
- Against the market: long side 1.50% a year (Sharpe 0.75), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 9.36%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.39% | 0.36 | 0.32 |
| mid | 52% | 0.79% | 0.58 | 0.34 |
| high | 22% | 0.32% | 0.23 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.070% | -4.6% | 919 |
| DVAX@2004-02-19 | DVAX | 0.063% | 4.2% | 986 |
| DXCM@2005-04-14 | DXCM | 0.056% | 3.7% | 2430 |
| GME@2004-01-02 | GME | -0.055% | -3.7% | 2257 |
| KNDI@2008-03-18 | KNDI | -0.054% | -3.6% | 934 |
| EPAM@2012-02-08 | EPAM | 0.051% | 3.4% | 2048 |
| FTNT@2009-11-18 | FTNT | 0.048% | 3.2% | 2372 |
| SQ@2015-11-19 | SQ | 0.047% | 3.1% | 1172 |
| SGMS@2004-01-02 | SGMS | -0.046% | -3.1% | 2517 |
| EXPI@2018-05-21 | EXPI | 0.046% | 3.0% | 286 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00592 | 68.6% | -0.4061% | -2.7% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00403 | 59.9% | -0.2411% | -1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00157 | 151.2% | -0.2378% | -1.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00238 | 98.0% | 0.2328% | 1.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00273 | -84.5% | 0.2306% | 1.5% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00078 | 295.4% | -0.2304% | -1.5% |  |
| 2017-12-13 | TACX@2004-01-27 | HMNY | -0.00660 | -32.6% | 0.2155% | 1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00175 | 121.7% | -0.2134% | -1.4% |  |
| 2014-06-10 | RCPT@2013-05-09 | RCPT | 0.00566 | 36.8% | 0.2080% | 1.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00182 | 108.0% | -0.1962% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.08

- Top 1% of name-days: -413% of the gross P&L (26% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.49% against 0.29%).
- Against the market: long side 0.59% a year (Sharpe 0.17), short side -0.31% (Sharpe -0.10; positive = its names lagged the market); long share 216%. Raw: long 8.46%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 372% | 1.06% | 0.49 | 0.30 |
| mid | -178% | -0.51% | -0.22 | 0.32 |
| high | -94% | -0.27% | -0.12 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RHAT@2004-01-02 |  | 0.230% | 80.6% | 615 |
| URBN@2004-01-02 | URBN | -0.224% | -78.4% | 750 |
| MU@2004-01-02 | MU | -0.177% | -61.8% | 802 |
| ADBE@2004-01-02 | ADBE | 0.177% | 61.8% | 801 |
| APPY@2007-08-28 | RIOT | -0.173% | -60.6% | 124 |
| JBL@2004-01-02 | JBL | 0.169% | 59.2% | 804 |
| ORCL@2004-01-02 | ORCL | -0.164% | -57.4% | 808 |
| RAD@2004-01-02 | RAD | -0.160% | -56.1% | 435 |
| XBIT@2015-04-15 | XBIT | 0.139% | 48.7% | 80 |
| RSC@2004-01-02 | REX | 0.135% | 47.3% | 484 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.05797 | 20.1% | 1.1624% | 40.7% |  |
| 2020-04-07 | PVH@2004-01-02 | PVH | -0.05205 | 17.7% | -0.9202% | -32.2% |  |
| 2020-12-22 | SPWH@2014-04-17 | SPWH | 0.02083 | 39.6% | 0.8248% | 28.9% |  |
| 2020-07-15 | PLAY@2014-10-10 | PLAY | 0.04372 | 18.3% | 0.7989% | 28.0% |  |
| 2020-04-06 | URBN@2004-01-02 | URBN | -0.03946 | 20.0% | -0.7910% | -27.7% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01085 | 72.5% | -0.7868% | -27.5% |  |
| 2014-09-29 | TIBX@2004-01-02 | TIBX | -0.03655 | 21.2% | -0.7756% | -27.2% |  |
| 2015-01-15 | CUDA@2013-11-06 | CUDA | 0.09141 | -8.4% | -0.7694% | -26.9% |  |
| 2020-04-17 | PVH@2004-01-02 | PVH | -0.06326 | 12.1% | -0.7647% | -26.8% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | -0.01411 | 50.7% | -0.7154% | -25.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.32 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **26,574**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
