# r2_an14_rc_valuation_vs_fundamental__mag

F weighted by the target change: a * (1 + min(|dT|, 0.5) / 0.25) on the base chain where dT exists (1 otherwise), minus sV; DECAY 42.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.11 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.37 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -119% / 22% / 96% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.90 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 2.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / 0.62% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.33 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.31 | 0.27 |
| residual Sharpe after momentum and reversal | 0.11 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.39 |
| rank IC x 100 | 0.15 | 0.18 |
| IC t-stat | 2.90 | 3.02 |
| P&L t-stat, gross, unsmoothed | 1.00 | 0.94 |
| Sharpe, gross, best-net half-life | 0.34 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.54 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.34 | **0.11** | 0.49 | -0.01 | 0.55 |
| unsmoothed (h0) | 0.31 | 0.30 | 0.38 | -0.17 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.14 | 0.08 | 0.07 | -0.05 | -0.05 | 0.70 | 0.00 | 0.26 | 0.18 | -0.30 | -0.26 | -0.23 | -0.18 | 0.21 | 0.54 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.31 | -0.71% | 1.94% | 15.4% |
| 2 | -0.09 | 0.26 | -0.41% | 1.35% | 10.7% |
| 5 | -0.04 | 0.27 | -0.17% | 1.06% | 8.4% |
| 10 | -0.01 | 0.27 | -0.03% | 0.84% | 6.6% |
| 20 | -0.00 | 0.25 | -0.00% | 0.64% | 5.0% |
| 40 | 0.05 | 0.29 | 0.16% | 0.49% | 3.9% |
| 60 | 0.12 | 0.34 | 0.36% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.15 | 0.14 | 0.16 | 0.14 | 0.12 | 0.12 | 0.12 | 0.10 | 0.10 | 0.10 | 0.10 | 0.11 | 0.14 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 0.93 | 0.67 | 0.70 | 0.05 | 0.93 | 0.67 |
| 2013 | 0.30 | 0.81 | 0.53 | 1.17 | 0.50 | 0.81 | 0.53 |
| 2014 | 0.17 | 1.16 | 0.84 | 1.65 | 0.98 | 1.16 | 0.84 |
| 2015 | 0.21 | 0.98 | 0.73 | 1.99 | 1.36 | 0.98 | 0.73 |
| 2016 | -0.15 | -1.62 | -1.87 | -0.56 | -1.10 | -1.62 | -1.87 |
| 2017 | -0.02 | 0.47 | 0.24 | 0.06 | -0.23 | 0.47 | 0.24 |
| 2018 | 0.04 | -0.13 | -0.33 | -0.47 | -0.84 | -0.13 | -0.33 |
| 2019 | 0.33 | -0.10 | -0.30 | 0.05 | -0.49 | -0.10 | -0.30 |
| 2020 | 0.17 | 0.26 | 0.09 | -0.33 | -0.75 | 0.26 | 0.09 |
| 2021 | 0.26 | 1.36 | 1.13 | 0.97 | 0.40 | 1.36 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.34

