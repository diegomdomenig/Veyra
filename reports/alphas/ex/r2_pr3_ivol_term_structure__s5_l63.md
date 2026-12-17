# r2_pr3_ivol_term_structure__s5_l63

Minus ln(iv_5 / iv_63 before it): a short volatility burst.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.22 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.17 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 15% / 90% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.78 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 2.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -1.43 |
| annual return, net of 5 bps | -0.80% |
| daily turnover | 7.5% |
| cost-model cost a year | 2.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / -0.23% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.60.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | -0.00 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.09 | -0.00 |
| residual Sharpe after momentum and reversal | 0.22 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.07 |
| rank IC x 100 | 0.16 | 0.07 |
| IC t-stat | 2.78 | 0.92 |
| P&L t-stat, gross, unsmoothed | 0.29 | -0.01 |
| Sharpe, gross, best-net half-life | 0.23 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.56 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.23 | **0.22** | 0.05 | -0.02 | 0.02 |
| unsmoothed (h0) | 0.09 | 0.09 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.32 | -0.35 | -0.17 | 0.01 | 0.02 | -0.06 | 0.12 | 0.06 | 0.03 | 0.02 | -0.01 | -0.11 | 0.06 | -0.05 | -0.05 | 0.20 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.18 | 0.09 | -6.46% | 6.31% | 50.1% |
| 2 | -2.88 | 0.08 | -3.86% | 3.72% | 29.6% |
| 5 | -1.96 | 0.05 | -2.78% | 2.60% | 20.6% |
| 10 | -1.36 | 0.09 | -2.02% | 1.91% | 15.1% |
| 20 | -0.91 | 0.16 | -1.41% | 1.41% | 11.2% |
| 40 | -0.58 | 0.23 | -0.95% | 1.08% | 8.6% |
| 60 | -0.47 | 0.23 | -0.80% | 0.94% | 7.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.10 | 0.06 | 0.07 | 0.09 | 0.09 | 0.05 | 0.00 | 0.05 | 0.05 | -0.00 | 0.03 | 0.03 | 0.02 | 0.01 | -0.00 | -0.02 | 0.00 | 0.01 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 1.08 | 0.22 | 0.90 | -5.79 | 1.08 | 0.22 |
| 2013 | 0.54 | -0.61 | -1.67 | 1.22 | -6.79 | -0.61 | -1.67 |
| 2014 | 0.43 | 0.89 | 0.11 | 0.83 | -5.02 | 0.89 | 0.11 |
| 2015 | 0.14 | 1.83 | 1.18 | 0.60 | -4.93 | 1.83 | 1.18 |
| 2016 | 0.15 | -0.71 | -1.39 | -0.66 | -6.01 | -0.71 | -1.39 |
| 2017 | 0.33 | -0.33 | -1.22 | 0.87 | -5.22 | -0.33 | -1.22 |
| 2018 | -0.22 | 0.57 | -0.13 | -0.76 | -6.47 | 0.57 | -0.13 |
| 2019 | -0.16 | -0.63 | -1.39 | -0.92 | -6.77 | -0.63 | -1.39 |
| 2020 | 0.17 | 0.08 | -0.45 | 0.24 | -3.48 | 0.08 | -0.45 |
| 2021 | 0.05 | -0.02 | -0.65 | -0.65 | -4.64 | -0.02 | -0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.23

- Top 1% of name-days: 32% of the gross P&L (15% of the absolute contributions); top 10 names: 90%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.28% against 0.39%).
- Against the market: long side 0.68% a year (Sharpe 0.60), short side -0.23% (Sharpe -0.21; positive = its names lagged the market); long share 151%. Raw: long 8.47%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -78% | -0.31% | -0.30 | 0.33 |
| mid | 110% | 0.43% | 0.43 | 0.34 |
| high | 68% | 0.27% | 0.29 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.098% | 24.8% | 2328 |
| AMC@2013-12-18 | AMC | 0.094% | 23.9% | 1440 |
| MWK@2019-06-12 | ATER | -0.044% | -11.2% | 97 |
| NABI@2004-01-02 | VXRT | 0.044% | 11.1% | 316 |
| NVCR@2015-10-02 | NVCR | -0.044% | -11.1% | 1062 |
| RCPT@2013-05-09 |  | 0.044% | 11.1% | 286 |
| GPRO@2014-06-26 | GPRO | 0.043% | 10.8% | 1193 |
| ACAD@2004-05-27 | ACAD | 0.041% | 10.4% | 2194 |
| STRP@2013-08-01 |  | 0.039% | 10.0% | 514 |
| TTD@2016-09-21 | TTD | 0.038% | 9.6% | 1019 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00299 | 199.7% | 0.5962% | 15.1% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00396 | 68.7% | 0.2718% | 6.9% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.00573 | 46.8% | 0.2680% | 6.8% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | -0.00521 | -50.7% | 0.2640% | 6.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00246 | 98.0% | 0.2407% | 6.1% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00100 | 229.0% | -0.2280% | -5.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00236 | 95.2% | 0.2252% | 5.7% |  |
| 2015-10-15 | FPRX@2013-09-18 | FPRX | -0.00332 | 65.2% | -0.2165% | -5.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00171 | 121.7% | -0.2078% | -5.3% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | 0.00405 | 50.0% | 0.2027% | 5.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: -812% of the gross P&L (12% of the absolute contributions); top 10 names: -115%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.26% against 0.11%).
- Against the market: long side 0.25% a year (Sharpe 0.35), short side -0.14% (Sharpe -0.17; positive = its names lagged the market); long share 232%. Raw: long 8.10%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -134% | -0.14% | -0.18 | 0.33 |
| mid | 137% | 0.15% | 0.20 | 0.33 |
| high | 97% | 0.10% | 0.16 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MWK@2019-06-12 | ATER | -0.034% | -31.6% | 97 |
| OSTK@2004-01-02 | OSTK | -0.031% | -29.2% | 2181 |
| SGMS@2004-01-02 | SGMS | -0.031% | -28.9% | 2517 |
| OMI@2004-01-02 | OMI | 0.030% | 27.6% | 2367 |
| CLB@2004-01-02 | CLB | -0.028% | -26.5% | 2517 |
| FOLD@2007-05-31 | FOLD | -0.028% | -25.9% | 1732 |
| VHC@2007-12-26 | VHC | 0.027% | 25.0% | 857 |
| CIR@2004-01-02 | CIR | -0.027% | -24.8% | 2454 |
| ADNT@2016-10-31 | ADNT | -0.027% | -24.7% | 997 |
| SOLR@2008-07-24 |  | 0.026% | 24.1% | 497 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00114 | 229.0% | -0.2622% | -24.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00086 | 295.4% | -0.2536% | -23.6% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00113 | 188.8% | -0.2126% | -19.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00095 | 170.8% | 0.1627% | 15.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00131 | 121.7% | -0.1593% | -14.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00085 | 168.1% | -0.1436% | -13.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00131 | 99.8% | -0.1306% | -12.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00135 | 96.0% | -0.1295% | -12.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00086 | 146.0% | 0.1252% | 11.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00089 | 134.8% | -0.1202% | -11.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.08 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **548**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
