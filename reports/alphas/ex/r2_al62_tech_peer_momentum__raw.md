# r2_al62_tech_peer_momentum__raw

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 21, all peers, the peers' returns minus the equal-weighted market in place of industry-adjusted ones (keeps the peers' industry moves).

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.56 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.57 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 14% / 33% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.40 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 1.02% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.44% / -0.59% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.43 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.05 | -0.01 |
| residual Sharpe after momentum and reversal | 0.56 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.36 |
| rank IC x 100 | -0.06 | -0.12 |
| IC t-stat | -0.40 | -0.78 |
| P&L t-stat, gross, unsmoothed | 0.17 | -0.04 |
| Sharpe, gross, best-net half-life | 0.63 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.63 | **0.56** | 0.30 | -0.04 | 0.22 |
| unsmoothed (h0) | 0.05 | 0.21 | 0.05 | -0.17 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.11 | 0.16 | -0.02 | 0.04 | -0.01 | 0.42 | 0.05 | 0.19 | 0.10 | -0.22 | -0.24 | -0.28 | -0.24 | 0.18 | 0.25 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.47 | 0.05 | -4.07% | 3.97% | 31.5% |
| 2 | -0.91 | -0.14 | -2.48% | 1.85% | 14.7% |
| 5 | -0.69 | -0.11 | -1.88% | 1.33% | 10.6% |
| 10 | -0.40 | 0.07 | -1.10% | 1.06% | 8.4% |
| 20 | -0.05 | 0.33 | -0.15% | 0.84% | 6.6% |
| 40 | 0.23 | 0.55 | 0.68% | 0.66% | 5.3% |
| 60 | 0.35 | 0.63 | 1.02% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.13 | -0.15 | -0.17 | -0.23 | -0.18 | -0.15 | -0.13 | -0.12 | -0.14 | -0.13 | -0.02 | 0.06 | 0.13 | 0.10 | 0.13 | 0.15 | 0.15 | 0.20 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 0.58 | 0.24 | 0.57 | -1.22 | 0.58 | 0.24 |
| 2013 | 0.00 | 2.04 | 1.69 | 1.37 | -0.77 | 2.04 | 1.69 |
| 2014 | 0.44 | 0.35 | 0.04 | 1.60 | 0.19 | 0.35 | 0.04 |
| 2015 | 0.15 | 1.47 | 1.24 | 0.11 | -1.33 | 1.47 | 1.24 |
| 2016 | -0.77 | -0.83 | -1.18 | -2.11 | -3.60 | -0.83 | -1.18 |
| 2017 | 0.12 | -0.54 | -0.87 | 0.06 | -1.72 | -0.54 | -0.87 |
| 2018 | 0.43 | 1.17 | 0.89 | 0.99 | -0.72 | 1.17 | 0.89 |
| 2019 | -0.60 | 0.23 | -0.12 | -0.18 | -1.80 | 0.23 | -0.12 |
| 2020 | -0.38 | 0.72 | 0.52 | -0.37 | -1.47 | 0.72 | 0.52 |
| 2021 | -0.21 | 1.00 | 0.73 | -0.75 | -2.36 | 1.00 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.63

- Top 1% of name-days: 52% of the gross P&L (14% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.61% against 1.86%).
- Against the market: long side 2.44% a year (Sharpe 0.78), short side -0.59% (Sharpe -0.26; positive = its names lagged the market); long share 132%. Raw: long 10.31%, short -8.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.97% | 0.72 | 0.26 |
| mid | 1% | 0.01% | 0.01 | 0.30 |
| high | 47% | 0.87% | 0.60 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.133% | 7.2% | 1342 |
| SPWRA@2008-09-30 | SPWR | 0.115% | 6.2% | 2331 |
| TDSC@2004-01-02 | DDD | 0.111% | 6.0% | 2434 |
| GPRO@2014-06-26 | GPRO | 0.095% | 5.1% | 1244 |
| UBNT@2011-10-14 | UI | -0.090% | -4.8% | 2184 |
| CGEN@2004-01-02 | CGEN | 0.087% | 4.7% | 421 |
| LRCX@2004-01-02 | LRCX | 0.083% | 4.5% | 2517 |
| ASTE@2004-01-02 | ASTE | 0.082% | 4.4% | 2517 |
| IDIX@2004-07-22 |  | 0.077% | 4.2% | 229 |
| ARVN@2018-09-27 | ARVN | -0.076% | -4.1% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00358 | 230.9% | 0.8268% | 4.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00206 | 295.4% | 0.6085% | 3.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00413 | 140.1% | 0.5780% | 3.1% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00745 | 72.7% | -0.5415% | -2.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00785 | 68.6% | 0.5383% | 2.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00318 | 168.1% | 0.5340% | 2.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00445 | 95.1% | -0.4233% | -2.3% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00828 | -48.4% | -0.4012% | -2.2% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00559 | -69.4% | 0.3878% | 2.1% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00435 | 82.2% | -0.3578% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: 500% of the gross P&L (12% of the absolute contributions); top 10 names: 342%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.14% against 0.15%).
- Against the market: long side 1.23% a year (Sharpe 0.44), short side -1.07% (Sharpe -0.42; positive = its names lagged the market); long share 771%. Raw: long 9.09%, short -8.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.07% | 0.06 | 0.25 |
| mid | 37% | 0.05% | 0.04 | 0.30 |
| high | 18% | 0.03% | 0.02 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.244% | 165.0% | 1911 |
| AVAV@2007-01-23 | AVAV | 0.120% | 81.0% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.110% | -74.1% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.108% | 73.3% | 2014 |
| PTLA@2013-05-22 |  | -0.085% | -57.4% | 1446 |
| STMP@2004-01-02 |  | 0.084% | 56.6% | 2475 |
| EDIT@2016-02-03 | EDIT | 0.077% | 52.1% | 735 |
| MAKO@2008-02-14 |  | -0.076% | -51.5% | 503 |
| GTI@2004-01-02 |  | 0.073% | 49.1% | 712 |
| VRX@2004-01-02 | BHC | 0.071% | 48.0% | 2348 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00592 | 295.4% | 1.7479% | 118.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00460 | 120.1% | 0.5523% | 37.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00176 | 230.9% | 0.4054% | 27.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00122 | 281.1% | 0.3416% | 23.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00384 | 87.3% | 0.3349% | 22.7% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00406 | 82.2% | -0.3338% | -22.6% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | -0.00637 | 51.9% | -0.3302% | -22.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00477 | 68.6% | 0.3274% | 22.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00287 | 112.2% | -0.3224% | -21.8% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00360 | -82.8% | 0.2983% | 20.2% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.05 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **58,984**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