- Top 1% of name-days: -119% of the gross P&L (22% of the absolute contributions); top 10 names: 96%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.11% against 1.04%).
- Against the market: long side 0.44% a year (Sharpe 0.21), short side 0.62% (Sharpe 0.29; positive = its names lagged the market); long share 41%. Raw: long 8.29%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.04% | -0.03 | 0.16 |
| mid | 38% | 0.40% | 0.30 | 0.30 |
| high | 65% | 0.68% | 0.31 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARWR@2004-09-03 | ARWR | 0.239% | 22.9% | 1247 |
| AMD@2004-01-02 | AMD | 0.159% | 15.3% | 1532 |
| SQ@2015-11-19 | SQ | 0.146% | 14.0% | 1279 |
| FB@2012-05-18 | FB | 0.109% | 10.5% | 2162 |
| ADNT@2016-10-31 | ADNT | 0.105% | 10.1% | 994 |
| CWEI@2004-01-02 |  | -0.095% | -9.1% | 1340 |
| NFLX@2004-01-02 | NFLX | 0.089% | 8.6% | 2517 |
| TDSC@2004-01-02 | DDD | 0.084% | 8.0% | 2236 |
| SOLR@2008-07-24 |  | 0.084% | 8.0% | 506 |
| ESPR@2013-06-26 | ESPR | 0.083% | 8.0% | 1750 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-06-18 | ARWR@2004-09-03 | ARWR | 0.05011 | 24.0% | 1.2042% | 11.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00550 | 74.6% | -0.4106% | -3.9% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.01139 | -35.5% | 0.4043% | 3.9% |  |
| 2018-07-02 | ARWR@2004-09-03 | ARWR | 0.04263 | 9.3% | 0.3980% | 3.8% |  |
| 2018-06-11 | ARWR@2004-09-03 | ARWR | 0.04884 | 7.8% | 0.3790% | 3.6% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | -0.01454 | 26.0% | -0.3781% | -3.6% |  |
| 2018-05-08 | PI@2016-07-21 | PI | -0.01314 | 28.1% | -0.3697% | -3.5% |  |
| 2021-06-02 | DPHC@2019-04-17 | RIDE | -0.01734 | 19.7% | -0.3425% | -3.3% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00628 | -53.9% | -0.3383% | -3.2% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | 0.01170 | 28.7% | 0.3357% | 3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: -31% of the gross P&L (17% of the absolute contributions); top 10 names: 66%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 1.33% against 1.48%).
- Against the market: long side 1.24% a year (Sharpe 0.38), short side 0.27% (Sharpe 0.07; positive = its names lagged the market); long share 82%. Raw: long 8.74%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.09% | 0.04 | 0.13 |
| mid | 43% | 0.64% | 0.25 | 0.28 |
| high | 51% | 0.75% | 0.22 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.580% | 39.2% | 599 |
| ZYNE@2015-08-05 | ZYNE | 0.548% | 37.0% | 29 |
| NLNK@2011-11-11 | NLNK | -0.459% | -31.1% | 57 |
| MNK@2013-07-01 | MNK | 0.407% | 27.5% | 179 |
| OPK@2007-06-13 | OPK | -0.365% | -24.7% | 42 |
| ARWR@2004-09-03 | ARWR | 0.305% | 20.6% | 161 |
| ESPR@2013-06-26 | ESPR | -0.251% | -17.0% | 575 |
| SEDG@2015-03-26 | SEDG | 0.236% | 15.9% | 400 |
| WDC@2004-01-02 | WDC | -0.227% | -15.3% | 830 |
| CENX@2004-01-02 | CENX | 0.203% | 13.7% | 427 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.11208 | -35.5% | 3.9792% | 26.9% |  |
| 2018-04-12 | NLNK@2011-11-11 | NLNK | -0.24169 | 8.7% | -2.1016% | -14.2% |  |
| 2017-08-03 | SEDG@2015-03-26 | SEDG | 0.09750 | 20.8% | 2.0268% | 13.7% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.03450 | 52.5% | 1.8114% | 12.3% |  |
| 2017-12-13 | FNSR@2004-01-02 | FNSR | -0.07535 | 22.8% | -1.7179% | -11.6% |  |
| 2017-11-09 | OPK@2007-06-13 | OPK | 0.10659 | -16.0% | -1.7105% | -11.6% |  |
| 2018-04-17 | NLNK@2011-11-11 | NLNK | -0.15137 | 10.8% | -1.6330% | -11.1% |  |
| 2018-03-23 | WDC@2004-01-02 | WDC | 0.17806 | -8.4% | -1.4993% | -10.2% |  |
| 2017-08-17 | ESPR@2013-06-26 | ESPR | 0.19777 | -6.9% | -1.3632% | -9.2% |  |
| 2017-12-18 | TWTR@2013-11-07 | TWTR | -0.11025 | 11.0% | -1.2151% | -8.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.14 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **89,609**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
