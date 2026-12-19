# r2_an32_pt_rev_own_prev__sign

As main with the sign of dT (direction only; unchanged = 0).

Family AN, catalogue idea AN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.54 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.61 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -28% / 21% / 20% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.28 |
| IC t-stat (Newey-West, 10 lags) | 3.98 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 7% |
| event IC (scored names only), mean / t-stat | 0.0055 / 2.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 1.58% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.35% / 0.90% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.49 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.40 | 0.36 |
| residual Sharpe after momentum and reversal | 0.54 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.53 |
| rank IC x 100 | 0.41 | 0.49 |
| IC t-stat | 3.98 | 4.02 |
| P&L t-stat, gross, unsmoothed | 1.28 | 1.18 |
| Sharpe, gross, best-net half-life | 0.60 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.60 | **0.54** | 0.71 | -0.00 | 0.74 |
| unsmoothed (h0) | 0.40 | 0.30 | 0.56 | -0.09 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.14 | 0.15 | 0.04 | -0.04 | -0.04 | 0.81 | -0.02 | 0.36 | 0.18 | -0.36 | -0.33 | -0.28 | -0.24 | 0.26 | 0.72 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.40 | 0.02% | 1.50% | 11.9% |
| 2 | -0.07 | 0.23 | -0.31% | 1.05% | 8.4% |
| 5 | -0.10 | 0.17 | -0.42% | 0.86% | 6.8% |
| 10 | -0.04 | 0.20 | -0.16% | 0.70% | 5.6% |
| 20 | 0.13 | 0.34 | 0.48% | 0.56% | 4.4% |
| 40 | 0.34 | 0.52 | 1.25% | 0.44% | 3.5% |
| 60 | 0.42 | 0.60 | 1.58% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.40 | 0.39 | 0.40 | 0.39 | 0.38 | 0.37 | 0.38 | 0.36 | 0.37 | 0.37 | 0.36 | 0.35 | 0.35 | 0.36 | 0.37 | 0.36 | 0.38 | 0.36 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 0.49 | 0.26 | 0.34 | -0.32 | 0.49 | 0.26 |
| 2013 | 0.67 | 1.34 | 1.08 | 1.61 | 1.00 | 1.34 | 1.08 |
| 2014 | 0.43 | 1.43 | 1.17 | 1.62 | 1.03 | 1.43 | 1.17 |
| 2015 | 0.40 | 1.12 | 0.95 | 1.19 | 0.76 | 1.12 | 0.95 |
| 2016 | -0.17 | -0.92 | -1.13 | -1.34 | -1.81 | -0.92 | -1.13 |
| 2017 | -0.09 | 1.20 | 1.00 | 0.35 | 0.07 | 1.20 | 1.00 |
| 2018 | 0.45 | 1.05 | 0.88 | 0.64 | 0.21 | 1.05 | 0.88 |
| 2019 | 0.37 | -1.21 | -1.37 | -0.43 | -0.89 | -1.21 | -1.37 |
| 2020 | 0.74 | 0.58 | 0.46 | 0.31 | -0.01 | 0.58 | 0.46 |
| 2021 | 1.05 | 1.57 | 1.42 | 0.74 | 0.32 | 1.57 | 1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.60

- Top 1% of name-days: -28% of the gross P&L (21% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 2.24% against 2.23%).
- Against the market: long side 1.35% a year (Sharpe 0.53), short side 0.90% (Sharpe 0.40; positive = its names lagged the market); long share 60%. Raw: long 9.21%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.18% | 0.17 | 0.17 |
| mid | 47% | 1.05% | 0.62 | 0.31 |
| high | 45% | 1.01% | 0.43 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZYNE@2015-08-05 | ZYNE | -0.129% | -5.8% | 425 |
| SQ@2015-11-19 | SQ | 0.119% | 5.3% | 1279 |
| FOSL@2004-01-02 | FOSL | -0.106% | -4.7% | 2053 |
| AMD@2004-01-02 | AMD | 0.095% | 4.3% | 1532 |
| NVDA@2004-01-02 | NVDA | 0.091% | 4.1% | 2517 |
| INHX@2004-06-04 |  | 0.089% | 4.0% | 40 |
| TDSC@2004-01-02 | DDD | 0.079% | 3.5% | 2434 |
| ESPR@2013-06-26 | ESPR | 0.070% | 3.2% | 1762 |
| CMG@2006-01-26 | CMG | 0.070% | 3.1% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.065% | 2.9% | 1324 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00994 | 87.7% | -0.8720% | -3.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00606 | 140.1% | 0.8495% | 3.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00521 | 145.0% | 0.7558% | 3.4% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.01088 | -55.7% | -0.6059% | -2.7% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.01382 | -35.5% | 0.4905% | 2.2% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00678 | 71.9% | -0.4876% | -2.2% |  |
| 2017-11-07 | PTBI@2014-12-19 | ABEO | 0.03837 | -12.1% | -0.4649% | -2.1% |  |
| 2015-11-04 | FBST@2004-01-02 | EFOI | 0.01256 | 37.0% | 0.4647% | 2.1% |  |
| 2017-11-15 | PTBI@2014-12-19 | ABEO | 0.03825 | 10.9% | 0.4179% | 1.9% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00478 | 81.6% | 0.3901% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: -3% of the gross P&L (20% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 1.47% against 1.77%).
- Against the market: long side 1.05% a year (Sharpe 0.32), short side 0.73% (Sharpe 0.22; positive = its names lagged the market); long share 59%. Raw: long 8.92%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.16% | 0.09 | 0.14 |
| mid | 24% | 0.42% | 0.20 | 0.29 |
| high | 67% | 1.19% | 0.36 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | 0.483% | 27.4% | 1286 |
| ZYNE@2015-08-05 | ZYNE | -0.284% | -16.1% | 126 |
| MNK@2013-07-01 | MNK | 0.255% | 14.4% | 252 |
| NCMI@2007-02-08 | NCMI | 0.169% | 9.6% | 404 |
| AMD@2004-01-02 | AMD | 0.164% | 9.3% | 1078 |
| TSLA@2010-06-29 | TSLA | -0.151% | -8.5% | 2063 |
| ATW@2004-01-02 | ATW | -0.150% | -8.5% | 471 |
| FOSL@2004-01-02 | FOSL | -0.142% | -8.0% | 446 |
| WLL@2004-01-02 | WLL | 0.134% | 7.6% | 903 |
| SM@2004-01-02 | SM | -0.134% | -7.6% | 907 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.08152 | 51.7% | 4.2148% | 23.9% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.06639 | -35.5% | 2.3570% | 13.4% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.05972 | -34.1% | -2.0348% | -11.5% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.02962 | 52.5% | -1.5552% | -8.8% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | -0.06600 | 21.2% | -1.3999% | -7.9% |  |
| 2017-05-05 | NCMI@2007-02-08 | NCMI | -0.04690 | -26.1% | 1.2225% | 6.9% |  |
| 2017-09-27 | AXON@2015-06-11 | AXON | -0.11510 | 10.4% | -1.2001% | -6.8% |  |
| 2017-07-18 | NFLX@2004-01-02 | NFLX | 0.08306 | 13.5% | 1.1250% | 6.4% |  |
| 2017-08-03 | CENX@2004-01-02 | CENX | 0.05516 | -20.4% | -1.1236% | -6.4% |  |
| 2017-10-02 | ZGNX@2010-11-23 | ZGNX | 0.09524 | 11.0% | 1.0462% | 5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.34 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **90,988**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
