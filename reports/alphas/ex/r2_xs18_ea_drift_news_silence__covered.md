# r2_xs18_ea_drift_news_silence__covered

SEC seasonal surprise S (mean cross-sectional z of a new eps_sue / revenue_sue, release-dated) from two sessions after the release, covered releases only (the complement of __silent), no multiplier; decayed over 40 sessions.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.29 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.60 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -80% / 15% / 8% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.60 |
| IC t-stat (Newey-West, 10 lags) | 4.63 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0055 / 4.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 0.94% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.56% / -0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.33 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.28 | 0.22 |
| residual Sharpe after momentum and reversal | 0.29 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.38 |
| rank IC x 100 | 0.38 | 0.45 |
| IC t-stat | 4.63 | 4.78 |
| P&L t-stat, gross, unsmoothed | 0.88 | 0.71 |
| Sharpe, gross, best-net half-life | 0.52 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.52 | **0.29** | 0.50 | 0.04 | 0.60 |
| unsmoothed (h0) | 0.28 | -0.02 | 0.47 | 0.03 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.16 | 0.18 | 0.04 | -0.05 | 0.07 | 0.69 | -0.08 | 0.47 | 0.11 | -0.43 | -0.41 | -0.24 | -0.30 | 0.53 | 0.73 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | 0.28 | -1.58% | 2.19% | 17.4% |
| 2 | -0.24 | 0.31 | -0.72% | 1.41% | 11.2% |
| 5 | -0.05 | 0.37 | -0.13% | 0.97% | 7.7% |
| 10 | 0.10 | 0.42 | 0.30% | 0.66% | 5.2% |
| 20 | 0.22 | 0.47 | 0.63% | 0.48% | 3.8% |
| 40 | 0.29 | 0.50 | 0.85% | 0.38% | 3.0% |
| 60 | 0.32 | 0.52 | 0.94% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.38 | 0.40 | 0.40 | 0.39 | 0.40 | 0.39 | 0.38 | 0.35 | 0.36 | 0.37 | 0.36 | 0.32 | 0.29 | 0.29 | 0.30 | 0.29 | 0.25 | 0.25 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.62 | 0.33 | 1.44 | 0.17 | 0.62 | 0.33 |
| 2013 | -0.13 | -1.03 | -1.43 | -1.84 | -3.21 | -1.03 | -1.43 |
| 2014 | 0.39 | 1.81 | 1.38 | 0.65 | -0.80 | 1.81 | 1.38 |
| 2015 | 0.65 | 1.83 | 1.61 | 1.13 | 0.22 | 1.83 | 1.61 |
| 2016 | 0.17 | -1.41 | -1.62 | -1.65 | -2.54 | -1.41 | -1.62 |
| 2017 | 0.61 | 1.36 | 1.10 | 2.07 | 1.04 | 1.36 | 1.10 |
| 2018 | 0.57 | 1.51 | 1.25 | 1.02 | -0.15 | 1.51 | 1.25 |
| 2019 | 0.41 | -0.32 | -0.54 | -0.07 | -0.96 | -0.32 | -0.54 |
| 2020 | 0.22 | 0.81 | 0.69 | 0.07 | -0.33 | 0.81 | 0.69 |
| 2021 | 0.81 | 0.56 | 0.39 | 0.65 | -0.05 | 0.56 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.52

- Top 1% of name-days: -80% of the gross P&L (15% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.73% against 1.53%).
- Against the market: long side 1.56% a year (Sharpe 0.74), short side -0.04% (Sharpe -0.03; positive = its names lagged the market); long share 102%. Raw: long 9.43%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.41% | 0.43 | 0.28 |
| mid | 57% | 0.88% | 0.63 | 0.34 |
| high | 16% | 0.24% | 0.15 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.127% | -8.3% | 2257 |
| DXCM@2005-04-14 | DXCM | 0.064% | 4.2% | 2430 |
| NVAX@2004-01-02 | NVAX | -0.060% | -3.9% | 908 |
| STRP@2013-08-01 |  | -0.058% | -3.8% | 556 |
| VEEV@2013-10-16 | VEEV | 0.055% | 3.6% | 1784 |
| FTNT@2009-11-18 | FTNT | 0.050% | 3.3% | 2372 |
| HUBS@2014-10-09 | HUBS | 0.050% | 3.2% | 1547 |
| EPAM@2012-02-08 | EPAM | 0.050% | 3.2% | 1979 |
| SQ@2015-11-19 | SQ | 0.047% | 3.1% | 1172 |
| TRUP@2014-07-18 | TRUP | 0.047% | 3.0% | 922 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00275 | 134.8% | -0.3706% | -2.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00172 | 151.2% | -0.2598% | -1.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00276 | 92.7% | -0.2560% | -1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00231 | 103.9% | -0.2404% | -1.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00213 | 108.0% | -0.2303% | -1.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00289 | 68.6% | -0.1981% | -1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00066 | 295.4% | -0.1935% | -1.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00191 | 98.0% | 0.1867% | 1.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00273 | 67.9% | -0.1855% | -1.2% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00240 | -69.4% | -0.1666% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -122% of the gross P&L (19% of the absolute contributions); top 10 names: -49%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.04% against 0.86%).
- Against the market: long side 1.41% a year (Sharpe 0.58), short side -0.57% (Sharpe -0.27; positive = its names lagged the market); long share 167%. Raw: long 9.29%, short -8.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 0.67% | 0.54 | 0.28 |
| mid | 4% | 0.04% | 0.03 | 0.33 |
| high | 18% | 0.15% | 0.09 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.168% | -19.4% | 1257 |
| STRP@2013-08-01 | STRP | -0.117% | -13.6% | 270 |
| DBRN@2004-01-02 | ASNA | -0.106% | -12.3% | 706 |
| CVM@2004-01-02 | CVM | 0.101% | 11.7% | 232 |
| QSC@2004-01-02 |  | 0.077% | 8.9% | 184 |
| TSRO@2012-06-28 | TSRO | -0.072% | -8.4% | 800 |
| PRGS@2004-01-02 | PRGS | -0.069% | -8.0% | 1560 |
| ZS@2018-03-16 | ZS | -0.069% | -8.0% | 379 |
| BBBY@2004-01-02 | BBBY | -0.067% | -7.7% | 1379 |
| UNFI@2004-01-02 | UNFI | 0.067% | 7.7% | 1476 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00486 | 151.2% | -0.7342% | -8.5% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.02101 | 22.9% | 0.4819% | 5.6% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.01678 | 27.8% | -0.4660% | -5.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00411 | 108.0% | -0.4437% | -5.1% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.02185 | 20.1% | 0.4381% | 5.1% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.02987 | 14.1% | -0.4200% | -4.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00438 | 92.7% | -0.4064% | -4.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00385 | 98.0% | 0.3775% | 4.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00279 | 134.8% | -0.3768% | -4.4% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00727 | 51.1% | -0.3715% | -4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.39 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **26,168**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
