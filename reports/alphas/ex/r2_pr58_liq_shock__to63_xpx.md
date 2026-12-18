# r2_pr58_liq_shock__to63_xpx

As __to63, after removing the 63-session price trend, 63-session return and sum of |r|.

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.08 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.90 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 13% / 13% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.21 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 2.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 0.87% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.60% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.51 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.81 | 0.38 |
| residual Sharpe after momentum and reversal | 1.08 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.45 |
| rank IC x 100 | 0.17 | 0.13 |
| IC t-stat | 2.21 | 1.38 |
| P&L t-stat, gross, unsmoothed | 2.61 | 1.21 |
| Sharpe, gross, best-net half-life | 0.93 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.93 | **1.08** | -0.08 | -0.02 | 0.05 |
| unsmoothed (h0) | 0.81 | 0.84 | -0.08 | 0.04 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.05 | -0.16 | 0.03 | -0.03 | 0.07 | -0.21 | 0.07 | -0.19 | 0.25 | 0.27 | 0.20 | 0.23 | 0.20 | -0.23 | 0.24 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.21 | 0.81 | 0.34% | 0.69% | 5.5% |
| 2 | 0.35 | 0.82 | 0.54% | 0.49% | 3.9% |
| 5 | 0.38 | 0.83 | 0.59% | 0.43% | 3.4% |
| 10 | 0.41 | 0.84 | 0.62% | 0.40% | 3.2% |
| 20 | 0.44 | 0.85 | 0.67% | 0.37% | 2.9% |
| 40 | 0.50 | 0.89 | 0.77% | 0.34% | 2.7% |
| 60 | 0.56 | 0.93 | 0.87% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.17 | 0.17 | 0.18 | 0.18 | 0.18 | 0.18 | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 | 0.18 | 0.18 | 0.19 | 0.18 | 0.18 | 0.18 | 0.18 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 1.85 | 1.33 | 1.63 | 0.74 | 1.85 | 1.33 |
| 2013 | 0.14 | -0.10 | -0.57 | -0.31 | -1.13 | -0.10 | -0.57 |
| 2014 | 0.37 | 1.69 | 1.27 | 1.14 | 0.38 | 1.69 | 1.27 |
| 2015 | -0.02 | -0.17 | -0.54 | 0.14 | -0.46 | -0.17 | -0.54 |
| 2016 | 0.36 | 3.33 | 2.92 | 2.96 | 2.21 | 3.33 | 2.92 |
| 2017 | 0.14 | 0.52 | 0.08 | 0.85 | -0.01 | 0.52 | 0.08 |
| 2018 | -0.15 | -0.34 | -0.78 | 0.18 | -0.48 | -0.34 | -0.78 |
| 2019 | 0.06 | 0.75 | 0.32 | -0.12 | -0.90 | 0.75 | 0.32 |
| 2020 | -0.09 | 0.66 | 0.38 | 0.43 | 0.04 | 0.66 | 0.38 |
| 2021 | 0.61 | 1.41 | 1.13 | 1.62 | 1.21 | 1.41 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.93

- Top 1% of name-days: 38% of the gross P&L (13% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 1.33% against 1.46%).
- Against the market: long side 0.88% a year (Sharpe 0.85), short side 0.60% (Sharpe 0.52; positive = its names lagged the market); long share 59%. Raw: long 8.73%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.06% | -0.04 | 0.35 |
| mid | 59% | 0.86% | 0.76 | 0.34 |
| high | 45% | 0.65% | 0.62 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.069% | 4.7% | 2285 |
| NFLX@2004-01-02 | NFLX | -0.060% | -4.1% | 2517 |
| FLGT@2016-09-29 | FLGT | 0.055% | 3.7% | 442 |
| ICPT@2012-10-11 | ICPT | 0.054% | 3.7% | 2014 |
| GPAC@2015-10-29 | PRPL | 0.042% | 2.9% | 442 |
| AEGR@2010-10-22 | AEGR | 0.041% | 2.8% | 817 |
| UBNT@2011-10-14 | UI | -0.040% | -2.8% | 2307 |
| WRLD@2004-01-02 | WRLD | -0.037% | -2.5% | 2379 |
| IMGN@2004-01-02 | IMGN | 0.034% | 2.4% | 1308 |
| BLNK@2018-02-14 | BLNK | 0.034% | 2.3% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00167 | 281.1% | 0.4686% | 3.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00212 | 168.1% | -0.3571% | -2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00125 | 230.9% | -0.2885% | -2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00175 | 145.0% | 0.2541% | 1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00100 | 193.5% | 0.1926% | 1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00130 | 146.0% | -0.1902% | -1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00094 | 199.7% | 0.1871% | 1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00108 | 170.8% | -0.1844% | -1.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00115 | 151.2% | -0.1738% | -1.2% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00238 | 72.7% | 0.1732% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.81

- Top 1% of name-days: 35% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 1.24% against 1.28%).
- Against the market: long side 0.85% a year (Sharpe 0.97), short side 0.48% (Sharpe 0.43; positive = its names lagged the market); long share 64%. Raw: long 8.68%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.01% | -0.00 | 0.34 |
| mid | 48% | 0.61% | 0.65 | 0.34 |
| high | 53% | 0.68% | 0.64 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.040% | 3.1% | 2285 |
| WRLD@2004-01-02 | WRLD | -0.035% | -2.8% | 2379 |
| FLGT@2016-09-29 | FLGT | 0.035% | 2.7% | 442 |
| NFLX@2004-01-02 | NFLX | -0.034% | -2.7% | 2517 |
| STMP@2004-01-02 |  | -0.034% | -2.6% | 2333 |
| TLRY@2018-07-19 | TLRY | 0.033% | 2.6% | 577 |
| GPAC@2015-10-29 | PRPL | 0.030% | 2.4% | 442 |
| SNTA@2007-02-06 | MDGL | 0.029% | 2.3% | 1319 |
| KMRT@2004-01-02 | SHLD | 0.029% | 2.3% | 1490 |
| ICPT@2012-10-11 | ICPT | 0.029% | 2.3% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00117 | 281.1% | 0.3291% | 2.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00169 | 168.1% | -0.2835% | -2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00131 | 172.2% | 0.2262% | 1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00098 | 193.5% | 0.1898% | 1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00113 | 145.0% | 0.1639% | 1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00111 | 146.0% | -0.1619% | -1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00122 | 130.4% | 0.1595% | 1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00136 | 112.4% | -0.1529% | -1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00074 | 199.7% | 0.1483% | 1.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00117 | 119.6% | 0.1402% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.02 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **37,382**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
