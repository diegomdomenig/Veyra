# r2_al62_tech_peer_momentum

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 21 sessions, all peers (catalogue main).

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.52 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.51 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 14% / 39% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.45 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.22% / -0.55% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.39 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.03 | -0.04 |
| residual Sharpe after momentum and reversal | 0.52 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.29 |
| rank IC x 100 | -0.06 | -0.11 |
| IC t-stat | -0.45 | -0.79 |
| P&L t-stat, gross, unsmoothed | 0.10 | -0.14 |
| Sharpe, gross, best-net half-life | 0.59 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.59 | **0.52** | 0.25 | -0.03 | 0.16 |
| unsmoothed (h0) | 0.03 | 0.17 | 0.04 | -0.14 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.08 | 0.15 | -0.02 | 0.03 | -0.01 | 0.38 | 0.04 | 0.17 | 0.09 | -0.18 | -0.19 | -0.24 | -0.20 | 0.17 | 0.19 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.56 | 0.03 | -4.00% | 3.82% | 30.3% |
| 2 | -0.90 | -0.11 | -2.32% | 1.80% | 14.3% |
| 5 | -0.61 | -0.01 | -1.59% | 1.30% | 10.3% |
| 10 | -0.30 | 0.19 | -0.80% | 1.04% | 8.2% |
| 20 | 0.02 | 0.41 | 0.05% | 0.82% | 6.5% |
| 40 | 0.24 | 0.56 | 0.66% | 0.66% | 5.2% |
| 60 | 0.30 | 0.59 | 0.85% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.10 | -0.13 | -0.11 | -0.14 | -0.11 | -0.08 | -0.05 | -0.04 | -0.04 | -0.06 | 0.03 | 0.13 | 0.21 | 0.22 | 0.20 | 0.21 | 0.17 | 0.22 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.43 | 0.07 | 0.31 | -1.61 | 0.43 | 0.07 |
| 2013 | 0.24 | 2.62 | 2.26 | 1.99 | -0.08 | 2.62 | 2.26 |
| 2014 | 0.30 | 0.46 | 0.16 | 1.42 | -0.19 | 0.46 | 0.16 |
| 2015 | 0.08 | 1.19 | 0.95 | 0.16 | -1.34 | 1.19 | 0.95 |
| 2016 | -0.86 | -1.39 | -1.75 | -2.06 | -3.60 | -1.39 | -1.75 |
| 2017 | 0.04 | -0.15 | -0.48 | 0.21 | -1.58 | -0.15 | -0.48 |
| 2018 | 0.47 | 1.00 | 0.69 | 0.61 | -1.17 | 1.00 | 0.69 |
| 2019 | -0.46 | 0.22 | -0.15 | -0.11 | -1.79 | 0.22 | -0.15 |
| 2020 | -0.37 | 0.70 | 0.48 | -0.42 | -1.52 | 0.70 | 0.48 |
| 2021 | -0.19 | 0.95 | 0.68 | -0.89 | -2.54 | 0.95 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.59

- Top 1% of name-days: 63% of the gross P&L (14% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.35% against 1.68%).
- Against the market: long side 2.22% a year (Sharpe 0.68), short side -0.55% (Sharpe -0.23; positive = its names lagged the market); long share 133%. Raw: long 10.09%, short -8.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.02% | 0.72 | 0.27 |
| mid | -7% | -0.11% | -0.07 | 0.30 |
| high | 46% | 0.78% | 0.56 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.134% | 7.9% | 1911 |
| TROX@2012-06-18 | TROX | 0.133% | 7.9% | 1342 |
| SPWRA@2008-09-30 | SPWR | 0.128% | 7.6% | 2331 |
| DVAX@2004-02-19 | DVAX | -0.105% | -6.2% | 1029 |
| MODI@2004-01-02 | MOD | 0.101% | 6.0% | 2025 |
| TDSC@2004-01-02 | DDD | 0.090% | 5.3% | 2434 |
| MRNA@2018-12-07 | MRNA | 0.084% | 5.0% | 525 |
| ICPT@2012-10-11 | ICPT | 0.084% | 5.0% | 2014 |
| IDIX@2004-07-22 |  | 0.084% | 5.0% | 229 |
| ARVN@2018-09-27 | ARVN | -0.083% | -4.9% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00460 | 295.4% | 1.3579% | 8.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00446 | 230.9% | 1.0302% | 6.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00474 | 140.1% | 0.6644% | 4.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00349 | 168.1% | 0.5872% | 3.5% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00738 | 72.7% | -0.5360% | -3.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00493 | 95.1% | -0.4688% | -2.8% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00951 | -48.4% | -0.4608% | -2.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00227 | 171.6% | -0.3902% | -2.3% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00560 | -69.4% | 0.3885% | 2.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00292 | 119.6% | -0.3488% | -2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.03

- Top 1% of name-days: 1196% of the gross P&L (12% of the absolute contributions); top 10 names: 445%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.21% against 0.08%).
- Against the market: long side 1.48% a year (Sharpe 0.51), short side -1.39% (Sharpe -0.53; positive = its names lagged the market); long share 1654%. Raw: long 9.33%, short -9.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -34% | -0.03% | -0.02 | 0.25 |
| mid | 248% | 0.19% | 0.14 | 0.30 |
| high | -115% | -0.09% | -0.07 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.210% | 269.3% | 1911 |
| ICPT@2012-10-11 | ICPT | 0.179% | 229.7% | 2014 |
| SGMS@2004-01-02 | SGMS | -0.131% | -167.9% | 2517 |
| AVAV@2007-01-23 | AVAV | 0.097% | 124.1% | 2517 |
| EDIT@2016-02-03 | EDIT | 0.086% | 110.2% | 735 |
| SABR@2014-04-17 | SABR | -0.083% | -106.5% | 1050 |
| PTLA@2013-05-22 |  | -0.080% | -102.5% | 1446 |
| MGNX@2013-10-10 | MGNX | 0.070% | 89.3% | 1742 |
| SNTA@2007-02-06 | MDGL | -0.068% | -87.1% | 1319 |
| GTI@2004-01-02 |  | 0.068% | 86.6% | 712 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00418 | 295.4% | 1.2353% | 158.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00265 | 281.1% | 0.7463% | 95.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00215 | 230.9% | 0.4962% | 63.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00374 | 120.1% | 0.4491% | 57.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00221 | 193.5% | 0.4273% | 54.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00262 | 140.1% | 0.3673% | 47.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00295 | 119.6% | -0.3529% | -45.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00303 | 112.2% | -0.3396% | -43.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00217 | 145.0% | -0.3152% | -40.4% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | -0.00562 | 51.9% | -0.2914% | -37.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.02 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **53,272**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
