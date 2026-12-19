# r2_fc32_cash_confirmation__conf_lo

Doubt test: e alone, held 60 sessions from the 10-Q, on the contradicted third of conf (below the lower tercile); other names neutral.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.21** |
| Sharpe, gross, unsmoothed | -0.33 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.35 / -0.48 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.25 / -0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 168% / 22% / 66% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.38 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.03 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.77 |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | -1.18% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.14% / -0.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.21 | -0.26 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.33 | -0.35 |
| residual Sharpe after momentum and reversal | -0.35 | -0.24 |
| Sharpe, gross, returns clipped at ±30% | -0.25 | -0.27 |
| rank IC x 100 | 0.07 | 0.09 |
| IC t-stat | 1.38 | 1.56 |
| P&L t-stat, gross, unsmoothed | -1.03 | -1.04 |
| Sharpe, gross, best-net half-life | -0.28 | -0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 | -0.63 |
| best-net half-life | 20 | 20 |
| style R² | 0.12 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.21 | **-0.35** | 0.12 | 0.01 | 0.09 |
| unsmoothed (h0) | -0.33 | -0.48 | 0.12 | 0.01 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.09 | -0.06 | 0.02 | 0.02 | -0.00 | 0.24 | -0.04 | 0.07 | 0.15 | -0.11 | -0.10 | 0.06 | -0.02 | 0.13 | 0.12 | -1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.07 | -0.33 | -2.11% | 1.20% | 9.6% |
| 2 | -0.77 | -0.21 | -1.46% | 0.82% | 6.5% |
| 5 | -0.72 | -0.23 | -1.32% | 0.65% | 5.2% |
| 10 | -0.70 | -0.25 | -1.24% | 0.55% | 4.3% |
| 20 | -0.70 | -0.28 | -1.18% | 0.46% | 3.6% |
| 40 | -0.75 | -0.35 | -1.18% | 0.38% | 3.0% |
| 60 | -0.75 | -0.37 | -1.15% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.10 | 0.11 | 0.11 | 0.10 | 0.09 | 0.09 | 0.08 | 0.05 | 0.05 | 0.06 | 0.07 | 0.08 | 0.07 | 0.05 | 0.04 | 0.05 | 0.04 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | -0.36 | -0.87 | -0.23 | -0.94 | -0.08 | -0.46 |
| 2013 | 0.04 | -0.04 | -0.74 | -0.15 | -1.09 | -0.36 | -0.89 |
| 2014 | 0.07 | 0.24 | -0.50 | -0.48 | -1.40 | 0.70 | 0.15 |
| 2015 | 0.24 | 0.27 | -0.37 | -0.17 | -0.99 | 0.88 | 0.40 |
| 2016 | -0.02 | -0.45 | -1.08 | -0.61 | -1.39 | -0.74 | -1.18 |
| 2017 | 0.33 | 1.92 | 1.18 | 1.87 | 0.92 | 0.34 | -0.20 |
| 2018 | -0.39 | -2.50 | -3.09 | -2.67 | -3.46 | -2.29 | -2.74 |
| 2019 | 0.08 | -0.57 | -1.16 | -0.66 | -1.42 | -0.89 | -1.32 |
| 2020 | 0.15 | -0.39 | -0.80 | -0.34 | -0.87 | -0.14 | -0.47 |
| 2021 | 0.10 | 0.41 | -0.08 | 0.24 | -0.41 | -0.01 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.21

