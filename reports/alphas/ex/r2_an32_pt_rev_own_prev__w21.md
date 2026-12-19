# r2_an32_pt_rev_own_prev__w21

As main over the last 21 sessions.

Family AN, catalogue idea AN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.51 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.59 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -43% / 28% / 46% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 3.64 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | 0.0071 / 3.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.91 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 1.87% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.72% / 0.96% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.38 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.30 | 0.08 |
| residual Sharpe after momentum and reversal | 0.51 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.43 |
| rank IC x 100 | 0.25 | 0.22 |
| IC t-stat | 3.64 | 2.66 |
| P&L t-stat, gross, unsmoothed | 0.91 | 0.24 |
| Sharpe, gross, best-net half-life | 0.54 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.26 |
| best-net half-life | 40 | 40 |
| style R² | 0.69 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.54 | **0.51** | 0.89 | -0.08 | 0.69 |
| unsmoothed (h0) | 0.30 | 0.28 | 0.68 | -0.26 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.19 | 0.11 | 0.07 | -0.06 | -0.06 | 0.79 | 0.05 | 0.31 | 0.20 | -0.32 | -0.33 | -0.26 | -0.22 | 0.22 | 0.69 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.30 | -1.16% | 2.74% | 21.8% |
| 2 | 0.05 | 0.39 | 0.28% | 1.77% | 14.0% |
| 5 | 0.14 | 0.43 | 0.81% | 1.34% | 10.6% |
| 10 | 0.30 | 0.53 | 1.63% | 1.00% | 7.9% |
| 20 | 0.33 | 0.52 | 1.67% | 0.73% | 5.8% |
| 40 | 0.38 | 0.54 | 1.87% | 0.55% | 4.3% |
| 60 | 0.38 | 0.53 | 1.83% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.22 | 0.24 | 0.22 | 0.16 | 0.17 | 0.19 | 0.19 | 0.19 | 0.19 | 0.18 | 0.20 | 0.21 | 0.20 | 0.20 | 0.19 | 0.18 | 0.17 | 0.16 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.20 | -0.02 | -0.15 | -0.94 | 0.20 | -0.02 |
| 2013 | 0.31 | 1.52 | 1.30 | 1.68 | 0.98 | 1.52 | 1.30 |
| 2014 | 0.22 | 1.08 | 0.87 | 1.09 | 0.50 | 1.08 | 0.87 |
| 2015 | 0.53 | 0.88 | 0.73 | 2.09 | 1.62 | 0.88 | 0.73 |
| 2016 | 0.11 | -0.70 | -0.88 | 0.30 | -0.12 | -0.70 | -0.88 |
| 2017 | -0.26 | 1.51 | 1.34 | -1.52 | -1.93 | 1.51 | 1.34 |
| 2018 | 0.17 | 0.87 | 0.70 | -0.24 | -0.71 | 0.87 | 0.70 |
| 2019 | 0.20 | -0.84 | -1.00 | 0.24 | -0.31 | -0.84 | -1.00 |
| 2020 | 0.49 | 0.53 | 0.42 | 0.42 | 0.03 | 0.53 | 0.42 |
| 2021 | 0.37 | 1.04 | 0.87 | -0.28 | -0.91 | 1.04 | 0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.54

