# r2_fq90_profit_threshold_cross__n4_up

Up-events only, streak 4.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.07 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.27 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 762% / 40% / 70% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.29 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0033 / 0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.56 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / -0.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.20 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.18 | 0.18 |
| residual Sharpe after momentum and reversal | 0.07 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.21 |
| rank IC x 100 | 0.25 | -0.14 |
| IC t-stat | 1.29 | -0.92 |
| P&L t-stat, gross, unsmoothed | 0.56 | 0.55 |
| Sharpe, gross, best-net half-life | 0.20 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.01 |
| best-net half-life | 5 | 2 |
| style R² | 0.14 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.21 | **0.07** | 0.19 | 0.04 | 0.08 |
| unsmoothed (h0) | 0.18 | 0.04 | 0.19 | 0.05 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.04 | -0.02 | 0.02 | -0.02 | 0.10 | 0.25 | -0.05 | 0.01 | 0.07 | -0.07 | 0.02 | 0.03 | 0.10 | 0.17 | 0.14 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.18 | -0.31% | 0.63% | 5.0% |
| 2 | -0.03 | 0.21 | -0.09% | 0.50% | 4.0% |
| 5 | -0.03 | 0.20 | -0.08% | 0.45% | 3.5% |
| 10 | -0.08 | 0.13 | -0.25% | 0.41% | 3.3% |
| 20 | -0.08 | 0.14 | -0.23% | 0.39% | 3.1% |
| 40 | -0.06 | 0.18 | -0.15% | 0.36% | 2.8% |
| 60 | -0.07 | 0.18 | -0.16% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.24 | 0.25 | 0.29 | 0.30 | 0.29 | 0.30 | 0.28 | 0.27 | 0.31 | 0.34 | 0.34 | 0.32 | 0.34 | 0.32 | 0.32 | 0.29 | 0.32 | 0.29 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.74 | 1.33 | 1.10 | 1.40 | 1.13 | 1.51 | 1.28 |
| 2013 | -0.12 | -0.72 | -1.02 | -0.98 | -1.33 | -0.59 | -0.87 |
| 2014 | 0.34 | 0.07 | -0.21 | -0.06 | -0.40 | 0.23 | -0.03 |
| 2015 | 1.23 | 1.19 | 0.96 | 1.15 | 0.87 | 1.03 | 0.81 |
| 2016 | -0.09 | -1.23 | -1.49 | -0.78 | -1.09 | -1.61 | -1.82 |
| 2017 | -0.22 | 0.84 | 0.53 | 0.89 | 0.53 | 0.79 | 0.51 |
| 2018 | -0.70 | -0.61 | -0.86 | -0.67 | -0.97 | -0.62 | -0.86 |
| 2019 | 0.04 | -1.28 | -1.51 | -1.31 | -1.57 | -1.26 | -1.48 |
| 2020 | -0.19 | 0.49 | 0.31 | 0.16 | -0.05 | 0.64 | 0.47 |
| 2021 | 1.52 | 2.13 | 1.86 | 2.31 | 1.99 | 1.90 | 1.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.21

