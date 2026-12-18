# r2_xs19_ea_drift_short_response__a1

As main with AS = the release session's abnormal short ratio only (trade date a), entry at a+1.

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.12 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.50 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -129% / 15% / -1% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.54 |
| IC t-stat (Newey-West, 10 lags) | 4.55 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0052 / 4.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / 0.06% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.26 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.27 | 0.16 |
| residual Sharpe after momentum and reversal | 0.12 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.32 |
| rank IC x 100 | 0.31 | 0.34 |
| IC t-stat | 4.55 | 4.19 |
| P&L t-stat, gross, unsmoothed | 0.86 | 0.50 |
| Sharpe, gross, best-net half-life | 0.42 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.42 | **0.12** | 0.51 | 0.05 | 0.62 |
| unsmoothed (h0) | 0.27 | 0.01 | 0.44 | 0.04 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.20 | 0.15 | 0.03 | -0.03 | 0.05 | 0.70 | -0.08 | 0.44 | 0.14 | -0.41 | -0.40 | -0.21 | -0.28 | 0.53 | 0.73 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | 0.27 | -2.15% | 2.80% | 22.2% |
| 2 | -0.42 | 0.22 | -1.32% | 1.77% | 14.0% |
| 5 | -0.19 | 0.30 | -0.56% | 1.18% | 9.4% |
| 10 | -0.01 | 0.35 | -0.03% | 0.77% | 6.1% |
| 20 | 0.11 | 0.38 | 0.30% | 0.53% | 4.2% |
| 40 | 0.18 | 0.41 | 0.54% | 0.41% | 3.2% |
| 60 | 0.21 | 0.42 | 0.61% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.31 | 0.28 | 0.30 | 0.33 | 0.34 | 0.35 | 0.35 | 0.35 | 0.36 | 0.32 | 0.34 | 0.29 | 0.30 | 0.28 | 0.27 | 0.29 | 0.30 | 0.28 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | 0.22 | -0.10 | -0.52 | -1.88 | 0.22 | -0.10 |
| 2013 | 0.10 | -0.73 | -1.17 | -1.00 | -2.65 | -0.73 | -1.17 |
| 2014 | 0.33 | 1.22 | 0.78 | 0.14 | -1.47 | 1.22 | 0.78 |
| 2015 | 0.66 | 1.66 | 1.43 | 1.23 | 0.20 | 1.66 | 1.43 |
| 2016 | 0.31 | -1.46 | -1.67 | -0.69 | -1.78 | -1.46 | -1.67 |
| 2017 | 0.75 | 1.41 | 1.14 | 1.54 | 0.60 | 1.41 | 1.14 |
| 2018 | 0.43 | 1.44 | 1.14 | 1.31 | -0.01 | 1.44 | 1.14 |
| 2019 | 0.41 | -0.45 | -0.67 | -0.02 | -0.98 | -0.45 | -0.67 |
| 2020 | -0.12 | 0.48 | 0.36 | -0.28 | -0.77 | 0.48 | 0.36 |
| 2021 | 0.50 | 0.96 | 0.77 | 1.06 | 0.26 | 0.96 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.42

- Top 1% of name-days: -129% of the gross P&L (15% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.43% against 1.22%).
- Against the market: long side 1.16% a year (Sharpe 0.60), short side 0.06% (Sharpe 0.04; positive = its names lagged the market); long share 95%. Raw: long 9.02%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.25% | 0.24 | 0.31 |
| mid | 50% | 0.61% | 0.46 | 0.34 |
| high | 30% | 0.37% | 0.24 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.073% | -6.0% | 922 |
| DXCM@2005-04-14 | DXCM | 0.064% | 5.2% | 2431 |
| STRP@2013-08-01 |  | -0.062% | -5.0% | 557 |
| EPAM@2012-02-08 | EPAM | 0.057% | 4.6% | 2049 |
| SGMS@2004-01-02 | SGMS | -0.051% | -4.2% | 2517 |
| Z@2011-07-20 | Z | 0.051% | 4.2% | 2364 |
| DVAX@2004-02-19 | DVAX | 0.051% | 4.1% | 990 |
| IPOA@2017-09-29 | SPCE | -0.048% | -3.9% | 536 |
| GME@2004-01-02 | GME | -0.045% | -3.7% | 2258 |
| FTNT@2009-11-18 | FTNT | 0.042% | 3.5% | 2373 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00446 | 68.6% | -0.3061% | -2.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00191 | 151.2% | -0.2894% | -2.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00298 | -84.5% | 0.2516% | 2.1% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00080 | 295.4% | -0.2356% | -1.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00215 | 108.0% | -0.2319% | -1.9% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00288 | -69.4% | -0.1998% | -1.6% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00332 | 59.9% | -0.1990% | -1.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00211 | -92.8% | 0.1956% | 1.6% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00220 | 87.7% | -0.1931% | -1.6% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | -0.00395 | 47.1% | -0.1860% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: -171% of the gross P&L (23% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 1.01% against 0.90%).
- Against the market: long side 1.08% a year (Sharpe 0.40), short side -0.23% (Sharpe -0.09; positive = its names lagged the market); long share 126%. Raw: long 8.97%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.26% | 0.16 | 0.30 |
| mid | 13% | 0.11% | 0.07 | 0.32 |
| high | 58% | 0.52% | 0.28 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 | STRP | -0.217% | -24.2% | 200 |
| RECN@2004-01-02 | RGP | -0.133% | -14.8% | 1110 |
| MU@2004-01-02 | MU | -0.115% | -12.8% | 1202 |
| JBL@2004-01-02 | JBL | 0.114% | 12.7% | 1204 |
| APPY@2007-08-28 | RIOT | -0.108% | -12.1% | 171 |
| ACIA@2016-05-13 | ACIA | 0.104% | 11.6% | 480 |
| WATT@2014-03-28 | WATT | 0.102% | 11.4% | 321 |
| ZS@2018-03-16 | ZS | -0.090% | -10.0% | 320 |
| JOYG@2004-01-02 |  | 0.089% | 9.9% | 650 |
| STZ@2004-01-02 | STZ | -0.088% | -9.8% | 1200 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.01025 | 151.2% | -1.5498% | -17.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00641 | 168.1% | 1.0770% | 12.0% |  |
| 2021-01-14 | ACIA@2016-05-13 | ACIA | 0.03273 | 31.5% | 1.0293% | 11.5% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.05204 | 14.1% | -0.7316% | -8.2% |  |
| 2014-09-29 | TIBX@2004-01-02 | TIBX | -0.02784 | 21.2% | -0.5907% | -6.6% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00797 | 72.5% | -0.5783% | -6.5% |  |
| 2015-01-07 | AMBA@2012-10-10 | AMBA | 0.04190 | 13.5% | 0.5641% | 6.3% |  |
| 2018-01-05 | FRAN@2011-07-22 | FRAN | -0.02693 | -20.7% | 0.5565% | 6.2% |  |
| 2016-10-18 | RECN@2004-01-02 | RECN | -0.04544 | 11.7% | -0.5323% | -5.9% |  |
| 2020-04-17 | PVH@2004-01-02 | PVH | -0.04287 | 12.1% | -0.5182% | -5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.36 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **34,596**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
