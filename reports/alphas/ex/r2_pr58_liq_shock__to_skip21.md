# r2_pr58_liq_shock__to_skip21

As __to, as of 21 sessions earlier (skips the first month).

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.07** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.24 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.03 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 14% / 11% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.62 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 2.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.54 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.67 |
| Sharpe, net, traded one session later | 0.67 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 1.09% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.07% / 0.68% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 0.94 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.50 | 0.46 |
| residual Sharpe after momentum and reversal | 1.24 | 0.95 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.82 |
| rank IC x 100 | 0.18 | 0.07 |
| IC t-stat | 2.62 | 0.85 |
| P&L t-stat, gross, unsmoothed | 1.54 | 1.33 |
| Sharpe, gross, best-net half-life | 1.07 | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 | 0.65 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.07 | **1.24** | -0.07 | -0.03 | 0.05 |
| unsmoothed (h0) | 0.50 | 0.61 | -0.08 | -0.00 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.10 | -0.11 | 0.01 | -0.02 | 0.06 | -0.17 | 0.09 | -0.19 | 0.21 | 0.25 | 0.20 | 0.20 | 0.18 | -0.22 | 0.21 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | 0.50 | -0.89% | 1.38% | 11.0% |
| 2 | -0.25 | 0.56 | -0.37% | 0.97% | 7.7% |
| 5 | 0.03 | 0.71 | 0.04% | 0.79% | 6.3% |
| 10 | 0.28 | 0.87 | 0.44% | 0.64% | 5.1% |
| 20 | 0.47 | 0.96 | 0.74% | 0.51% | 4.1% |
| 40 | 0.60 | 1.02 | 0.96% | 0.43% | 3.4% |
| 60 | 0.67 | 1.07 | 1.09% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.17 | 0.18 | 0.20 | 0.19 | 0.20 | 0.20 | 0.19 | 0.19 | 0.19 | 0.19 | 0.20 | 0.21 | 0.22 | 0.24 | 0.25 | 0.25 | 0.25 | 0.26 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.83 | 0.24 | -0.37 | -2.15 | 0.83 | 0.24 |
| 2013 | 0.05 | 0.07 | -0.44 | -1.40 | -3.20 | 0.07 | -0.44 |
| 2014 | 0.11 | 1.19 | 0.74 | -0.08 | -1.43 | 1.19 | 0.74 |
| 2015 | 0.02 | 0.17 | -0.23 | 0.21 | -0.90 | 0.17 | -0.23 |
| 2016 | 0.57 | 3.19 | 2.74 | 2.70 | 1.45 | 3.19 | 2.74 |
| 2017 | 0.32 | 0.85 | 0.35 | 0.44 | -1.22 | 0.85 | 0.35 |
| 2018 | -0.15 | 0.06 | -0.39 | -0.25 | -1.48 | 0.06 | -0.39 |
| 2019 | 0.20 | 0.82 | 0.37 | 0.38 | -0.96 | 0.82 | 0.37 |
| 2020 | 0.16 | 1.29 | 1.00 | 0.82 | 0.17 | 1.29 | 1.00 |
| 2021 | 0.49 | 1.87 | 1.57 | 1.25 | 0.53 | 1.87 | 1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.07

- Top 1% of name-days: 32% of the gross P&L (14% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 1.59% against 1.74%).
- Against the market: long side 1.07% a year (Sharpe 1.00), short side 0.68% (Sharpe 0.56; positive = its names lagged the market); long share 61%. Raw: long 8.93%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.20% | 0.14 | 0.35 |
| mid | 51% | 0.90% | 0.75 | 0.34 |
| high | 37% | 0.64% | 0.64 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.080% | 4.6% | 2285 |
| NFLX@2004-01-02 | NFLX | -0.057% | -3.3% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.047% | 2.7% | 2014 |
| FLGT@2016-09-29 | FLGT | 0.045% | 2.6% | 442 |
| UBNT@2011-10-14 | UI | -0.045% | -2.6% | 2307 |
| PBYI@2012-10-19 | PBYI | 0.043% | 2.5% | 1951 |
| IMGN@2004-01-02 | IMGN | 0.042% | 2.4% | 1329 |
| GPAC@2015-10-29 | PRPL | 0.042% | 2.4% | 442 |
| WRLD@2004-01-02 | WRLD | -0.041% | -2.4% | 2400 |
| TLRY@2018-07-19 | TLRY | 0.040% | 2.3% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00142 | 281.1% | 0.3990% | 2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00157 | 230.9% | -0.3620% | -2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00232 | 146.0% | -0.3385% | -1.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00186 | 168.1% | -0.3129% | -1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00211 | 145.0% | 0.3053% | 1.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00140 | 170.8% | -0.2384% | -1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00070 | 295.4% | 0.2076% | 1.2% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00212 | 86.9% | 0.1842% | 1.1% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00217 | -81.4% | 0.1766% | 1.0% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00091 | 193.5% | 0.1762% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: -19% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.71% against 0.75%).
- Against the market: long side 0.55% a year (Sharpe 0.69), short side 0.21% (Sharpe 0.19; positive = its names lagged the market); long share 72%. Raw: long 8.40%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.12% | -0.09 | 0.34 |
| mid | 61% | 0.45% | 0.46 | 0.34 |
| high | 55% | 0.41% | 0.45 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WRLD@2004-01-02 | WRLD | -0.042% | -5.6% | 2400 |
| OSTK@2004-01-02 | OSTK | -0.038% | -5.1% | 2068 |
| AVII@2004-01-02 | SRPT | -0.037% | -5.0% | 2328 |
| KMRT@2004-01-02 | SHLD | 0.032% | 4.3% | 1490 |
| KRA@2009-12-17 | KRA | 0.032% | 4.2% | 2399 |
| GME@2004-01-02 | GME | 0.031% | 4.2% | 2285 |
| AMC@2013-12-18 | AMC | -0.030% | -4.1% | 1491 |
| NFLX@2004-01-02 | NFLX | -0.030% | -4.1% | 2517 |
| AXL@2004-01-02 | AXL | 0.030% | 4.0% | 1961 |
| DXPE@2004-01-02 | DXPE | 0.029% | 4.0% | 2154 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00084 | 281.1% | 0.2367% | 3.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00073 | 295.4% | 0.2142% | 2.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00120 | 145.0% | 0.1741% | 2.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00127 | 130.4% | 0.1653% | 2.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00109 | 151.2% | -0.1647% | -2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00095 | 168.1% | -0.1602% | -2.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00129 | 119.6% | 0.1539% | 2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00104 | 146.0% | -0.1521% | -2.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00133 | 112.4% | -0.1497% | -2.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00074 | 170.8% | -0.1269% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.13 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **36,990**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
