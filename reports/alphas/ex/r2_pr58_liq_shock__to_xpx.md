# r2_pr58_liq_shock__to_xpx

As __to, after removing the price trend, the 21-session return and sum of |r|.

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.09 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.95 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 20% / 14% / 9% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.25 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.58 |
| Sharpe, net, traded one session later | 0.56 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 0.99% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 0.60% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.46 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.38 | 0.05 |
| residual Sharpe after momentum and reversal | 1.09 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.46 |
| rank IC x 100 | 0.02 | 0.06 |
| IC t-stat | 0.25 | 0.52 |
| P&L t-stat, gross, unsmoothed | 1.18 | 0.16 |
| Sharpe, gross, best-net half-life | 0.95 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.95 | **1.09** | -0.07 | -0.02 | 0.04 |
| unsmoothed (h0) | 0.38 | 0.38 | -0.04 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | -0.28 | 0.07 | -0.04 | -0.03 | -0.21 | 0.06 | -0.20 | 0.42 | 0.26 | 0.22 | 0.30 | 0.24 | -0.23 | 0.35 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | 0.38 | -0.98% | 1.35% | 10.7% |
| 2 | -0.32 | 0.40 | -0.52% | 0.91% | 7.2% |
| 5 | -0.21 | 0.41 | -0.33% | 0.75% | 5.9% |
| 10 | -0.02 | 0.51 | -0.03% | 0.61% | 4.9% |
| 20 | 0.24 | 0.69 | 0.39% | 0.50% | 3.9% |
| 40 | 0.47 | 0.87 | 0.78% | 0.42% | 3.3% |
| 60 | 0.58 | 0.95 | 0.99% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.04 | 0.06 | 0.07 | 0.08 | 0.07 | 0.07 | 0.08 | 0.10 | 0.10 | 0.10 | 0.10 | 0.12 | 0.12 | 0.15 | 0.16 | 0.18 | 0.19 | 0.22 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 1.36 | 0.84 | 1.51 | 0.25 | 1.36 | 0.84 |
| 2013 | 0.05 | -0.62 | -1.14 | -1.07 | -2.46 | -0.62 | -1.14 |
| 2014 | 0.25 | 1.45 | 1.01 | 0.38 | -0.84 | 1.45 | 1.01 |
| 2015 | 0.04 | -0.01 | -0.37 | 0.68 | -0.41 | -0.01 | -0.37 |
| 2016 | 0.02 | 3.62 | 3.22 | 1.73 | 0.55 | 3.62 | 3.22 |
| 2017 | -0.16 | 0.72 | 0.25 | 0.05 | -1.25 | 0.72 | 0.25 |
| 2018 | -0.27 | -0.24 | -0.66 | -0.69 | -1.86 | -0.24 | -0.66 |
| 2019 | -0.26 | 0.59 | 0.15 | -0.16 | -1.46 | 0.59 | 0.15 |
| 2020 | -0.44 | 0.58 | 0.28 | -0.99 | -1.62 | 0.58 | 0.28 |
| 2021 | 0.80 | 1.83 | 1.57 | 2.11 | 1.45 | 1.83 | 1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.95

- Top 1% of name-days: 20% of the gross P&L (14% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.55% against 1.63%).
- Against the market: long side 1.05% a year (Sharpe 1.00), short side 0.60% (Sharpe 0.46; positive = its names lagged the market); long share 64%. Raw: long 8.90%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.02% | 0.01 | 0.35 |
| mid | 59% | 0.96% | 0.80 | 0.34 |
| high | 40% | 0.65% | 0.60 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.073% | 4.5% | 2014 |
| GME@2004-01-02 | GME | 0.073% | 4.5% | 2285 |
| NFLX@2004-01-02 | NFLX | -0.058% | -3.6% | 2517 |
| FLGT@2016-09-29 | FLGT | 0.056% | 3.5% | 442 |
| GPAC@2015-10-29 | PRPL | 0.045% | 2.7% | 442 |
| VVUS@2004-01-02 | VVUS | 0.044% | 2.7% | 593 |
| WRLD@2004-01-02 | WRLD | -0.043% | -2.6% | 2421 |
| TNDM@2013-11-14 | TNDM | -0.042% | -2.6% | 903 |
| AEGR@2010-10-22 | AEGR | 0.040% | 2.5% | 817 |
| STMP@2004-01-02 |  | -0.040% | -2.4% | 2375 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00230 | 281.1% | 0.6454% | 4.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00222 | 168.1% | -0.3725% | -2.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00160 | 199.7% | 0.3196% | 2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00210 | 145.0% | 0.3047% | 1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00122 | 230.9% | -0.2823% | -1.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00157 | 146.0% | -0.2296% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00116 | 193.5% | 0.2242% | 1.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00254 | 86.9% | 0.2209% | 1.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00168 | 112.4% | -0.1889% | -1.2% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00243 | 77.5% | 0.1883% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: 72% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.64% against 0.62%).
- Against the market: long side 0.53% a year (Sharpe 0.58), short side 0.12% (Sharpe 0.11; positive = its names lagged the market); long share 82%. Raw: long 8.38%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.07% | 0.05 | 0.34 |
| mid | 33% | 0.20% | 0.22 | 0.34 |
| high | 57% | 0.35% | 0.39 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.046% | 7.4% | 2014 |
| STMP@2004-01-02 |  | -0.042% | -6.8% | 2363 |
| TLRY@2018-07-19 | TLRY | 0.042% | 6.8% | 588 |
| RH@2012-11-02 | RH | -0.034% | -5.5% | 2055 |
| CWH@2016-10-07 | CWH | 0.034% | 5.4% | 1070 |
| Z@2011-07-20 | Z | -0.033% | -5.4% | 2391 |
| AVII@2004-01-02 | SRPT | -0.033% | -5.3% | 2328 |
| FLGT@2016-09-29 | FLGT | 0.033% | 5.3% | 442 |
| AMHC@2004-01-02 | TVTY | -0.032% | -5.1% | 2418 |
| EHTH@2006-10-13 | EHTH | 0.030% | 4.8% | 1726 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00124 | 281.1% | 0.3486% | 5.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00138 | 172.2% | 0.2370% | 3.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00102 | 199.7% | 0.2046% | 3.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00121 | 168.1% | -0.2038% | -3.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00102 | 193.5% | 0.1969% | 3.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00148 | 130.4% | 0.1930% | 3.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00055 | 295.4% | 0.1621% | 2.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00103 | 146.0% | -0.1506% | -2.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00116 | 121.7% | 0.1406% | 2.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00116 | 119.6% | 0.1388% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | -0.16 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **37,340**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