- Top 1% of name-days: 168% of the gross P&L (22% of the absolute contributions); top 10 names: 66%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.45% against -0.39%).
- Against the market: long side -0.12% a year (Sharpe -0.08), short side -0.28% (Sharpe -0.18; positive = its names lagged the market); long share 31%. Raw: long 7.75%, short -8.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -45% | 0.17% | 0.16 | 0.30 |
| mid | 82% | -0.32% | -0.27 | 0.32 |
| high | 63% | -0.24% | -0.21 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.160% | 41.2% | 456 |
| DDS@2004-01-02 | DDS | 0.155% | -39.9% | 2517 |
| GME@2004-01-02 | GME | 0.100% | -25.8% | 1887 |
| AXSM@2015-11-19 | AXSM | -0.082% | 21.0% | 604 |
| ARO@2004-01-02 | ARO | -0.077% | 19.7% | 521 |
| THO@2004-01-02 | THO | 0.075% | -19.2% | 2221 |
| CRM@2004-06-23 | CRM | -0.074% | 19.1% | 2517 |
| CRS@2004-01-02 | CRS | -0.066% | 17.1% | 2205 |
| Z@2011-07-20 | Z | -0.066% | 16.9% | 1123 |
| PBI@2004-01-02 | PBI | -0.063% | 16.1% | 1828 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00345 | 193.5% | 0.6685% | -17.2% |  |
| 2012-02-23 | DDS@2004-01-02 | DDS | 0.05293 | 10.8% | 0.5709% | -14.7% |  |
| 2012-03-28 | PNR@2004-01-02 | PNR | -0.02587 | 15.1% | -0.3894% | 10.0% |  |
| 2012-07-06 | INFA@2004-01-02 | INFA | 0.01394 | -27.6% | -0.3850% | 9.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00344 | 103.9% | 0.3575% | -9.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00344 | 95.2% | 0.3279% | -8.4% |  |
| 2012-07-26 | AKAM@2004-01-02 | AKAM | -0.01307 | 24.0% | -0.3142% | 8.1% |  |
| 2012-02-24 | CRM@2004-06-23 | CRM | -0.03399 | 9.0% | -0.3062% | 7.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00301 | 98.0% | 0.2952% | -7.6% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00350 | 83.9% | 0.2936% | -7.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.33

- Top 1% of name-days: 100% of the gross P&L (13% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe -0.38 (return a year -0.72% against -0.65%).
- Against the market: long side -0.22% a year (Sharpe -0.13), short side -0.45% (Sharpe -0.29; positive = its names lagged the market); long share 33%. Raw: long 7.72%, short -8.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | -0.02% | -0.02 | 0.30 |
| mid | 57% | -0.37% | -0.30 | 0.32 |
| high | 40% | -0.26% | -0.21 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.182% | 27.9% | 222 |
| DDS@2004-01-02 | DDS | 0.145% | -22.3% | 1027 |
| GME@2004-01-02 | GME | 0.092% | -14.1% | 681 |
| AXSM@2015-11-19 | AXSM | -0.074% | 11.3% | 450 |
| Z@2011-07-20 | Z | -0.068% | 10.5% | 411 |
| EBAY@2004-01-02 | EBAY | 0.068% | -10.4% | 1292 |
| THO@2004-01-02 | THO | 0.067% | -10.3% | 973 |
| SKS@2004-01-02 | SKS | -0.067% | 10.3% | 219 |
| CRS@2004-01-02 | CRS | -0.065% | 10.0% | 963 |
| PBI@2004-01-02 | PBI | -0.065% | 9.9% | 723 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00340 | 193.5% | 0.6588% | -10.1% |  |
| 2012-02-23 | DDS@2004-01-02 | DDS | 0.04601 | 10.8% | 0.4962% | -7.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00456 | 95.2% | 0.4347% | -6.7% |  |
| 2012-03-28 | PNR@2004-01-02 | PNR | -0.02572 | 15.1% | -0.3872% | 5.9% |  |
| 2012-07-06 | INFA@2004-01-02 | INFA | 0.01400 | -27.6% | -0.3868% | 5.9% |  |
| 2012-07-26 | AKAM@2004-01-02 | AKAM | -0.01274 | 24.0% | -0.3063% | 4.7% |  |
| 2012-02-17 | DDS@2004-01-02 | DDS | 0.05931 | 5.1% | 0.3002% | -4.6% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00349 | 83.9% | 0.2926% | -4.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00295 | 98.0% | 0.2890% | -4.4% |  |
| 2020-01-31 | ADNT@2016-10-31 | ADNT | 0.00868 | 33.1% | 0.2870% | -4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.06 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **77,947**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
