# r2_nw73_stale_news_fade__ctrl_z

Matched control: -z[k] on the same events as the main, no staleness weight.

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.09** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.26 / -0.46 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.08 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 23% / -67% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.42 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.74 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -1.02% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.19% / 0.10% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.11 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.02 | -0.01 |
| residual Sharpe after momentum and reversal | -0.26 | -0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.13 |
| rank IC x 100 | 0.02 | 0.04 |
| IC t-stat | 0.42 | 0.57 |
| P&L t-stat, gross, unsmoothed | 0.06 | -0.03 |
| Sharpe, gross, best-net half-life | -0.03 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.09 | **-0.26** | -0.12 | 0.33 | 0.30 |
| unsmoothed (h0) | 0.02 | -0.46 | -0.02 | 0.66 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.32 | 0.02 | -0.13 | 0.05 | 0.14 | -0.49 | -0.23 | -0.22 | -0.24 | 0.23 | 0.28 | 0.20 | 0.22 | -0.17 | 0.43 | -0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.12 | 0.02 | -9.89% | 9.73% | 77.2% |
| 2 | -1.56 | -0.13 | -5.40% | 4.69% | 37.2% |
| 5 | -1.11 | -0.02 | -3.12% | 2.81% | 22.3% |
| 10 | -0.74 | 0.09 | -1.83% | 1.81% | 14.3% |
| 20 | -0.55 | 0.08 | -1.25% | 1.17% | 9.3% |
| 40 | -0.49 | 0.00 | -1.07% | 0.83% | 6.5% |
| 60 | -0.46 | -0.03 | -1.02% | 0.71% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.01 | -0.00 | 0.02 | -0.03 | 0.02 | 0.02 | 0.02 | 0.00 | -0.00 | 0.01 | -0.03 | -0.03 | -0.04 | -0.06 | -0.06 | -0.04 | -0.03 | -0.00 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -0.12 | -1.31 | 0.48 | -2.21 | -0.01 | -0.50 |
| 2013 | -0.11 | -0.62 | -1.88 | -0.20 | -3.51 | -0.92 | -1.50 |
| 2014 | 0.21 | 0.80 | -0.34 | -1.30 | -4.51 | 0.35 | -0.22 |
| 2015 | -0.15 | -0.94 | -1.87 | 0.11 | -2.12 | -1.09 | -1.54 |
| 2016 | 0.18 | 1.04 | 0.05 | 0.98 | -1.40 | 2.41 | 1.87 |
| 2017 | -0.03 | -1.10 | -2.05 | -1.27 | -3.76 | -2.11 | -2.58 |
| 2018 | 0.01 | -0.17 | -1.13 | -0.22 | -2.85 | -0.37 | -0.81 |
| 2019 | 0.04 | -0.30 | -1.25 | 0.14 | -2.24 | 0.08 | -0.42 |
| 2020 | 0.05 | 1.13 | 0.69 | 1.28 | 0.07 | 1.21 | 0.93 |
| 2021 | 0.11 | -0.10 | -0.95 | -1.09 | -2.87 | -0.76 | -1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.09

- Top 1% of name-days: 19% of the gross P&L (23% of the absolute contributions); top 10 names: -67%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.20% against 0.23%).
- Against the market: long side -0.18% a year (Sharpe -0.09), short side 0.40% (Sharpe 0.21; positive = its names lagged the market); long share -82%. Raw: long 7.68%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -117% | -0.27% | -0.26 | 0.19 |
| mid | -112% | -0.25% | -0.19 | 0.31 |
| high | 329% | 0.75% | 0.48 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WFR@2004-01-02 | SUNE | -0.085% | -37.4% | 650 |
| GMCR@2004-01-02 |  | 0.066% | 28.9% | 1068 |
| MRTX@2013-07-15 | MRTX | -0.063% | -27.8% | 1002 |
| MDCO@2004-01-02 |  | -0.061% | -26.8% | 2034 |
| PLUG@2004-01-02 | PLUG | -0.060% | -26.6% | 442 |
| ALDR@2014-05-08 |  | 0.057% | 25.0% | 1093 |
| MNK@2013-07-01 | MNK | -0.056% | -24.7% | 1302 |
| DVAX@2004-02-19 | DVAX | -0.056% | -24.5% | 970 |
| SPWRA@2008-09-30 | SPWR | 0.054% | 23.8% | 2252 |
| PBYI@2012-10-19 | PBYI | 0.053% | 23.6% | 1847 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00753 | 71.9% | 0.5417% | 23.9% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | 0.02406 | -21.1% | -0.5065% | -22.4% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00569 | -82.8% | 0.4709% | 20.8% | yes |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.00911 | 51.7% | 0.4709% | 20.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00448 | 87.0% | 0.3901% | 17.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00381 | 96.0% | 0.3653% | 16.1% |  |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | -0.02616 | 11.2% | -0.2924% | -12.9% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00393 | 74.3% | -0.2921% | -12.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00390 | 74.6% | 0.2908% | 12.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00270 | 106.0% | -0.2856% | -12.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: -200% of the gross P&L (15% of the absolute contributions); top 10 names: 661%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.38% against 0.09%).
- Against the market: long side -0.36% a year (Sharpe -0.10), short side 0.43% (Sharpe 0.12; positive = its names lagged the market); long share -528%. Raw: long 7.50%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 388% | 0.35% | 0.16 | 0.16 |
| mid | -117% | -0.11% | -0.04 | 0.28 |
| high | -171% | -0.15% | -0.05 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SQ@2015-11-19 | SQ | -0.174% | -193.6% | 548 |
| TLRY@2018-07-19 | TLRY | 0.166% | 184.1% | 109 |
| AMC@2013-12-18 | AMC | -0.160% | -177.7% | 340 |
| HRTX@2014-01-23 | HRTX | 0.160% | 177.4% | 151 |
| FB@2012-05-18 | FB | 0.159% | 176.7% | 1603 |
| AIMT@2015-08-06 | AIMT | 0.154% | 171.0% | 91 |
| GBT@2015-08-12 | GBT | 0.148% | 164.4% | 254 |
| SGMO@2004-01-02 | SGMO | 0.147% | 162.9% | 218 |
| INSY@2013-05-02 | INSY | -0.138% | -153.4% | 252 |
| RJET@2004-05-27 | RJET | 0.134% | 149.0% | 141 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00881 | 171.6% | 1.5122% | 168.1% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.01812 | 77.5% | 1.4046% | 156.1% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.02557 | 52.9% | 1.3530% | 150.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01405 | 95.2% | -1.3382% | -148.7% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | -0.03171 | -38.4% | 1.2172% | 135.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.01459 | 73.9% | 1.0779% | 119.8% |  |
| 2019-01-02 | WATT@2014-03-28 | WATT | -0.05428 | 18.7% | -1.0124% | -112.5% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.01556 | -61.9% | -0.9642% | -107.2% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.01507 | 57.0% | 0.8584% | 95.4% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.01395 | -60.0% | 0.8372% | 93.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.07 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **83,631**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
