# r2_pa3_voltime_resid_s__sflip

PA3 (trading time, cap 3) in the less liquid half, its mirror (heavy days count more) in the more liquid half.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.17** |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.90 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.20 / 1.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.28 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 6.3% |
| cost-model cost a year | 2.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.68% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.17 | 1.03 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 1.07 | 0.95 |
| residual Sharpe after momentum and reversal | 0.90 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 1.20 | 1.06 |
| rank IC x 100 | 0.02 | 0.01 |
| IC t-stat | 0.28 | 0.15 |
| P&L t-stat, gross, unsmoothed | 2.68 | 2.47 |
| Sharpe, gross, best-net half-life | 0.87 | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.27 |
| best-net half-life | 60 | 40 |
| style R² | 0.23 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.17 | **0.90** | 0.01 | 0.20 | 0.29 |
| unsmoothed (h0) | 1.07 | 0.76 | 0.02 | 0.23 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.27 | 0.06 | -0.09 | 0.05 | 0.21 | -0.20 | -0.29 | -0.06 | -0.23 | 0.11 | 0.15 | 0.13 | 0.03 | -0.07 | 0.23 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.76 | 1.07 | -2.67% | 4.04% | 32.1% |
| 2 | -0.33 | 1.17 | -0.47% | 1.89% | 15.0% |
| 5 | -0.03 | 1.14 | -0.04% | 1.37% | 10.9% |
| 10 | 0.09 | 1.07 | 0.13% | 1.13% | 9.0% |
| 20 | 0.20 | 1.03 | 0.30% | 0.97% | 7.7% |
| 40 | 0.24 | 0.94 | 0.37% | 0.85% | 6.8% |
| 60 | 0.24 | 0.87 | 0.40% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.05 | 0.08 | 0.10 | 0.09 | 0.07 | 0.06 | 0.05 | 0.03 | 0.04 | 0.05 | 0.01 | 0.02 | -0.03 | -0.02 | -0.02 | -0.03 | -0.05 | -0.05 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 2.37 | 0.24 | 2.30 | -1.98 | 2.11 | 1.32 |
| 2013 | -0.05 | -0.22 | -2.64 | 0.02 | -4.76 | -0.40 | -1.28 |
| 2014 | 0.23 | 1.27 | -0.61 | 1.24 | -2.33 | -0.86 | -1.42 |
| 2015 | -0.01 | 0.55 | -1.46 | 0.76 | -3.16 | -0.61 | -1.32 |
| 2016 | -0.09 | 0.33 | -1.40 | -0.11 | -3.54 | 2.50 | 1.72 |
| 2017 | 0.22 | 1.01 | -1.08 | 1.00 | -3.36 | 2.17 | 1.26 |
| 2018 | 0.19 | 1.94 | -0.00 | 2.61 | -1.23 | -0.77 | -1.50 |
| 2019 | -0.41 | -0.25 | -2.26 | -0.91 | -4.95 | 1.72 | 0.91 |
| 2020 | -0.02 | 1.70 | 0.92 | 1.61 | 0.24 | 1.66 | 1.29 |
| 2021 | 0.03 | 2.50 | 1.26 | 2.01 | -0.37 | 1.50 | 0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.17

- Top 1% of name-days: 69% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.20 (return a year 1.66% against 1.67%).
- Against the market: long side 0.92% a year (Sharpe 1.19), short side 0.77% (Sharpe 0.99; positive = its names lagged the market); long share 55%. Raw: long 8.76%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.68% | 0.70 | 0.33 |
| mid | 39% | 0.66% | 0.87 | 0.33 |
| high | 20% | 0.34% | 0.39 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.035% | -2.1% | 2007 |
| OSTK@2004-01-02 | OSTK | -0.034% | -2.0% | 2180 |
| NVAX@2004-01-02 | NVAX | 0.030% | 1.8% | 980 |
| WRLD@2004-01-02 | WRLD | 0.029% | 1.7% | 2475 |
| VRX@2004-01-02 | BHC | -0.029% | -1.7% | 2486 |
| WATT@2014-03-28 | WATT | 0.027% | 1.6% | 669 |
| SPWRA@2008-09-30 | SPWR | 0.027% | 1.6% | 2321 |
| INSM@2004-01-02 | INSM | 0.026% | 1.6% | 2054 |
| SEDG@2015-03-26 | SEDG | 0.026% | 1.6% | 1449 |
| ASF@2004-01-02 | NSP | -0.025% | -1.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00096 | 281.1% | -0.2696% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00095 | 168.1% | 0.1604% | 1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00100 | 151.2% | -0.1515% | -0.9% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00063 | 229.0% | -0.1444% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00075 | 171.6% | 0.1292% | 0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00086 | 146.0% | 0.1255% | 0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1249% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 130.4% | 0.1207% | 0.7% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00135 | 76.2% | 0.1030% | 0.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00110 | 92.6% | -0.1018% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.07

- Top 1% of name-days: 69% of the gross P&L (11% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 1.64% against 1.63%).
- Against the market: long side 0.91% a year (Sharpe 1.12), short side 0.72% (Sharpe 0.86; positive = its names lagged the market); long share 56%. Raw: long 8.76%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.69% | 0.71 | 0.33 |
| mid | 31% | 0.50% | 0.64 | 0.33 |
| high | 27% | 0.44% | 0.51 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.033% | -2.0% | 1985 |
| NVAX@2004-01-02 | NVAX | 0.033% | 2.0% | 960 |
| OSTK@2004-01-02 | OSTK | -0.031% | -1.9% | 2160 |
| ASF@2004-01-02 | NSP | -0.031% | -1.9% | 2496 |
| SNTA@2007-02-06 | MDGL | 0.031% | 1.9% | 1306 |
| SNCR@2006-06-15 | SNCR | -0.029% | -1.8% | 1597 |
| CODX@2017-07-12 | CODX | 0.028% | 1.7% | 442 |
| SPWRA@2008-09-30 | SPWR | 0.027% | 1.7% | 2296 |
| WATT@2014-03-28 | WATT | 0.026% | 1.6% | 667 |
| ADS@2004-01-02 | ADS | -0.026% | -1.6% | 2494 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00094 | 281.1% | -0.2636% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00106 | 168.1% | 0.1787% | 1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00091 | 145.0% | 0.1315% | 0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00085 | 151.2% | -0.1280% | -0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 130.4% | 0.1177% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00098 | 119.6% | 0.1171% | 0.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00111 | 96.0% | -0.1063% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00062 | 171.6% | 0.1058% | 0.7% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00043 | 229.0% | -0.0996% | -0.6% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00130 | 76.6% | 0.0995% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.01 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **3,320**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
