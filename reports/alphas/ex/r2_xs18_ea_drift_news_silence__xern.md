# r2_xs18_ea_drift_news_silence__xern

As main with SIL = no non-LIST article other than NARROW earnings-channel ones in a, a+1 (nothing beyond the earnings note).

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.23 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.55 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -107% / 15% / 15% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.77 |
| IC t-stat (Newey-West, 10 lags) | 5.30 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0055 / 4.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / 0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.34 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.31 | 0.24 |
| residual Sharpe after momentum and reversal | 0.23 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.42 |
| rank IC x 100 | 0.42 | 0.50 |
| IC t-stat | 5.30 | 5.32 |
| P&L t-stat, gross, unsmoothed | 0.98 | 0.79 |
| Sharpe, gross, best-net half-life | 0.48 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.23** | 0.48 | 0.04 | 0.59 |
| unsmoothed (h0) | 0.31 | 0.03 | 0.44 | 0.03 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.18 | 0.16 | 0.04 | -0.04 | 0.07 | 0.69 | -0.07 | 0.45 | 0.11 | -0.41 | -0.41 | -0.21 | -0.28 | 0.54 | 0.72 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | 0.31 | -1.54% | 2.19% | 17.4% |
| 2 | -0.23 | 0.36 | -0.64% | 1.41% | 11.2% |
| 5 | -0.03 | 0.41 | -0.09% | 0.96% | 7.6% |
| 10 | 0.10 | 0.43 | 0.27% | 0.66% | 5.2% |
| 20 | 0.19 | 0.45 | 0.52% | 0.48% | 3.8% |
| 40 | 0.24 | 0.46 | 0.68% | 0.38% | 3.0% |
| 60 | 0.27 | 0.48 | 0.75% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.41 | 0.42 | 0.43 | 0.43 | 0.42 | 0.40 | 0.38 | 0.40 | 0.39 | 0.41 | 0.38 | 0.37 | 0.36 | 0.34 | 0.34 | 0.34 | 0.33 | 0.35 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.49 | 0.18 | 1.11 | -0.33 | 0.49 | 0.18 |
| 2013 | -0.05 | -1.06 | -1.49 | -1.63 | -3.11 | -1.06 | -1.49 |
| 2014 | 0.37 | 1.92 | 1.47 | 0.52 | -1.07 | 1.92 | 1.47 |
| 2015 | 0.80 | 1.53 | 1.30 | 1.27 | 0.36 | 1.53 | 1.30 |
| 2016 | 0.18 | -1.55 | -1.75 | -1.83 | -2.77 | -1.55 | -1.75 |
| 2017 | 0.83 | 1.18 | 0.91 | 1.96 | 0.88 | 1.18 | 0.91 |
| 2018 | 0.70 | 1.55 | 1.27 | 0.94 | -0.31 | 1.55 | 1.27 |
| 2019 | 0.27 | -0.55 | -0.79 | -0.06 | -1.05 | -0.55 | -0.79 |
| 2020 | 0.14 | 0.83 | 0.71 | 0.27 | -0.15 | 0.83 | 0.71 |
| 2021 | 0.82 | 0.88 | 0.69 | 0.78 | 0.03 | 0.88 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: -107% of the gross P&L (15% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.52% against 1.34%).
- Against the market: long side 1.23% a year (Sharpe 0.69), short side 0.09% (Sharpe 0.07; positive = its names lagged the market); long share 93%. Raw: long 9.10%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.26% | 0.23 | 0.33 |
| mid | 60% | 0.80% | 0.58 | 0.34 |
| high | 21% | 0.28% | 0.20 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.104% | -7.7% | 2257 |
| STRP@2013-08-01 |  | -0.066% | -4.9% | 556 |
| DXCM@2005-04-14 | DXCM | 0.058% | 4.3% | 2430 |
| DVAX@2004-02-19 | DVAX | 0.054% | 4.1% | 986 |
| SGRY@2015-10-01 | SGRY | 0.048% | 3.6% | 459 |
| VEEV@2013-10-16 | VEEV | 0.048% | 3.6% | 1784 |
| XON@2013-08-08 |  | 0.043% | 3.2% | 1331 |
| TWST@2018-10-31 | TWST | 0.042% | 3.1% | 414 |
| TRUP@2014-07-18 | TRUP | 0.041% | 3.1% | 922 |
| EPAM@2012-02-08 | EPAM | 0.041% | 3.1% | 2048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00226 | 134.8% | -0.3047% | -2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00184 | 151.2% | -0.2785% | -2.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00358 | 68.6% | -0.2457% | -1.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00227 | 92.7% | -0.2108% | -1.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00247 | -84.5% | 0.2085% | 1.6% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00192 | 108.0% | -0.2074% | -1.6% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00295 | -69.4% | -0.2050% | -1.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00196 | 103.9% | -0.2041% | -1.5% |  |
| 2020-04-17 | SGRY@2015-10-01 | SGRY | 0.00407 | 47.5% | 0.1931% | 1.4% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00195 | 85.3% | 0.1667% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: -139% of the gross P&L (19% of the absolute contributions); top 10 names: -64%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.08% against 0.90%).
- Against the market: long side 1.38% a year (Sharpe 0.63), short side -0.51% (Sharpe -0.24; positive = its names lagged the market); long share 159%. Raw: long 9.26%, short -8.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 0.64% | 0.47 | 0.33 |
| mid | -7% | -0.07% | -0.04 | 0.33 |
| high | 36% | 0.33% | 0.22 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVM@2004-01-02 | CVM | 0.148% | 16.4% | 312 |
| GME@2004-01-02 | GME | -0.128% | -14.2% | 1294 |
| STRP@2013-08-01 | STRP | -0.123% | -13.6% | 347 |
| PRGS@2004-01-02 | PRGS | -0.079% | -8.8% | 1600 |
| AXSM@2015-11-19 | AXSM | -0.073% | -8.1% | 435 |
| KNDI@2008-03-18 | KNDI | -0.073% | -8.0% | 626 |
| TSRO@2012-06-28 | TSRO | -0.066% | -7.3% | 880 |
| APPY@2007-08-28 | RIOT | -0.064% | -7.1% | 199 |
| DBRN@2004-01-02 | ASNA | -0.064% | -7.1% | 786 |
| URBN@2004-01-02 | URBN | -0.061% | -6.7% | 1580 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00455 | 151.2% | -0.6875% | -7.6% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.02876 | 22.9% | 0.6595% | 7.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00480 | 108.0% | -0.5183% | -5.7% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.03396 | 14.1% | -0.4775% | -5.3% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.02196 | 20.1% | 0.4404% | 4.9% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.01319 | 28.1% | -0.3702% | -4.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00353 | 98.0% | 0.3464% | 3.8% |  |
| 2020-04-27 | AXSM@2015-11-19 | AXSM | -0.01395 | 24.3% | -0.3395% | -3.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00288 | 112.2% | -0.3235% | -3.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00348 | 92.7% | -0.3225% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.36 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **28,044**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
