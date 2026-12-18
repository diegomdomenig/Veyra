# r2_pr58_liq_shock__dv21_xpx

As __dv63_xpx with a 21-session current window (plateau).

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.04** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.03 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.10 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 14% / 7% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.83 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.64 |
| Sharpe, net, traded one session later | 0.62 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 1.03% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 1.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 0.84 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.50 | 0.29 |
| residual Sharpe after momentum and reversal | 1.03 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 0.81 |
| rank IC x 100 | 0.06 | -0.06 |
| IC t-stat | 0.83 | -0.70 |
| P&L t-stat, gross, unsmoothed | 1.57 | 0.95 |
| Sharpe, gross, best-net half-life | 1.04 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 | 0.53 |
| best-net half-life | 60 | 60 |
| style R² | 0.36 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.04 | **1.03** | 0.04 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.50 | 0.44 | 0.02 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.01 | -0.23 | 0.11 | -0.04 | -0.05 | 0.03 | 0.04 | -0.00 | 0.54 | 0.07 | 0.09 | 0.12 | 0.13 | -0.05 | 0.36 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | 0.50 | -0.80% | 1.36% | 10.8% |
| 2 | -0.29 | 0.46 | -0.47% | 0.95% | 7.5% |
| 5 | -0.17 | 0.48 | -0.28% | 0.78% | 6.2% |
| 10 | 0.04 | 0.60 | 0.06% | 0.64% | 5.1% |
| 20 | 0.31 | 0.79 | 0.49% | 0.51% | 4.0% |
| 40 | 0.54 | 0.96 | 0.85% | 0.42% | 3.3% |
| 60 | 0.64 | 1.04 | 1.03% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.08 | 0.11 | 0.11 | 0.11 | 0.11 | 0.12 | 0.13 | 0.15 | 0.16 | 0.16 | 0.17 | 0.19 | 0.18 | 0.20 | 0.21 | 0.23 | 0.25 | 0.27 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 1.02 | 0.55 | 1.03 | -0.30 | 1.02 | 0.55 |
| 2013 | 0.00 | -0.23 | -0.78 | -0.81 | -2.35 | -0.23 | -0.78 |
| 2014 | 0.14 | 1.13 | 0.70 | 0.30 | -0.85 | 1.13 | 0.70 |
| 2015 | 0.20 | 0.32 | -0.09 | 1.42 | 0.21 | 0.32 | -0.09 |
| 2016 | -0.11 | 2.12 | 1.67 | 0.97 | -0.23 | 2.12 | 1.67 |
| 2017 | -0.15 | 0.91 | 0.45 | 0.13 | -1.19 | 0.91 | 0.45 |
| 2018 | -0.08 | 0.54 | 0.10 | 0.02 | -1.25 | 0.54 | 0.10 |
| 2019 | -0.16 | 0.81 | 0.41 | 0.24 | -0.94 | 0.81 | 0.41 |
| 2020 | -0.24 | 1.57 | 1.19 | -0.55 | -1.19 | 1.57 | 1.19 |
| 2021 | 0.83 | 1.64 | 1.38 | 1.97 | 1.35 | 1.64 | 1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.04

- Top 1% of name-days: -13% of the gross P&L (14% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 1.69% against 1.67%).
- Against the market: long side 0.65% a year (Sharpe 0.66), short side 1.03% (Sharpe 0.80; positive = its names lagged the market); long share 39%. Raw: long 8.51%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.04% | -0.02 | 0.36 |
| mid | 62% | 1.03% | 0.78 | 0.35 |
| high | 40% | 0.67% | 0.78 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.081% | 4.8% | 2285 |
| ICPT@2012-10-11 | ICPT | 0.064% | 3.8% | 2014 |
| NFLX@2004-01-02 | NFLX | -0.054% | -3.2% | 2517 |
| FLGT@2016-09-29 | FLGT | 0.042% | 2.5% | 442 |
| STMP@2004-01-02 |  | -0.042% | -2.5% | 2475 |
| WRLD@2004-01-02 | WRLD | -0.041% | -2.5% | 2517 |
| UBNT@2011-10-14 | UI | -0.041% | -2.5% | 2307 |
| GPAC@2015-10-29 | PRPL | 0.039% | 2.4% | 442 |
| TLRY@2018-07-19 | TLRY | 0.039% | 2.3% | 588 |
| AEGR@2010-10-22 | AEGR | 0.037% | 2.2% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00182 | 281.1% | 0.5121% | 3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00149 | 230.9% | -0.3432% | -2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00167 | 168.1% | -0.2812% | -1.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00184 | 109.7% | -0.2023% | -1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00098 | 199.7% | 0.1956% | 1.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00271 | 68.6% | -0.1856% | -1.1% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00210 | 86.9% | 0.1824% | 1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00101 | 172.2% | 0.1731% | 1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00088 | 193.5% | 0.1711% | 1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00123 | 134.8% | 0.1655% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: 20% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.82% against 0.81%).
- Against the market: long side 0.30% a year (Sharpe 0.36), short side 0.53% (Sharpe 0.50; positive = its names lagged the market); long share 36%. Raw: long 8.15%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.06% | -0.04 | 0.35 |
| mid | 47% | 0.38% | 0.37 | 0.34 |
| high | 60% | 0.49% | 0.61 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | -0.048% | -5.9% | 2463 |
| ICPT@2012-10-11 | ICPT | 0.040% | 4.9% | 2014 |
| GME@2004-01-02 | GME | 0.039% | 4.9% | 2285 |
| AMHC@2004-01-02 | TVTY | -0.031% | -3.8% | 2517 |
| RH@2012-11-02 | RH | -0.030% | -3.7% | 2055 |
| APA@2004-01-02 | APA | 0.030% | 3.7% | 2496 |
| KPTI@2013-11-06 | KPTI | -0.029% | -3.6% | 1699 |
| NTLA@2016-05-06 | NTLA | 0.029% | 3.6% | 1048 |
| AVII@2004-01-02 | SRPT | -0.028% | -3.5% | 2328 |
| EHTH@2006-10-13 | EHTH | 0.028% | 3.4% | 1824 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00094 | 281.1% | 0.2643% | 3.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00112 | 168.1% | -0.1884% | -2.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00128 | 130.4% | 0.1670% | 2.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00094 | 172.2% | 0.1625% | 2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00080 | 193.5% | 0.1550% | 1.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00081 | 170.8% | 0.1375% | 1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00090 | 151.2% | -0.1364% | -1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00088 | 145.0% | -0.1276% | -1.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00104 | 121.7% | 0.1264% | 1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00054 | 230.9% | -0.1255% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | -0.11 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **37,718**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
