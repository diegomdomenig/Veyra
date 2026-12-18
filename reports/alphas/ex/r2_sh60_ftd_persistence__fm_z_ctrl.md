# r2_sh60_ftd_persistence__fm_z_ctrl

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; Control: raw = -fm_42, z transform.

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.54 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.69 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -153% / 21% / -53% |
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -1.68 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0023 / -1.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 1.24% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / 1.39% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.28 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.33 | 0.18 |
| residual Sharpe after momentum and reversal | 0.54 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.43 |
| rank IC x 100 | -0.23 | 0.32 |
| IC t-stat | -1.68 | 2.94 |
| P&L t-stat, gross, unsmoothed | 0.92 | 0.49 |
| Sharpe, gross, best-net half-life | 0.55 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.19 |
| best-net half-life | 60 | 40 |
| style R² | 0.52 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.54** | -0.02 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.33 | 0.24 | 0.02 | 0.09 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.03 | -0.41 | 0.03 | 0.14 | -0.60 | -0.05 | -0.07 | 0.08 | 0.17 | -0.00 | 0.11 | 0.25 | 0.10 | -0.10 | 0.52 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.33 | 0.03% | 0.85% | 6.7% |
| 2 | 0.10 | 0.37 | 0.35% | 0.65% | 5.1% |
| 5 | 0.18 | 0.41 | 0.60% | 0.56% | 4.4% |
| 10 | 0.24 | 0.46 | 0.82% | 0.50% | 3.9% |
| 20 | 0.31 | 0.51 | 1.08% | 0.44% | 3.5% |
| 40 | 0.35 | 0.54 | 1.22% | 0.41% | 3.2% |
| 60 | 0.36 | 0.55 | 1.24% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.23 | -0.24 | -0.23 | -0.22 | -0.22 | -0.21 | -0.19 | -0.18 | -0.17 | -0.16 | -0.18 | -0.18 | -0.18 | -0.18 | -0.19 | -0.20 | -0.19 | -0.19 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 1.52 | 1.30 | 1.74 | 1.37 | 1.52 | 1.30 |
| 2013 | -0.56 | 0.13 | -0.11 | 0.01 | -0.41 | 0.13 | -0.11 |
| 2014 | -0.25 | 3.07 | 2.82 | 3.17 | 2.72 | 3.07 | 2.82 |
| 2015 | -0.54 | 1.61 | 1.36 | 1.34 | 0.91 | 1.61 | 1.36 |
| 2016 | 0.51 | 2.11 | 1.88 | 0.64 | 0.26 | 2.11 | 1.88 |
| 2017 | -0.26 | 0.01 | -0.23 | -0.10 | -0.49 | 0.01 | -0.23 |
| 2018 | -0.05 | 0.70 | 0.43 | 1.30 | 0.82 | 0.70 | 0.43 |
| 2019 | -0.26 | 0.24 | -0.01 | 0.96 | 0.52 | 0.24 | -0.01 |
| 2020 | -0.46 | -2.06 | -2.25 | -2.41 | -2.69 | -2.06 | -2.25 |
| 2021 | -0.26 | 0.58 | 0.47 | -0.06 | -0.25 | 0.58 | 0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: -153% of the gross P&L (21% of the absolute contributions); top 10 names: -53%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 2.29% against 1.89%).
- Against the market: long side 0.49% a year (Sharpe 0.27), short side 1.39% (Sharpe 0.36; positive = its names lagged the market); long share 26%. Raw: long 8.35%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 155% | 2.93% | 1.00 | 0.36 |
| mid | 13% | 0.24% | 0.13 | 0.35 |
| high | -68% | -1.28% | -0.59 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.173% | -9.1% | 2517 |
| AVII@2004-01-02 | SRPT | -0.115% | -6.1% | 2328 |
| GME@2004-01-02 | GME | -0.107% | -5.7% | 2285 |
| STRP@2013-08-01 |  | -0.105% | -5.6% | 565 |
| W@2014-10-02 | W | -0.093% | -4.9% | 1574 |
| X@2004-01-02 | X | -0.089% | -4.7% | 2517 |
| SPWRA@2008-09-30 | SPWR | -0.083% | -4.4% | 2331 |
| NVAX@2004-01-02 | NVAX | -0.080% | -4.2% | 985 |
| KBH@2004-01-02 | KBH | -0.078% | -4.1% | 2517 |
| BLNK@2018-02-14 | BLNK | -0.076% | -4.0% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00330 | 199.7% | -0.6585% | -3.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00491 | 110.5% | -0.5429% | -2.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00280 | 171.6% | -0.4802% | -2.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00254 | 168.1% | -0.4274% | -2.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00137 | 281.1% | 0.3837% | 2.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00439 | 86.9% | -0.3816% | -2.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00397 | 85.8% | -0.3404% | -1.8% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00466 | 72.5% | -0.3378% | -1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00215 | 151.2% | -0.3250% | -1.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00377 | -81.2% | 0.3061% | 1.6% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: -310% of the gross P&L (22% of the absolute contributions); top 10 names: -95%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.46% against 1.13%).
- Against the market: long side 0.18% a year (Sharpe 0.10), short side 0.90% (Sharpe 0.24; positive = its names lagged the market); long share 17%. Raw: long 8.05%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 236% | 2.66% | 0.91 | 0.35 |
| mid | 3% | 0.03% | 0.02 | 0.36 |
| high | -139% | -1.57% | -0.66 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.155% | -13.7% | 2517 |
| AVII@2004-01-02 | SRPT | -0.145% | -12.9% | 2328 |
| GME@2004-01-02 | GME | -0.111% | -9.9% | 2252 |
| STRP@2013-08-01 |  | -0.108% | -9.6% | 565 |
| CWEI@2004-01-02 |  | -0.108% | -9.5% | 1340 |
| SPWRA@2008-09-30 | SPWR | -0.104% | -9.2% | 2331 |
| W@2014-10-02 | W | -0.095% | -8.4% | 1574 |
| NVAX@2004-01-02 | NVAX | -0.082% | -7.3% | 985 |
| BLNK@2018-02-14 | BLNK | -0.080% | -7.1% | 336 |
| TDSC@2004-01-02 | DDD | -0.080% | -7.1% | 2434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00308 | 199.7% | -0.6152% | -5.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00472 | 97.6% | -0.4604% | -4.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00153 | 295.4% | 0.4509% | 4.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00408 | 110.5% | -0.4506% | -4.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00292 | 151.2% | -0.4421% | -3.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00234 | 168.1% | -0.3934% | -3.5% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00330 | 108.3% | -0.3574% | -3.2% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00404 | 85.8% | -0.3468% | -3.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00351 | -92.8% | 0.3260% | 2.9% | yes |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00368 | 86.9% | -0.3201% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.04 | -0.21 |

## Trials

Trials in this window, every evaluation counted: **72,536**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
