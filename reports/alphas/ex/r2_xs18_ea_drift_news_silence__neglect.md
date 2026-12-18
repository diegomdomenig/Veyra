# r2_xs18_ea_drift_news_silence__neglect

SEC seasonal surprise S (mean cross-sectional z of a new eps_sue / revenue_sue, release-dated) from two sessions after the release, times 1 + the share of the name's previous (up to 4, within 504 sessions) releases that were silent (structural neglect); decayed over 40 sessions.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.23 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.56 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -104% / 15% / 2% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.70 |
| IC t-stat (Newey-West, 10 lags) | 4.95 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 4.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.80% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / 0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.30 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.26 | 0.20 |
| residual Sharpe after momentum and reversal | 0.23 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.37 |
| rank IC x 100 | 0.41 | 0.50 |
| IC t-stat | 4.95 | 5.17 |
| P&L t-stat, gross, unsmoothed | 0.80 | 0.65 |
| Sharpe, gross, best-net half-life | 0.48 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.23** | 0.50 | 0.04 | 0.61 |
| unsmoothed (h0) | 0.26 | -0.06 | 0.46 | 0.03 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.17 | 0.18 | 0.04 | -0.05 | 0.07 | 0.70 | -0.07 | 0.47 | 0.11 | -0.42 | -0.41 | -0.23 | -0.29 | 0.54 | 0.73 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.26 | -1.67% | 2.18% | 17.3% |
| 2 | -0.26 | 0.31 | -0.75% | 1.40% | 11.1% |
| 5 | -0.07 | 0.36 | -0.19% | 0.96% | 7.6% |
| 10 | 0.08 | 0.40 | 0.22% | 0.66% | 5.2% |
| 20 | 0.18 | 0.44 | 0.52% | 0.47% | 3.8% |
| 40 | 0.25 | 0.47 | 0.72% | 0.37% | 3.0% |
| 60 | 0.28 | 0.48 | 0.80% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.41 | 0.43 | 0.43 | 0.44 | 0.44 | 0.41 | 0.40 | 0.41 | 0.42 | 0.43 | 0.39 | 0.37 | 0.36 | 0.35 | 0.36 | 0.34 | 0.32 | 0.33 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.53 | 0.22 | 1.24 | -0.13 | 0.53 | 0.22 |
| 2013 | -0.11 | -1.13 | -1.55 | -1.77 | -3.23 | -1.13 | -1.55 |
| 2014 | 0.40 | 1.81 | 1.36 | 0.32 | -1.29 | 1.81 | 1.36 |
| 2015 | 0.71 | 1.61 | 1.39 | 1.24 | 0.32 | 1.61 | 1.39 |
| 2016 | 0.20 | -1.43 | -1.63 | -1.84 | -2.77 | -1.43 | -1.63 |
| 2017 | 0.82 | 1.29 | 1.03 | 2.04 | 0.97 | 1.29 | 1.03 |
| 2018 | 0.59 | 1.50 | 1.22 | 0.82 | -0.43 | 1.50 | 1.22 |
| 2019 | 0.33 | -0.60 | -0.83 | -0.08 | -1.02 | -0.60 | -0.83 |
| 2020 | 0.26 | 0.87 | 0.75 | 0.18 | -0.23 | 0.87 | 0.75 |
| 2021 | 0.76 | 0.72 | 0.54 | 0.65 | -0.08 | 0.72 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: -104% of the gross P&L (15% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.58% against 1.38%).
- Against the market: long side 1.32% a year (Sharpe 0.67), short side 0.05% (Sharpe 0.04; positive = its names lagged the market); long share 96%. Raw: long 9.19%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.33% | 0.32 | 0.31 |
| mid | 55% | 0.76% | 0.56 | 0.34 |
| high | 21% | 0.29% | 0.19 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.118% | -8.5% | 2257 |
| STRP@2013-08-01 |  | -0.058% | -4.2% | 556 |
| DVAX@2004-02-19 | DVAX | 0.058% | 4.2% | 986 |
| NVAX@2004-01-02 | NVAX | -0.057% | -4.1% | 919 |
| DXCM@2005-04-14 | DXCM | 0.057% | 4.1% | 2430 |
| EPAM@2012-02-08 | EPAM | 0.051% | 3.7% | 2048 |
| VEEV@2013-10-16 | VEEV | 0.050% | 3.6% | 1784 |
| SGMS@2004-01-02 | SGMS | -0.047% | -3.4% | 2517 |
| FTNT@2009-11-18 | FTNT | 0.045% | 3.3% | 2372 |
| HUBS@2014-10-09 | HUBS | 0.045% | 3.2% | 1547 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00256 | 134.8% | -0.3453% | -2.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00159 | 151.2% | -0.2399% | -1.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00258 | 92.7% | -0.2389% | -1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00077 | 295.4% | -0.2289% | -1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00218 | 103.9% | -0.2267% | -1.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00190 | 108.0% | -0.2049% | -1.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00238 | -84.5% | 0.2015% | 1.5% | yes |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00270 | -69.4% | -0.1870% | -1.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00264 | 68.6% | -0.1813% | -1.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00179 | 98.0% | 0.1758% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: -168% of the gross P&L (19% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.93% against 0.75%).
- Against the market: long side 1.26% a year (Sharpe 0.55), short side -0.54% (Sharpe -0.26; positive = its names lagged the market); long share 175%. Raw: long 9.14%, short -8.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 0.64% | 0.50 | 0.31 |
| mid | -21% | -0.16% | -0.11 | 0.33 |
| high | 37% | 0.28% | 0.17 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.152% | -20.2% | 1294 |
| STRP@2013-08-01 | STRP | -0.107% | -14.2% | 347 |
| CVM@2004-01-02 | CVM | 0.090% | 11.9% | 312 |
| DBRN@2004-01-02 | ASNA | -0.088% | -11.7% | 786 |
| KNDI@2008-03-18 | KNDI | -0.073% | -9.6% | 626 |
| QSC@2004-01-02 |  | 0.070% | 9.3% | 384 |
| ADBE@2004-01-02 | ADBE | 0.063% | 8.4% | 1601 |
| ZS@2018-03-16 | ZS | -0.061% | -8.1% | 419 |
| TWST@2018-10-31 | TWST | 0.061% | 8.0% | 264 |
| PRGS@2004-01-02 | PRGS | -0.060% | -8.0% | 1600 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00417 | 151.2% | -0.6305% | -8.4% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.01936 | 22.9% | 0.4440% | 5.9% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.02805 | 14.1% | -0.3944% | -5.2% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.01942 | 20.1% | 0.3895% | 5.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00325 | 112.2% | -0.3642% | -4.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00386 | 92.7% | -0.3582% | -4.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00359 | 98.0% | 0.3514% | 4.7% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00470 | 72.5% | -0.3407% | -4.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00312 | 108.0% | -0.3368% | -4.5% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00587 | 57.4% | -0.3367% | -4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.35 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **26,392**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
