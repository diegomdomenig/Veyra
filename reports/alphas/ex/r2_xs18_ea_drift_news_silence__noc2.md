# r2_xs18_ea_drift_news_silence__noc2

SEC seasonal surprise S (mean cross-sectional z of a new eps_sue / revenue_sue, release-dated) from two sessions after the release, times 1 + 2 NOC (the consensus term only, stronger); decayed over 40 sessions.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.26 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.59 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -94% / 15% / 3% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.73 |
| IC t-stat (Newey-West, 10 lags) | 5.15 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0056 / 4.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.37% / 0.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.33 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.33 | 0.29 |
| residual Sharpe after momentum and reversal | 0.26 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.41 |
| rank IC x 100 | 0.41 | 0.51 |
| IC t-stat | 5.15 | 5.39 |
| P&L t-stat, gross, unsmoothed | 1.03 | 0.94 |
| Sharpe, gross, best-net half-life | 0.50 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.50 | **0.26** | 0.49 | 0.04 | 0.60 |
| unsmoothed (h0) | 0.33 | 0.05 | 0.46 | 0.04 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.17 | 0.17 | 0.05 | -0.04 | 0.07 | 0.69 | -0.08 | 0.46 | 0.11 | -0.42 | -0.40 | -0.22 | -0.29 | 0.54 | 0.72 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 0.33 | -1.43% | 2.18% | 17.3% |
| 2 | -0.22 | 0.34 | -0.64% | 1.41% | 11.2% |
| 5 | -0.05 | 0.38 | -0.14% | 0.96% | 7.7% |
| 10 | 0.10 | 0.42 | 0.27% | 0.66% | 5.2% |
| 20 | 0.21 | 0.47 | 0.60% | 0.48% | 3.8% |
| 40 | 0.27 | 0.49 | 0.79% | 0.38% | 3.0% |
| 60 | 0.30 | 0.50 | 0.85% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.41 | 0.42 | 0.43 | 0.43 | 0.45 | 0.44 | 0.41 | 0.40 | 0.41 | 0.43 | 0.40 | 0.37 | 0.37 | 0.35 | 0.35 | 0.35 | 0.32 | 0.33 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.49 | 0.19 | 1.79 | 0.41 | 0.49 | 0.19 |
| 2013 | -0.08 | -1.20 | -1.63 | -1.74 | -3.20 | -1.20 | -1.63 |
| 2014 | 0.34 | 1.49 | 1.06 | 0.62 | -0.90 | 1.49 | 1.06 |
| 2015 | 0.77 | 1.76 | 1.53 | 1.39 | 0.49 | 1.76 | 1.53 |
| 2016 | 0.26 | -1.24 | -1.44 | -1.75 | -2.66 | -1.24 | -1.44 |
| 2017 | 0.74 | 1.42 | 1.15 | 2.14 | 1.10 | 1.42 | 1.15 |
| 2018 | 0.72 | 1.52 | 1.25 | 1.12 | -0.09 | 1.52 | 1.25 |
| 2019 | 0.29 | -0.47 | -0.70 | -0.16 | -1.10 | -0.47 | -0.70 |
| 2020 | 0.17 | 0.79 | 0.67 | 0.19 | -0.22 | 0.79 | 0.67 |
| 2021 | 0.75 | 0.70 | 0.53 | 0.41 | -0.25 | 0.70 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.50

- Top 1% of name-days: -94% of the gross P&L (15% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.67% against 1.44%).
- Against the market: long side 1.37% a year (Sharpe 0.70), short side 0.06% (Sharpe 0.04; positive = its names lagged the market); long share 96%. Raw: long 9.24%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.43% | 0.41 | 0.31 |
| mid | 49% | 0.71% | 0.54 | 0.34 |
| high | 21% | 0.30% | 0.20 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.113% | -7.9% | 2257 |
| STRP@2013-08-01 |  | -0.067% | -4.6% | 556 |
| DXCM@2005-04-14 | DXCM | 0.061% | 4.2% | 2430 |
| VEEV@2013-10-16 | VEEV | 0.051% | 3.6% | 1784 |
| XON@2013-08-08 |  | 0.051% | 3.6% | 1331 |
| DVAX@2004-02-19 | DVAX | 0.050% | 3.5% | 986 |
| FTNT@2009-11-18 | FTNT | 0.048% | 3.3% | 2372 |
| NVAX@2004-01-02 | NVAX | -0.047% | -3.3% | 919 |
| EPAM@2012-02-08 | EPAM | 0.047% | 3.2% | 2048 |
| IPOA@2017-09-29 | SPCE | -0.045% | -3.1% | 535 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00124 | 295.4% | -0.3668% | -2.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00248 | 134.8% | -0.3341% | -2.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00405 | 68.6% | -0.2781% | -1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00174 | 151.2% | -0.2637% | -1.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00249 | 92.7% | -0.2307% | -1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00213 | 103.9% | -0.2210% | -1.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00195 | 112.2% | -0.2188% | -1.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00187 | 108.0% | -0.2020% | -1.4% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00289 | -69.4% | -0.2008% | -1.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00203 | -84.5% | 0.1713% | 1.2% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: -103% of the gross P&L (19% of the absolute contributions); top 10 names: -42%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.20% against 1.00%).
- Against the market: long side 1.35% a year (Sharpe 0.58), short side -0.40% (Sharpe -0.19; positive = its names lagged the market); long share 142%. Raw: long 9.23%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 0.86% | 0.67 | 0.31 |
| mid | -11% | -0.11% | -0.08 | 0.33 |
| high | 24% | 0.24% | 0.15 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.166% | -16.7% | 1294 |
| STRP@2013-08-01 | STRP | -0.128% | -12.9% | 347 |
| CVM@2004-01-02 | CVM | 0.115% | 11.5% | 312 |
| URBN@2004-01-02 | URBN | -0.088% | -8.9% | 1580 |
| KNDI@2008-03-18 | KNDI | -0.087% | -8.7% | 626 |
| DBRN@2004-01-02 | ASNA | -0.077% | -7.7% | 786 |
| QSC@2004-01-02 |  | 0.071% | 7.2% | 384 |
| ADBE@2004-01-02 | ADBE | 0.064% | 6.5% | 1601 |
| APPY@2007-08-28 | RIOT | -0.063% | -6.3% | 199 |
| PRGS@2004-01-02 | PRGS | -0.061% | -6.2% | 1600 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00471 | 151.2% | -0.7123% | -7.2% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.03018 | 22.9% | 0.6921% | 7.0% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00734 | 72.5% | -0.5324% | -5.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00321 | 134.8% | -0.4332% | -4.4% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.02104 | 20.1% | 0.4219% | 4.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00453 | 92.7% | -0.4198% | -4.2% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.02762 | 14.1% | -0.3883% | -3.9% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.01366 | 28.1% | -0.3836% | -3.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00361 | 98.0% | 0.3537% | 3.6% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00675 | 51.1% | -0.3449% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.34 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **27,456**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
