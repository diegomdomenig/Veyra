# r2_ea4_rev_surp_z__loss

EA4 main score on releases with a loss (actual EPS < 0; catalogue: stronger there).

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.12** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.03 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.12 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -362% / 19% / -97% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.42 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 0.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 4.1% |
| cost-model cost a year | 3.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / -0.30% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.26 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | -0.02 | -0.13 |
| residual Sharpe after momentum and reversal | -0.03 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.29 |
| rank IC x 100 | 0.15 | 0.22 |
| IC t-stat | 2.42 | 3.37 |
| P&L t-stat, gross, unsmoothed | -0.05 | -0.41 |
| Sharpe, gross, best-net half-life | 0.12 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.12 | **-0.03** | 0.35 | 0.04 | 0.11 |
| unsmoothed (h0) | -0.02 | -0.08 | 0.28 | -0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | 0.07 | 0.02 | -0.04 | 0.07 | 0.31 | -0.03 | 0.19 | 0.07 | -0.16 | -0.15 | -0.13 | -0.09 | 0.24 | 0.15 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | -0.02 | -2.89% | 2.55% | 20.2% |
| 2 | -0.42 | -0.11 | -2.39% | 1.51% | 12.0% |
| 5 | -0.23 | 0.02 | -1.12% | 0.98% | 7.8% |
| 10 | -0.12 | 0.08 | -0.57% | 0.73% | 5.8% |
| 20 | -0.07 | 0.11 | -0.35% | 0.61% | 4.8% |
| 40 | -0.05 | 0.11 | -0.25% | 0.54% | 4.3% |
| 60 | -0.04 | 0.12 | -0.17% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.19 | 0.19 | 0.16 | 0.15 | 0.16 | 0.17 | 0.17 | 0.23 | 0.22 | 0.22 | 0.19 | 0.20 | 0.21 | 0.23 | 0.23 | 0.21 | 0.24 | 0.20 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | -0.70 | -0.84 | 0.60 | 0.29 | -0.70 | -0.84 |
| 2013 | -0.08 | 1.68 | 1.51 | 1.12 | 0.73 | 1.68 | 1.51 |
| 2014 | -0.18 | 1.16 | 1.00 | -1.72 | -2.20 | 1.16 | 1.00 |
| 2015 | 0.40 | -0.03 | -0.20 | 2.13 | 1.70 | -0.03 | -0.20 |
| 2016 | 0.15 | -2.99 | -3.16 | -0.56 | -0.98 | -2.99 | -3.16 |
| 2017 | 0.17 | 0.93 | 0.76 | 0.26 | -0.23 | 0.93 | 0.76 |
| 2018 | 0.01 | 0.87 | 0.72 | -1.11 | -1.58 | 0.87 | 0.72 |
| 2019 | 0.24 | -0.02 | -0.19 | -1.08 | -1.49 | -0.02 | -0.19 |
| 2020 | 0.56 | 0.32 | 0.17 | 0.51 | 0.12 | 0.32 | 0.17 |
| 2021 | 0.05 | -0.20 | -0.37 | -0.35 | -0.83 | -0.20 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.12

- Top 1% of name-days: -362% of the gross P&L (19% of the absolute contributions); top 10 names: -97%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.53% against 0.58%).
- Against the market: long side 0.84% a year (Sharpe 0.13), short side -0.30% (Sharpe -0.05; positive = its names lagged the market); long share 154%. Raw: long 8.31%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -100% | -0.58% | -0.18 | 0.40 |
| mid | 169% | 0.98% | 0.33 | 0.35 |
| high | 32% | 0.18% | 0.09 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | -0.276% | -47.6% | 926 |
| ACAD@2004-05-27 | ACAD | -0.232% | -40.1% | 2218 |
| DXCM@2005-04-14 | DXCM | 0.230% | 39.7% | 2366 |
| CARA@2014-01-31 | CARA | -0.227% | -39.2% | 1382 |
| TSRO@2012-06-28 |  | -0.200% | -34.6% | 738 |
| BCRX@2004-01-02 | BCRX | -0.200% | -34.5% | 970 |
| AGIO@2013-07-24 | AGIO | -0.198% | -34.2% | 1864 |
| ARNA@2004-01-02 | ARNA | 0.187% | 32.3% | 1565 |
| JUNO@2014-12-19 |  | 0.182% | 31.4% | 476 |
| KPTI@2013-11-06 | KPTI | 0.174% | 30.1% | 1699 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.01388 | 92.4% | 1.2823% | 22.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00739 | 168.1% | -1.2419% | -21.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00931 | 130.4% | 1.2142% | 21.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00703 | 172.2% | 1.2112% | 20.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00649 | 170.8% | 1.1079% | 19.1% |  |
| 2012-07-30 | INFN@2007-06-07 | INFN | -0.26133 | -4.1% | 1.0758% | 18.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00882 | 120.1% | -1.0598% | -18.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00978 | 103.9% | -1.0158% | -17.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00591 | 171.6% | -1.0147% | -17.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00912 | 108.0% | -0.9851% | -17.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: -735% of the gross P&L (17% of the absolute contributions); top 10 names: 325%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.10% against -0.11%).
- Against the market: long side 2.04% a year (Sharpe 0.27), short side -2.17% (Sharpe -0.30; positive = its names lagged the market); long share -1619%. Raw: long 9.70%, short -9.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 116% | -0.13% | -0.03 | 0.38 |
| mid | -1192% | 1.31% | 0.29 | 0.33 |
| high | 1175% | -1.29% | -0.41 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| QURE@2014-02-05 | QURE | -0.515% | 468.3% | 486 |
| OYOG@2004-01-02 | GEOS | 0.481% | -436.7% | 374 |
| KMRT@2004-01-02 | SHLD | -0.458% | 416.6% | 684 |
| ONCE@2015-01-30 | ONCE | -0.432% | 392.9% | 585 |
| AVII@2004-01-02 | SRPT | -0.338% | 307.0% | 1419 |
| CONN@2004-01-02 | CONN | 0.315% | -286.3% | 78 |
| ZGNX@2010-11-23 | ZGNX | 0.300% | -272.3% | 755 |
| LE@2014-04-07 | LE | 0.291% | -264.8% | 365 |
| FRO@2004-01-02 | FRO | -0.274% | 249.2% | 148 |
| CSIQ@2006-11-09 | CSIQ | 0.274% | -248.8% | 183 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.03069 | 120.1% | -3.6856% | 335.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.01569 | 170.8% | -2.6786% | 243.7% |  |
| 2013-07-15 | CSIQ@2006-11-09 | CSIQ | 0.11723 | 20.6% | 2.4157% | -219.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.01300 | 172.2% | 2.2394% | -203.7% |  |
| 2020-02-06 | DB@2004-01-02 | DB | 0.14631 | 13.8% | 2.0236% | -184.1% |  |
| 2015-02-06 | OYOG@2004-01-02 | GEOS | -0.23812 | -7.9% | 1.8810% | -171.1% |  |
| 2013-07-17 | AVAV@2007-01-23 | AVAV | 0.12782 | 14.1% | 1.8074% | -164.4% |  |
| 2015-02-05 | CONN@2004-01-02 | CONN | 0.07363 | 24.4% | 1.7997% | -163.7% |  |
| 2019-01-17 | SIG@2004-11-16 | SIG | 0.06261 | -24.7% | -1.5447% | 140.5% |  |
| 2014-07-24 | QDEL@2004-01-02 | QDEL | 0.21080 | -7.0% | -1.4813% | 134.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.23 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **30,578**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
