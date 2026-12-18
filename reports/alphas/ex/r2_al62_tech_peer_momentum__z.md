# r2_al62_tech_peer_momentum__z

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 21, all peers, winsorised z in place of rank.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.38 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.37 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 15% / 54% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.29 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.01% / -0.62% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.26 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.01 | -0.06 |
| residual Sharpe after momentum and reversal | 0.38 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.15 |
| rank IC x 100 | -0.04 | -0.09 |
| IC t-stat | -0.29 | -0.68 |
| P&L t-stat, gross, unsmoothed | 0.02 | -0.22 |
| Sharpe, gross, best-net half-life | 0.47 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.47 | **0.38** | 0.26 | -0.03 | 0.16 |
| unsmoothed (h0) | 0.01 | 0.14 | 0.05 | -0.16 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.09 | 0.14 | -0.02 | 0.03 | -0.02 | 0.37 | 0.04 | 0.16 | 0.10 | -0.17 | -0.19 | -0.24 | -0.20 | 0.17 | 0.19 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.42 | 0.01 | -4.16% | 3.92% | 31.1% |
| 2 | -0.86 | -0.15 | -2.50% | 1.82% | 14.5% |
| 5 | -0.63 | -0.10 | -1.84% | 1.31% | 10.4% |
| 10 | -0.38 | 0.06 | -1.10% | 1.03% | 8.2% |
| 20 | -0.09 | 0.27 | -0.27% | 0.81% | 6.4% |
| 40 | 0.12 | 0.42 | 0.37% | 0.65% | 5.1% |
| 60 | 0.19 | 0.47 | 0.58% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.05 | -0.09 | -0.07 | -0.11 | -0.05 | -0.04 | -0.01 | 0.00 | -0.02 | -0.04 | 0.05 | 0.15 | 0.23 | 0.22 | 0.21 | 0.23 | 0.18 | 0.22 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.25 | -0.10 | 0.27 | -1.56 | 0.25 | -0.10 |
| 2013 | 0.21 | 2.53 | 2.21 | 1.95 | -0.01 | 2.53 | 2.21 |
| 2014 | 0.23 | 0.53 | 0.27 | 1.12 | -0.31 | 0.53 | 0.27 |
| 2015 | 0.14 | 1.00 | 0.77 | 0.16 | -1.19 | 1.00 | 0.77 |
| 2016 | -0.85 | -1.35 | -1.68 | -2.08 | -3.43 | -1.35 | -1.68 |
| 2017 | -0.00 | 0.11 | -0.20 | 0.05 | -1.57 | 0.11 | -0.20 |
| 2018 | 0.47 | 0.58 | 0.28 | 0.34 | -1.29 | 0.58 | 0.28 |
| 2019 | -0.42 | -0.14 | -0.50 | 0.14 | -1.31 | -0.14 | -0.50 |
| 2020 | -0.31 | 0.52 | 0.31 | -0.32 | -1.30 | 0.52 | 0.31 |
| 2021 | -0.05 | 0.77 | 0.51 | -0.60 | -2.07 | 0.77 | 0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.47

- Top 1% of name-days: 57% of the gross P&L (15% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.03% against 1.41%).
- Against the market: long side 2.01% a year (Sharpe 0.59), short side -0.62% (Sharpe -0.24; positive = its names lagged the market); long share 145%. Raw: long 9.88%, short -8.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 0.91% | 0.61 | 0.27 |
| mid | -7% | -0.09% | -0.06 | 0.31 |
| high | 42% | 0.59% | 0.41 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.156% | 11.1% | 1911 |
| TROX@2012-06-18 | TROX | 0.140% | 10.0% | 1342 |
| SPWRA@2008-09-30 | SPWR | 0.128% | 9.1% | 2331 |
| ICPT@2012-10-11 | ICPT | 0.122% | 8.7% | 2014 |
| MODI@2004-01-02 | MOD | 0.110% | 7.9% | 2025 |
| TDSC@2004-01-02 | DDD | 0.108% | 7.7% | 2434 |
| DVAX@2004-02-19 | DVAX | -0.091% | -6.5% | 1029 |
| JAKK@2004-01-02 | JAKK | 0.090% | 6.4% | 269 |
| GPRO@2014-06-26 | GPRO | 0.083% | 5.9% | 1244 |
| ARVN@2018-09-27 | ARVN | -0.083% | -5.9% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00501 | 295.4% | 1.4801% | 10.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00483 | 230.9% | 1.1156% | 7.9% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00967 | 72.7% | -0.7028% | -5.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00347 | 168.1% | 0.5828% | 4.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00349 | 140.1% | 0.4887% | 3.5% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00610 | 76.3% | 0.4657% | 3.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00489 | 95.1% | -0.4651% | -3.3% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00920 | -48.4% | -0.4458% | -3.2% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00623 | -69.4% | 0.4321% | 3.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00222 | 193.5% | 0.4303% | 3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: 6076% of the gross P&L (14% of the absolute contributions); top 10 names: 4198%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.33% against 0.01%).
- Against the market: long side 1.32% a year (Sharpe 0.42), short side -1.30% (Sharpe -0.46; positive = its names lagged the market); long share 6063%. Raw: long 9.17%, short -9.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 170% | 0.03% | 0.02 | 0.26 |
| mid | 1034% | 0.15% | 0.10 | 0.31 |
| high | -1103% | -0.16% | -0.12 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.257% | 1740.6% | 1911 |
| ICPT@2012-10-11 | ICPT | 0.173% | 1174.4% | 2014 |
| PTLA@2013-05-22 |  | -0.117% | -796.0% | 1446 |
| SGMS@2004-01-02 | SGMS | -0.110% | -744.8% | 2517 |
| EDIT@2016-02-03 | EDIT | 0.109% | 738.0% | 735 |
| ITCI@2014-01-31 | ITCI | 0.106% | 721.8% | 1595 |
| AVAV@2007-01-23 | AVAV | 0.105% | 714.0% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.093% | 630.7% | 1742 |
| FCEL@2004-01-02 | FCEL | 0.090% | 612.1% | 273 |
| SABR@2014-04-17 | SABR | -0.087% | -593.0% | 1050 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00451 | 295.4% | 1.3315% | 904.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00566 | 193.5% | 1.0955% | 743.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00352 | 230.9% | 0.8118% | 551.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00226 | 281.1% | 0.6344% | 430.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00447 | 120.1% | 0.5370% | 364.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00362 | 119.6% | -0.4328% | -293.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00370 | 112.2% | -0.4150% | -281.8% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00474 | 78.7% | -0.3729% | -253.2% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | -0.00705 | 51.9% | -0.3655% | -248.1% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00427 | -82.8% | 0.3534% | 240.0% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.03 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **58,704**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