- Top 1% of name-days: 762% of the gross P&L (40% of the absolute contributions); top 10 names: 70%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.81% against 0.65%).
- Against the market: long side 0.68% a year (Sharpe 0.18), short side -0.04% (Sharpe -0.02; positive = its names lagged the market); long share 107%. Raw: long 7.75%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -18% | -0.12% | -0.06 | 0.35 |
| mid | 96% | 0.63% | 0.31 | 0.34 |
| high | 22% | 0.15% | 0.09 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLGT@2016-09-29 | FLGT | 0.177% | 27.1% | 442 |
| DYN@2012-10-03 |  | -0.172% | -26.3% | 1022 |
| FBST@2004-01-02 | EFOI | -0.155% | -23.7% | 183 |
| SGMS@2004-01-02 | SGMS | -0.131% | -20.0% | 2456 |
| VRX@2004-01-02 | BHC | 0.131% | 20.0% | 2456 |
| EXPI@2018-05-21 | EXPI | 0.127% | 19.5% | 293 |
| ONXX@2004-01-02 |  | 0.127% | 19.4% | 413 |
| SIG@2004-11-16 | SIG | 0.122% | 18.6% | 2456 |
| SSP@2004-01-02 | SSP | 0.117% | 17.9% | 2043 |
| VRTX@2004-01-02 | VRTX | 0.116% | 17.8% | 2456 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.02048 | 55.4% | 1.1338% | 17.4% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.01642 | 43.1% | 0.7072% | 10.8% |  |
| 2016-03-10 | FBST@2004-01-02 | EFOI | 0.01726 | -40.9% | -0.7059% | -10.8% |  |
| 2020-02-19 | SSTI@2017-06-07 | SSTI | 0.02116 | 32.6% | 0.6890% | 10.5% |  |
| 2016-02-24 | XXIA@2004-01-02 | XXIA | 0.02411 | 27.6% | 0.6653% | 10.2% |  |
| 2016-05-11 | ODP@2004-01-02 | ODP | 0.01643 | -40.4% | -0.6639% | -10.2% |  |
| 2012-11-01 | ABMD@2004-01-02 | ABMD | 0.01987 | -31.3% | -0.6226% | -9.5% |  |
| 2019-11-07 | LTRPA@2014-08-28 | LTRPA | 0.01988 | -28.7% | -0.5714% | -8.7% |  |
| 2016-05-31 | CLF@2004-01-02 | CLF | 0.01403 | 39.4% | 0.5532% | 8.5% |  |
| 2015-10-30 | YELL@2004-01-02 | YRCW | 0.01578 | 31.8% | 0.5026% | 7.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: 898% of the gross P&L (40% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.72% against 0.56%).
- Against the market: long side 0.64% a year (Sharpe 0.17), short side -0.09% (Sharpe -0.05; positive = its names lagged the market); long share 117%. Raw: long 7.61%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.04% | -0.02 | 0.34 |
| mid | 93% | 0.52% | 0.26 | 0.34 |
| high | 14% | 0.08% | 0.05 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLGT@2016-09-29 | FLGT | 0.157% | 28.2% | 442 |
| SGMS@2004-01-02 | SGMS | -0.154% | -27.7% | 2442 |
| FBST@2004-01-02 | EFOI | -0.146% | -26.1% | 177 |
| SSP@2004-01-02 | SSP | 0.136% | 24.5% | 2033 |
| VRX@2004-01-02 | BHC | 0.133% | 23.8% | 2442 |
| ONXX@2004-01-02 |  | 0.126% | 22.7% | 409 |
| DYN@2012-10-03 |  | -0.120% | -21.5% | 1016 |
| EXPI@2018-05-21 | EXPI | 0.117% | 20.9% | 293 |
| ACOR@2006-02-10 | ACOR | -0.111% | -20.0% | 1864 |
| LTRPA@2014-08-28 | LTRPA | -0.110% | -19.8% | 1109 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.02076 | 55.4% | 1.1493% | 20.7% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.01642 | 43.1% | 0.7070% | 12.7% |  |
| 2016-03-10 | FBST@2004-01-02 | EFOI | 0.01713 | -40.9% | -0.7007% | -12.6% |  |
| 2020-02-19 | SSTI@2017-06-07 | SSTI | 0.02115 | 32.6% | 0.6884% | 12.4% |  |
| 2016-02-24 | XXIA@2004-01-02 | XXIA | 0.02411 | 27.6% | 0.6653% | 12.0% |  |
| 2016-05-11 | ODP@2004-01-02 | ODP | 0.01601 | -40.4% | -0.6469% | -11.6% |  |
| 2019-11-07 | LTRPA@2014-08-28 | LTRPA | 0.02172 | -28.7% | -0.6243% | -11.2% |  |
| 2012-11-01 | ABMD@2004-01-02 | ABMD | 0.01808 | -31.3% | -0.5663% | -10.2% |  |
| 2016-05-31 | CLF@2004-01-02 | CLF | 0.01420 | 39.4% | 0.5596% | 10.1% |  |
| 2015-10-30 | YELL@2004-01-02 | YRCW | 0.01591 | 31.8% | 0.5065% | 9.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.14 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **91,030**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
