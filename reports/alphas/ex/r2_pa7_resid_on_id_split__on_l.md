# r2_pa7_resid_on_id_split__on_l

The overnight leg alone (follow, 5 full sessions), only in the most liquid third (gated).

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.03** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.04 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.01 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1082% / 15% / 700% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.50 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.17 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -1.03% |
| daily turnover | 6.4% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.04% / -0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | 0.06 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | -0.08 | -0.36 |
| residual Sharpe after momentum and reversal | 0.04 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | 0.05 |
| rank IC x 100 | 0.03 | 0.01 |
| IC t-stat | 0.50 | 0.19 |
| P&L t-stat, gross, unsmoothed | -0.24 | -0.95 |
| Sharpe, gross, best-net half-life | 0.01 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.03 | **0.04** | 0.16 | -0.09 | 0.18 |
| unsmoothed (h0) | -0.08 | 0.16 | 0.01 | -0.14 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.15 | 0.05 | 0.06 | -0.01 | -0.02 | 0.56 | 0.06 | 0.21 | 0.23 | -0.25 | -0.23 | -0.16 | -0.19 | 0.18 | 0.38 | -0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.32 | -0.08 | -7.47% | 7.09% | 56.3% |
| 2 | -2.61 | -0.10 | -4.46% | 4.04% | 32.0% |
| 5 | -1.73 | -0.01 | -3.10% | 2.83% | 22.5% |
| 10 | -1.17 | 0.03 | -2.24% | 2.06% | 16.3% |
| 20 | -0.80 | 0.03 | -1.64% | 1.45% | 11.5% |
| 40 | -0.57 | 0.01 | -1.22% | 1.00% | 8.0% |
| 60 | -0.48 | 0.01 | -1.03% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.02 | 0.00 | -0.00 | 0.01 | 0.04 | 0.08 | 0.01 | -0.01 | 0.06 | 0.09 | 0.13 | 0.12 | 0.13 | 0.08 | 0.08 | 0.06 | 0.08 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -1.11 | -2.62 | -0.97 | -6.39 | -2.05 | -2.71 |
| 2013 | 0.10 | 1.62 | 0.22 | 0.41 | -5.08 | 1.35 | 0.75 |
| 2014 | 0.07 | -1.66 | -3.37 | 0.59 | -4.86 | -1.19 | -1.86 |
| 2015 | 0.15 | 1.34 | 0.04 | 0.86 | -3.67 | 1.35 | 0.77 |
| 2016 | 0.05 | -1.87 | -3.13 | -1.08 | -5.51 | -1.34 | -1.88 |
| 2017 | 0.05 | 0.40 | -0.96 | 1.06 | -4.28 | 1.02 | 0.51 |
| 2018 | -0.15 | -0.78 | -2.34 | -0.90 | -6.08 | -0.99 | -1.63 |
| 2019 | 0.09 | -0.36 | -1.91 | 0.11 | -5.08 | -1.40 | -2.03 |
| 2020 | -0.12 | 0.40 | -0.33 | -0.59 | -3.26 | 0.41 | 0.12 |
| 2021 | 0.05 | 1.16 | 0.17 | 0.14 | -3.09 | 1.44 | 1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.03

- Top 1% of name-days: -1082% of the gross P&L (15% of the absolute contributions); top 10 names: 700%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.01% against 0.06%).
- Against the market: long side -0.12% a year (Sharpe -0.05), short side 0.16% (Sharpe 0.07; positive = its names lagged the market); long share -244%. Raw: long 7.76%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.00% | 0.08 | 0.00 |
| mid | 40% | 0.03% | 0.11 | 0.03 |
| high | 59% | 0.04% | 0.02 | 0.97 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.143% | 221.3% | 2158 |
| TDSC@2004-01-02 | DDD | 0.084% | 130.5% | 2232 |
| APA@2004-01-02 | APA | -0.079% | -122.2% | 2452 |
| ADSK@2004-01-02 | ADSK | -0.067% | -104.1% | 2517 |
| AMC@2013-12-18 | AMC | 0.067% | 103.9% | 188 |
| TSLA@2010-06-29 | TSLA | 0.064% | 98.7% | 2446 |
| DKS@2004-01-02 | DKS | 0.063% | 98.5% | 2517 |
| SOLR@2008-07-24 |  | 0.063% | 97.6% | 335 |
| SDRL@2010-04-15 | SDRL | 0.057% | 88.0% | 1007 |
| SPR@2006-11-21 | SPR | 0.056% | 87.5% | 1984 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00297 | 134.8% | 0.4008% | 62.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00302 | 103.9% | 0.3142% | 48.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00323 | -92.8% | 0.2993% | 46.5% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00289 | 95.2% | 0.2748% | 42.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00363 | 74.6% | -0.2711% | -42.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00291 | 92.7% | 0.2694% | 41.8% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00439 | -60.0% | -0.2632% | -40.9% |  |
| 2013-05-06 | MBI@2004-01-02 | MBI | -0.00570 | 45.4% | -0.2586% | -40.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00350 | 67.9% | 0.2375% | 36.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00243 | 97.6% | 0.2373% | 36.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: -311% of the gross P&L (11% of the absolute contributions); top 10 names: -339%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.19% against -0.13%).
- Against the market: long side -0.34% a year (Sharpe -0.14), short side 0.20% (Sharpe 0.08; positive = its names lagged the market); long share 238%. Raw: long 7.55%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | 0.00% | n/a | 0.00 |
| mid | -46% | 0.06% | 0.65 | 0.00 |
| high | 146% | -0.20% | -0.11 | 1.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.091% | -67.6% | 1772 |
| MRO@2004-01-02 | MRO | 0.065% | -48.5% | 2367 |
| FD@2004-01-02 | M | 0.058% | -43.3% | 2452 |
| OAS@2010-06-17 | OAS | 0.050% | -37.1% | 1816 |
| DB@2004-01-02 | DB | 0.049% | -36.2% | 1515 |
| BHI@2004-01-02 | BKR | 0.049% | -36.0% | 2512 |
| URI@2004-01-02 | URI | 0.048% | -35.8% | 2517 |
| CLF@2004-01-02 | CLF | 0.048% | -35.6% | 2018 |
| EOG@2004-01-02 | EOG | -0.048% | 35.5% | 2517 |
| PH@2004-01-02 | PH | 0.046% | -34.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00309 | 95.2% | 0.2945% | -21.9% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.00523 | -54.2% | 0.2833% | -21.0% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.00467 | -57.8% | -0.2696% | 20.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00286 | -92.8% | 0.2654% | -19.7% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00179 | 134.8% | 0.2408% | -17.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00230 | 103.9% | 0.2395% | -17.8% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00324 | -69.6% | 0.2253% | -16.7% |  |
| 2013-05-06 | MBI@2004-01-02 | MBI | -0.00477 | 45.4% | -0.2165% | 16.1% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00312 | 67.9% | 0.2115% | -15.7% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00280 | 73.9% | 0.2068% | -15.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.20 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **20,918**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
