# r2_nw19_news_day_momentum__ern

Variant e: main with earnings days added to NMOM (news or earnings days).

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.43** |
| Sharpe, gross, unsmoothed | -0.47 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.40 / -0.41 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.55 / -0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -117% / 16% / -14% |
| rank IC (1 session ahead), mean | -0.0038 |
| IC information ratio, annualised | -1.62 |
| IC t-stat (Newey-West, 10 lags) | -5.05 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0039 / -5.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.71 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.71 |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | -1.44% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.60% / -0.24% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.43 | -0.37 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.47 | -0.47 |
| residual Sharpe after momentum and reversal | -0.40 | -0.54 |
| Sharpe, gross, returns clipped at ±30% | -0.55 | -0.50 |
| rank IC x 100 | -0.38 | -0.47 |
| IC t-stat | -5.05 | -5.07 |
| P&L t-stat, gross, unsmoothed | -1.41 | -1.41 |
| Sharpe, gross, best-net half-life | -0.43 | -0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.71 | -0.60 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.43 | **-0.40** | -0.19 | 0.06 | 0.20 |
| unsmoothed (h0) | -0.47 | -0.41 | -0.21 | 0.05 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.11 | 0.11 | -0.02 | -0.00 | 0.26 | -0.37 | -0.12 | -0.19 | -0.15 | 0.15 | 0.18 | 0.04 | 0.09 | -0.08 | 0.26 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | -0.47 | -2.41% | 1.18% | 9.4% |
| 2 | -0.89 | -0.47 | -1.86% | 0.62% | 4.9% |
| 5 | -0.83 | -0.48 | -1.74% | 0.48% | 3.8% |
| 10 | -0.80 | -0.48 | -1.65% | 0.40% | 3.2% |
| 20 | -0.77 | -0.48 | -1.58% | 0.35% | 2.8% |
| 40 | -0.72 | -0.44 | -1.47% | 0.32% | 2.6% |
| 60 | -0.71 | -0.43 | -1.44% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.38 | -0.39 | -0.38 | -0.37 | -0.37 | -0.37 | -0.38 | -0.40 | -0.40 | -0.40 | -0.40 | -0.40 | -0.41 | -0.41 | -0.41 | -0.43 | -0.43 | -0.42 | -0.41 | -0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | -1.15 | -1.56 | -0.16 | -1.09 | -1.15 | -1.56 |
| 2013 | -0.23 | -0.23 | -0.63 | -0.00 | -0.99 | -0.23 | -0.63 |
| 2014 | -0.18 | 0.73 | 0.36 | 0.56 | -0.44 | 0.73 | 0.36 |
| 2015 | -0.66 | -2.81 | -3.07 | -3.09 | -3.69 | -2.81 | -3.07 |
| 2016 | -0.32 | 0.32 | 0.05 | -0.70 | -1.40 | 0.32 | 0.05 |
| 2017 | -0.30 | -0.79 | -1.17 | 0.03 | -0.86 | -0.79 | -1.17 |
| 2018 | -0.52 | -0.59 | -0.91 | -0.57 | -1.38 | -0.59 | -0.91 |
| 2019 | -0.55 | 0.18 | -0.11 | -1.05 | -1.80 | 0.18 | -0.11 |
| 2020 | -0.44 | -0.02 | -0.24 | 0.52 | 0.03 | -0.02 | -0.24 |
| 2021 | -0.46 | -0.22 | -0.44 | -0.13 | -0.64 | -0.22 | -0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.43

- Top 1% of name-days: -117% of the gross P&L (16% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe -0.55 (return a year -1.08% against -0.87%).
- Against the market: long side -0.60% a year (Sharpe -0.30), short side -0.24% (Sharpe -0.13; positive = its names lagged the market); long share 71%. Raw: long 7.24%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | -0.53% | -0.49 | 0.30 |
| mid | 47% | -0.40% | -0.34 | 0.35 |
| high | -7% | 0.06% | 0.05 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.095% | -10.9% | 985 |
| GME@2004-01-02 | GME | 0.085% | -9.7% | 2285 |
| AVII@2004-01-02 | SRPT | 0.071% | -8.2% | 2328 |
| MRNA@2018-12-07 | MRNA | 0.066% | -7.6% | 525 |
| TSLA@2010-06-29 | TSLA | 0.061% | -7.1% | 2517 |
| W@2014-10-02 | W | -0.058% | 6.6% | 1574 |
| WFR@2004-01-02 | SUNE | -0.054% | 6.2% | 671 |
| CLVS@2011-11-16 | CLVS | -0.051% | 5.9% | 1908 |
| EXAS@2004-01-02 | EXAS | -0.050% | 5.7% | 2517 |
| SHOP@2015-05-21 | SHOP | -0.047% | 5.4% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00160 | 230.9% | 0.3701% | -4.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00146 | 199.7% | 0.2910% | -3.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00221 | 120.1% | -0.2656% | 3.1% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00225 | 109.7% | -0.2464% | 2.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00230 | 103.9% | 0.2391% | -2.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00261 | 86.9% | -0.2266% | 2.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00225 | 95.9% | 0.2155% | -2.5% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00243 | 87.3% | 0.2125% | -2.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00221 | 95.2% | 0.2104% | -2.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00124 | 168.1% | 0.2088% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.47

- Top 1% of name-days: -88% of the gross P&L (16% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe -0.58 (return a year -1.17% against -0.98%).
- Against the market: long side -0.70% a year (Sharpe -0.34), short side -0.23% (Sharpe -0.13; positive = its names lagged the market); long share 76%. Raw: long 7.12%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | -0.36% | -0.34 | 0.28 |
| mid | 70% | -0.69% | -0.55 | 0.35 |
| high | -7% | 0.07% | 0.06 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.106% | -10.9% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.081% | -8.2% | 985 |
| PTCT@2013-06-20 | PTCT | -0.067% | 6.8% | 1826 |
| MRNA@2018-12-07 | MRNA | 0.061% | -6.2% | 525 |
| TSLA@2010-06-29 | TSLA | 0.054% | -5.5% | 2517 |
| MVIS@2004-01-02 | MVIS | -0.050% | 5.1% | 232 |
| W@2014-10-02 | W | -0.048% | 4.9% | 1574 |
| CLVS@2011-11-16 | CLVS | -0.047% | 4.8% | 1908 |
| CWEI@2004-01-02 | CWEI | -0.047% | 4.8% | 1209 |
| AMC@2013-12-18 | AMC | 0.047% | -4.8% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00218 | 168.1% | 0.3672% | -3.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00178 | 151.2% | 0.2692% | -2.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00131 | 199.7% | 0.2613% | -2.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00213 | 120.1% | -0.2555% | 2.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00216 | 103.9% | 0.2245% | -2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00166 | 134.8% | 0.2241% | -2.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00193 | 112.4% | -0.2166% | 2.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00206 | 103.9% | 0.2135% | -2.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00305 | 68.6% | -0.2090% | 2.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00213 | 95.2% | 0.2033% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | -0.48 | -0.36 |

## Trials

Trials in this window, every evaluation counted: **70,394**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
