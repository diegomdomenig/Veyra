# r2_pm10_jump_mom__w21

Jumps of the last month only (t-21..t-3).

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.02** |
| Sharpe, gross, unsmoothed | -0.62 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.25 / -0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.06 / -0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 395% / 15% / -494% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.40 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 73% |
| event IC (scored names only), mean / t-stat | -0.0035 / -2.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.80% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.06% / 0.04% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.02 | -0.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.62 | -0.49 |
| residual Sharpe after momentum and reversal | -0.25 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | -0.06 |
| rank IC x 100 | -0.04 | 0.04 |
| IC t-stat | -0.40 | 0.34 |
| P&L t-stat, gross, unsmoothed | -1.82 | -1.52 |
| Sharpe, gross, best-net half-life | -0.02 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.53 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.02 | **-0.25** | 0.34 | -0.08 | 0.49 |
| unsmoothed (h0) | -0.62 | -0.35 | 0.08 | -0.33 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.21 | 0.13 | 0.04 | -0.02 | -0.09 | 0.64 | 0.10 | 0.15 | 0.22 | -0.26 | -0.30 | -0.29 | -0.26 | 0.10 | 0.53 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.65 | -0.62 | -4.23% | 2.38% | 18.9% |
| 2 | -1.48 | -0.69 | -3.55% | 1.65% | 13.1% |
| 5 | -1.37 | -0.67 | -3.07% | 1.31% | 10.4% |
| 10 | -1.16 | -0.57 | -2.48% | 1.01% | 8.0% |
| 20 | -0.85 | -0.38 | -1.79% | 0.74% | 5.9% |
| 40 | -0.50 | -0.13 | -1.09% | 0.57% | 4.5% |
| 60 | -0.35 | -0.02 | -0.80% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.03 | -0.05 | -0.07 | -0.09 | -0.04 | -0.02 | -0.02 | -0.11 | -0.11 | -0.10 | -0.00 | -0.00 | -0.04 | 0.03 | 0.01 | -0.02 | -0.01 | -0.01 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.37 | -0.45 | -0.86 | -2.09 | -3.55 | -0.45 | -0.86 |
| 2013 | -0.30 | 1.39 | 0.94 | 1.28 | -0.46 | 1.39 | 0.94 |
| 2014 | -0.11 | 0.39 | 0.04 | -1.15 | -2.29 | 0.39 | 0.04 |
| 2015 | 0.20 | 0.09 | -0.20 | 0.73 | -0.53 | 0.09 | -0.20 |
| 2016 | 0.01 | -1.48 | -1.89 | -0.85 | -2.14 | -1.48 | -1.89 |
| 2017 | 0.04 | 0.70 | 0.35 | 0.72 | -0.77 | 0.70 | 0.35 |
| 2018 | 0.32 | 0.33 | -0.02 | -0.64 | -2.20 | 0.33 | -0.02 |
| 2019 | 0.19 | -0.83 | -1.20 | -0.91 | -2.13 | -0.83 | -1.20 |
| 2020 | -0.38 | -0.76 | -1.01 | -1.01 | -1.57 | -0.76 | -1.01 |
| 2021 | -0.00 | 0.82 | 0.51 | -1.40 | -2.29 | 0.82 | 0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.02

- Top 1% of name-days: 395% of the gross P&L (15% of the absolute contributions); top 10 names: -494%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.13% against -0.05%).
- Against the market: long side -0.06% a year (Sharpe -0.04), short side 0.04% (Sharpe 0.03; positive = its names lagged the market); long share 397%. Raw: long 7.78%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -383% | 0.19% | 0.22 | 0.33 |
| mid | 131% | -0.06% | -0.06 | 0.34 |
| high | 352% | -0.17% | -0.14 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.120% | -245.9% | 2285 |
| MOXC@2016-11-15 | MOXC | 0.058% | -118.9% | 85 |
| GERN@2004-01-02 | GERN | -0.055% | 112.8% | 81 |
| PRTA@2012-12-21 | PRTA | 0.054% | -110.4% | 1911 |
| PBYI@2012-10-19 | PBYI | -0.053% | 107.4% | 1951 |
| MSTR@2004-01-02 | MSTR | 0.051% | -103.6% | 2517 |
| DFNS@2020-03-23 | IRNT | -0.049% | 100.1% | 42 |
| SOLR@2008-07-24 |  | 0.039% | -79.3% | 506 |
| IRTC@2016-10-20 | IRTC | 0.038% | -78.7% | 1048 |
| NVAX@2004-01-02 | NVAX | 0.038% | -77.7% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00174 | 295.4% | -0.5127% | 105.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00375 | 103.9% | 0.3901% | -79.9% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00521 | -62.9% | -0.3278% | 67.1% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | -0.00670 | -35.6% | 0.2386% | -48.9% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00298 | 76.3% | 0.2272% | -46.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00161 | 134.8% | 0.2171% | -44.4% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | 0.00601 | 36.0% | 0.2165% | -44.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00186 | 110.5% | -0.2060% | 42.2% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.00363 | 52.7% | 0.1915% | -39.2% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00445 | -41.2% | -0.1832% | 37.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.62

- Top 1% of name-days: 80% of the gross P&L (21% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe -0.74 (return a year -1.80% against -1.60%).
- Against the market: long side -0.52% a year (Sharpe -0.31), short side -1.07% (Sharpe -0.61; positive = its names lagged the market); long share 33%. Raw: long 7.35%, short -8.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | -0.32% | -0.26 | 0.33 |
| mid | 23% | -0.37% | -0.30 | 0.34 |
| high | 57% | -0.91% | -0.71 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.153% | -9.5% | 2285 |
| MGNX@2013-10-10 | MGNX | 0.096% | -6.0% | 1742 |
| AVII@2004-01-02 | SRPT | -0.057% | 3.6% | 2328 |
| PTCT@2013-06-20 | PTCT | -0.052% | 3.3% | 1826 |
| WVE@2015-11-11 | WVE | 0.052% | -3.2% | 632 |
| AAOI@2013-09-26 | AAOI | 0.050% | -3.1% | 1553 |
| MRTX@2013-07-15 | MRTX | 0.049% | -3.1% | 1112 |
| LL@2007-11-09 | LL | -0.048% | 3.0% | 2075 |
| CARA@2014-01-31 | CARA | -0.047% | 2.9% | 1382 |
| EBS@2006-11-15 | EBS | -0.046% | 2.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00444 | 230.9% | 1.0256% | -6.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00496 | 134.8% | 0.6682% | -4.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00483 | 92.7% | 0.4474% | -2.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00211 | 172.2% | 0.3642% | -2.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00326 | 103.9% | 0.3387% | -2.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00357 | -92.8% | 0.3308% | -2.1% | yes |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00460 | 67.9% | 0.3121% | -2.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00179 | 170.8% | -0.3054% | 1.9% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00429 | 65.4% | 0.2803% | -1.8% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | 0.00586 | -45.4% | -0.2661% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.01 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **7,156**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