- Top 1% of name-days: -43% of the gross P&L (28% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 2.84% against 2.66%).
- Against the market: long side 1.72% a year (Sharpe 0.50), short side 0.96% (Sharpe 0.29; positive = its names lagged the market); long share 64%. Raw: long 9.58%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.25% | -0.17 | 0.16 |
| mid | 48% | 1.27% | 0.59 | 0.31 |
| high | 62% | 1.65% | 0.52 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMD@2004-01-02 | AMD | 0.206% | 7.7% | 1532 |
| NVDA@2004-01-02 | NVDA | 0.178% | 6.7% | 2517 |
| MNK@2013-07-01 | MNK | 0.177% | 6.6% | 479 |
| TDSC@2004-01-02 | DDD | 0.170% | 6.4% | 2434 |
| FOSL@2004-01-02 | FOSL | -0.149% | -5.6% | 2053 |
| SQ@2015-11-19 | SQ | 0.137% | 5.2% | 1279 |
| TGTX@2013-05-30 | TGTX | 0.132% | 5.0% | 1308 |
| JOYG@2004-01-02 |  | 0.128% | 4.8% | 1340 |
| TROX@2012-06-18 | TROX | 0.121% | 4.6% | 411 |
| VRX@2004-01-02 | BHC | 0.119% | 4.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.05366 | -35.5% | 1.9052% | 7.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.01136 | 87.7% | -0.9966% | -3.7% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.01367 | 50.0% | -0.6839% | -2.6% |  |
| 2017-11-07 | PTBI@2014-12-19 | ABEO | 0.05341 | -12.1% | -0.6472% | -2.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00499 | 120.1% | -0.5995% | -2.3% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.01058 | -55.7% | -0.5893% | -2.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00520 | 112.4% | -0.5843% | -2.2% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.00963 | -60.6% | 0.5833% | 2.2% |  |
| 2017-11-09 | MNK@2013-07-01 | MNK | -0.05082 | 11.1% | -0.5646% | -2.1% |  |
| 2016-02-23 | PTCT@2013-06-20 | PTCT | -0.00889 | -61.6% | 0.5477% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: -26% of the gross P&L (23% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 1.43% against 1.82%).
- Against the market: long side 1.11% a year (Sharpe 0.26), short side 0.71% (Sharpe 0.15; positive = its names lagged the market); long share 61%. Raw: long 8.63%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.10% | -0.05 | 0.13 |
| mid | -21% | -0.39% | -0.12 | 0.28 |
| high | 127% | 2.31% | 0.55 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ATW@2004-01-02 | ATW | -0.455% | -24.9% | 276 |
| GPRO@2014-06-26 | GPRO | 0.312% | 17.1% | 268 |
| AVII@2004-01-02 | SRPT | 0.298% | 16.3% | 833 |
| FOSL@2004-01-02 | FOSL | -0.262% | -14.4% | 247 |
| AXON@2015-06-11 | AXON | 0.238% | 13.1% | 12 |
| ACOR@2006-02-10 | ACOR | -0.230% | -12.6% | 147 |
| SINA@2004-01-02 | SINA | 0.224% | 12.3% | 460 |
| CPA@2005-12-15 | CPA | 0.222% | 12.2% | 725 |
| ARIA@2004-01-02 | ARIA | 0.216% | 11.9% | 314 |
| LEAF@2013-10-16 | OMF | -0.203% | -11.1% | 225 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.05835 | 73.9% | 4.3096% | 23.7% |  |
| 2017-02-17 | SPWRA@2008-09-30 | SPWR | -0.18691 | 16.7% | -3.1243% | -17.1% |  |
| 2017-02-21 | SPWRA@2008-09-30 | SPWR | -0.18723 | 8.7% | -1.6374% | -9.0% |  |
| 2017-11-10 | FOSL@2004-01-02 | FOSL | -0.08951 | 16.2% | -1.4498% | -8.0% |  |
| 2017-05-23 | AKS@2004-01-02 | AKS | 0.16507 | 8.6% | 1.4276% | 7.8% |  |
| 2017-03-09 | MW@2004-01-02 | TLRD | 0.04266 | -32.2% | -1.3745% | -7.5% |  |
| 2017-11-02 | MNK@2013-07-01 | MNK | -0.25479 | -5.0% | 1.2636% | 6.9% |  |
| 2018-01-10 | GBT@2015-08-12 | GBT | 0.07088 | 17.6% | 1.2478% | 6.8% |  |
| 2018-01-09 | GBT@2015-08-12 | GBT | 0.06391 | 19.1% | 1.2184% | 6.7% |  |
| 2017-07-18 | NFLX@2004-01-02 | NFLX | -0.08864 | 13.5% | -1.2005% | -6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.29 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **90,862**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
