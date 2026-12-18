# r2_ea71_runup_reversal_into_release__z

EA71: minus the industry-relative move over the last k sessions over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); k = 3, W(2), regular reporters, JR weight; z-scored.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.02** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.15 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.02 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -715% / 26% / -388% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 0.82 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.35 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.67 |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -2.88 |
| annual return, net of 5 bps | -3.04% |
| daily turnover | 21.7% |
| cost-model cost a year | 15.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / -1.03% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 39% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | 0.24 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | -0.12 | 0.19 |
| residual Sharpe after momentum and reversal | -0.15 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | 0.26 |
| rank IC x 100 | 0.07 | 0.13 |
| IC t-stat | 0.82 | 1.54 |
| P&L t-stat, gross, unsmoothed | -0.35 | 0.55 |
| Sharpe, gross, best-net half-life | -0.04 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 | -0.25 |
| best-net half-life | 2 | 2 |
| style R² | 0.06 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.02 | **-0.15** | -0.04 | 0.19 | 0.07 |
| unsmoothed (h0) | -0.12 | -0.20 | -0.02 | 0.28 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.05 | 0.01 | -0.09 | 0.04 | -0.00 | -0.00 | -0.22 | 0.01 | -0.06 | 0.03 | 0.02 | 0.04 | 0.03 | 0.00 | 0.06 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | -0.12 | -7.46% | 6.20% | 49.2% |
| 2 | -0.60 | -0.04 | -3.04% | 2.74% | 21.7% |
| 5 | -0.67 | 0.02 | -1.94% | 1.86% | 14.7% |
| 10 | -0.81 | -0.15 | -2.03% | 1.48% | 11.7% |
| 20 | -0.63 | -0.20 | -1.23% | 0.64% | 5.1% |
| 40 | -0.68 | -0.32 | -1.26% | 0.47% | 3.8% |
| 60 | -0.73 | -0.39 | -1.33% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.08 | -0.04 | -0.05 | 0.14 | 0.01 | -0.03 | -0.03 | 0.00 | 0.07 | 0.05 | 0.03 | 0.12 | -0.02 | 0.03 | -0.09 | -0.16 | -0.05 | 0.03 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | -0.01 | -0.14 | -0.94 | -1.07 | -2.01 | 0.20 | -0.68 |
| 2015 | 0.15 | -0.48 | -1.37 | 0.01 | -1.02 | -0.78 | -1.59 |
| 2016 | 0.12 | -0.52 | -1.28 | -0.97 | -1.77 | 0.34 | -0.34 |
| 2017 | -0.02 | -0.09 | -1.08 | 0.31 | -0.42 | 0.26 | -0.54 |
| 2018 | 0.15 | -0.26 | -1.23 | 1.22 | 0.30 | 0.23 | -0.53 |
| 2019 | -0.31 | -0.27 | -1.02 | -1.33 | -1.75 | -1.74 | -2.27 |
| 2020 | 0.32 | 0.86 | 0.29 | -0.12 | -0.75 | 0.40 | -0.08 |
| 2021 | 0.09 | 0.50 | -0.31 | 1.71 | 0.73 | 1.06 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.02

