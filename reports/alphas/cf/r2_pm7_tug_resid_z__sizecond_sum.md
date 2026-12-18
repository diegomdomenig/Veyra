# r2_pm7_tug_resid_z__sizecond_sum

__sizecond on unscaled leg sums.

Family PM, catalogue idea PM7; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.27 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.37 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -92% / 12% / 11% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.00 |
| IC t-stat (Newey-West, 10 lags) | 1.53 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 1.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.38 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.17% / 0.94% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.53 |
| best-gross half-life | 10 | 2 |
| Sharpe, gross, unsmoothed | 0.24 | 0.46 |
| residual Sharpe after momentum and reversal | 0.27 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.57 |
| rank IC x 100 | 0.33 | 0.75 |
| IC t-stat | 1.53 | 2.24 |
| P&L t-stat, gross, unsmoothed | 0.38 | 0.82 |
| Sharpe, gross, best-net half-life | 0.33 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.37 |
| best-net half-life | 10 | 10 |
| style R² | 0.53 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.33 | **0.27** | 0.32 | -0.05 | 0.49 |
| unsmoothed (h0) | 0.24 | 0.13 | 0.33 | -0.04 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.33 | -0.30 | 0.02 | 0.08 | 0.01 | -0.29 | 0.65 | 0.13 | 0.04 | 0.26 | -0.21 | -0.13 | 0.02 | -0.04 | -0.01 | 0.53 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.24 | -0.82% | 1.16% | 9.2% |
| 2 | -0.05 | 0.31 | -0.12% | 0.61% | 4.9% |
| 5 | 0.02 | 0.33 | 0.06% | 0.48% | 3.8% |
| 10 | 0.05 | 0.33 | 0.12% | 0.42% | 3.3% |
| 20 | 0.05 | 0.32 | 0.11% | 0.38% | 3.0% |
| 40 | -0.04 | 0.23 | -0.08% | 0.35% | 2.8% |
| 60 | -0.11 | 0.16 | -0.24% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.38 | 0.39 | 0.38 | 0.39 | 0.40 | 0.41 | 0.39 | 0.38 | 0.38 | 0.36 | 0.35 | 0.35 | 0.33 | 0.33 | 0.31 | 0.30 | 0.31 | 0.28 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.23 | 0.55 | 0.24 | 0.23 | -0.40 | 0.55 | 0.24 |
| 2023 | 0.44 | 0.13 | -0.12 | 0.25 | -0.28 | 0.13 | -0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.33

- Top 1% of name-days: -92% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.84% against 0.79%).
- Against the market: long side -0.17% a year (Sharpe -0.12), short side 0.94% (Sharpe 0.54; positive = its names lagged the market); long share -22%. Raw: long 0.74%, short 0.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -44% | -0.35% | -0.27 | 0.42 |
| mid | 59% | 0.47% | 0.41 | 0.34 |
| high | 85% | 0.67% | 0.49 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.185% | 23.5% | 439 |
| HAQ.U@2005-07-29 | ALT | -0.115% | -14.6% | 230 |
| TMDX@2019-05-02 | TMDX | 0.108% | 13.6% | 501 |
| VACQ@2020-11-24 | RKLB | 0.101% | 12.8% | 209 |
| OM@2020-09-15 | OM | -0.100% | -12.7% | 147 |
| ADPT@2019-06-27 | ADPT | 0.097% | 12.3% | 461 |
| CRTX@2019-05-09 | CRTX | -0.096% | -12.1% | 39 |
| RYTM@2017-10-05 | RYTM | 0.095% | 12.0% | 437 |
| PRVB@2018-07-24 |  | -0.094% | -11.9% | 81 |
| WRLD@2004-01-02 | WRLD | -0.091% | -11.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00148 | 198.9% | 0.2935% | 18.7% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00078 | 259.7% | -0.2015% | -12.9% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00120 | 124.8% | 0.1498% | 9.5% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00053 | 268.1% | -0.1421% | -9.1% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00094 | 135.8% | -0.1279% | -8.2% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00149 | -83.1% | -0.1238% | -7.9% | yes |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00116 | 99.7% | -0.1155% | -7.4% |  |
| 2022-08-23 | INDO@2019-12-19 | INDO | -0.00221 | 49.4% | -0.1089% | -6.9% |  |
| 2022-03-28 | PLT@2004-01-02 | POLY | 0.00204 | 52.6% | 0.1076% | 6.9% |  |
| 2023-03-21 | HAQ.U@2005-07-29 | ALT | 0.00176 | -54.7% | -0.0960% | -6.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: -77% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.64% against 0.59%).
- Against the market: long side -0.52% a year (Sharpe -0.36), short side 1.10% (Sharpe 0.61; positive = its names lagged the market); long share -91%. Raw: long 0.39%, short 0.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | -0.14% | -0.11 | 0.42 |
| mid | 35% | 0.20% | 0.17 | 0.34 |
| high | 90% | 0.53% | 0.36 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.177% | 30.0% | 439 |
| BTAI@2018-03-08 | BTAI | -0.112% | -19.0% | 419 |
| PRVB@2018-07-24 |  | -0.110% | -18.7% | 81 |
| TMDX@2019-05-02 | TMDX | 0.108% | 18.3% | 501 |
| HAQ.U@2005-07-29 | ALT | -0.107% | -18.1% | 230 |
| OM@2020-09-15 | OM | -0.106% | -17.9% | 147 |
| VACQ@2020-11-24 | RKLB | 0.097% | 16.4% | 209 |
| ACCD@2020-07-02 | ACCD | 0.094% | 16.0% | 501 |
| CRTX@2019-05-09 | CRTX | -0.094% | -15.9% | 39 |
| ADPT@2019-06-27 | ADPT | 0.093% | 15.7% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00153 | 198.9% | 0.3036% | 25.9% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00096 | 259.7% | -0.2484% | -21.2% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00129 | 124.8% | 0.1604% | 13.7% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00111 | 135.8% | -0.1510% | -12.9% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00135 | 99.7% | -0.1348% | -11.5% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00158 | -83.1% | -0.1310% | -11.2% | yes |
| 2022-03-28 | PLT@2004-01-02 | POLY | 0.00196 | 52.6% | 0.1032% | 8.8% |  |
| 2022-08-23 | INDO@2019-12-19 | INDO | -0.00202 | 49.4% | -0.0995% | -8.5% |  |
| 2022-05-27 | LBIO@2015-02-26 | IOVA | 0.00176 | -53.6% | -0.0941% | -8.0% |  |
| 2023-03-21 | HAQ.U@2005-07-29 | ALT | 0.00165 | -54.7% | -0.0904% | -7.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.29 | 1.05 |

## Trials

Trials in this window, every evaluation counted: **1,282**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