- Top 1% of name-days: -715% of the gross P&L (26% of the absolute contributions); top 10 names: -388%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.06% against 0.06%).
- Against the market: long side 0.47% a year (Sharpe 0.20), short side -0.43% (Sharpe -0.18; positive = its names lagged the market); long share 1138%. Raw: long 4.77%, short -4.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -197% | -0.11% | -0.06 | 0.19 |
| mid | -69% | -0.04% | -0.03 | 0.19 |
| high | 367% | 0.21% | 0.14 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AA@2016-11-01 | AA | -0.137% | -238.3% | 526 |
| CBSH@2004-01-02 | CBSH | 0.135% | 233.7% | 805 |
| FRED@2004-01-02 | FRED | -0.124% | -214.4% | 83 |
| IIIN@2004-09-28 | IIIN | -0.111% | -192.3% | 704 |
| CRC@2014-12-01 | CRC | 0.106% | 184.8% | 125 |
| MRTN@2004-01-02 | MRTN | 0.103% | 178.4% | 1299 |
| PNFP@2004-01-02 | PNFP | -0.102% | -177.9% | 1351 |
| C@2004-01-02 | C | -0.091% | -157.6% | 988 |
| MTG@2004-01-02 | MTG | -0.090% | -155.6% | 646 |
| MTB@2004-01-02 | MTB | 0.087% | 150.9% | 1387 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-14 | CPHD@2004-01-02 | CPHD | 0.04794 | -21.6% | -1.0360% | -180.0% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.01195 | 81.1% | -0.9688% | -168.4% |  |
| 2019-07-18 | EGBN@2004-01-02 | EGBN | -0.03027 | -26.8% | 0.8099% | 140.7% |  |
| 2020-01-16 | HOMB@2006-06-23 | HOMB | 0.12482 | 6.4% | 0.8042% | 139.7% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.01174 | -54.0% | -0.6342% | -110.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00265 | 230.9% | 0.6120% | 106.3% |  |
| 2020-07-15 | EGBN@2004-01-02 | EGBN | 0.06661 | 9.0% | 0.5994% | 104.1% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00902 | 65.5% | -0.5910% | -102.7% |  |
| 2020-06-18 | ABM@2004-01-02 | ABM | 0.02891 | 20.0% | 0.5777% | 100.4% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | -0.00984 | -54.4% | 0.5354% | 93.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: 288% of the gross P&L (28% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.55% against -1.17%).
- Against the market: long side -0.50% a year (Sharpe -0.07), short side -0.63% (Sharpe -0.09; positive = its names lagged the market); long share 44%. Raw: long 3.23%, short -4.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 138% | -1.61% | -0.23 | 0.13 |
| mid | 12% | -0.14% | -0.03 | 0.12 |
| high | -50% | 0.58% | 0.13 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZAGG@2009-11-10 | ZAGG | 0.665% | -57.0% | 36 |
| VRAY@2016-03-31 | VRAY | -0.570% | 48.9% | 9 |
| JWN@2004-01-02 | JWN | 0.523% | -44.9% | 66 |
| NMBL@2013-12-13 | NMBL | 0.497% | -42.6% | 20 |
| VRA@2010-10-21 | VRA | -0.455% | 39.0% | 13 |
| KRNT@2015-04-02 | KRNT | -0.444% | 38.1% | 32 |
| FRAN@2011-07-22 | FRAN | 0.405% | -34.8% | 4 |
| OMER@2009-10-08 | OMER | -0.364% | 31.2% | 53 |
| GIII@2004-01-02 | GIII | -0.334% | 28.7% | 20 |
| DLTR@2004-01-02 | DLTR | 0.327% | -28.1% | 57 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.12247 | 50.9% | -6.2316% | 53.5% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | -0.09991 | -54.4% | 5.4359% | -46.7% |  |
| 2019-08-22 | JWN@2004-01-02 | JWN | 0.32161 | 15.9% | 5.1017% | -43.8% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.14928 | 33.8% | -5.0457% | 43.3% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.09018 | -54.0% | -4.8702% | 41.8% |  |
| 2017-03-07 | NMBL@2013-12-13 | NMBL | 0.10490 | 46.3% | 4.8548% | -41.7% |  |
| 2019-03-13 | VRA@2010-10-21 | VRA | -0.18347 | 21.8% | -4.0043% | 34.4% |  |
| 2019-03-01 | PBYI@2012-10-19 | PBYI | -0.07604 | 40.0% | -3.0403% | 26.1% |  |
| 2016-12-06 | FRAN@2011-07-22 | FRAN | 0.10340 | 28.8% | 2.9743% | -25.5% |  |
| 2018-12-06 | METH@2004-01-09 | MEI | -0.14515 | -19.8% | 2.8761% | -24.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.01 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **68,420**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
