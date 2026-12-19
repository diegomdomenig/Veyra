# r2_fq66_value_remeasured_composite__xold_mom

Rank of the main score less its fit on the ranks of the old composite and 12-1 momentum.

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.07** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.21 / 1.00 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.00 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 10% / 22% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 0.59 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.76 |
| Sharpe, net, traded one session later | 0.72 |
| Sharpe, net of the cost model ($100M) | 0.45 |
| annual return, net of 5 bps | 1.31% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.47% / 0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.49.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 0.71 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.81 | 0.71 |
| residual Sharpe after momentum and reversal | 1.21 | 1.12 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.71 |
| rank IC x 100 | 0.10 | 0.55 |
| IC t-stat | 0.59 | 1.88 |
| P&L t-stat, gross, unsmoothed | 1.12 | 1.05 |
| Sharpe, gross, best-net half-life | 1.07 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 | 0.56 |
| best-net half-life | 60 | 40 |
| style R² | 0.32 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.07 | **1.21** | -0.08 | -0.07 | 0.08 |
| unsmoothed (h0) | 0.81 | 1.00 | -0.14 | -0.04 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.08 | -0.19 | -0.21 | 0.12 | 0.08 | -0.22 | 0.17 | -0.22 | -0.02 | 0.31 | 0.03 | 0.02 | -0.04 | -0.33 | 0.32 | 0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.81 | 0.30% | 0.88% | 7.0% |
| 2 | 0.39 | 0.79 | 0.69% | 0.46% | 3.6% |
| 5 | 0.45 | 0.80 | 0.79% | 0.38% | 3.0% |
| 10 | 0.49 | 0.83 | 0.87% | 0.34% | 2.7% |
| 20 | 0.59 | 0.92 | 1.03% | 0.32% | 2.5% |
| 40 | 0.70 | 1.02 | 1.22% | 0.31% | 2.4% |
| 60 | 0.76 | 1.07 | 1.31% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.07 | 0.04 | 0.06 | 0.07 | 0.05 | 0.07 | 0.04 | 0.04 | 0.05 | 0.05 | 0.06 | 0.05 | 0.04 | 0.02 | 0.04 | 0.03 | 0.04 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.32 | 1.50 | 1.17 | 1.03 | 0.41 | 1.50 | 1.17 |
| 2023 | -0.12 | 0.61 | 0.30 | 0.55 | -0.10 | 0.61 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.07

- Top 1% of name-days: 46% of the gross P&L (10% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 1.66% against 1.86%).
- Against the market: long side 1.47% a year (Sharpe 1.12), short side 0.39% (Sharpe 0.31; positive = its names lagged the market); long share 79%. Raw: long 2.38%, short -0.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.09% | 0.07 | 0.32 |
| mid | 34% | 0.64% | 0.78 | 0.33 |
| high | 61% | 1.13% | 1.08 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.197% | 10.6% | 439 |
| PRVB@2018-07-24 |  | 0.174% | 9.4% | 81 |
| LPG@2014-05-08 | LPG | 0.126% | 6.8% | 501 |
| SMCI@2007-03-29 | SMCI | -0.122% | -6.6% | 376 |
| PTGX@2016-08-11 | PTGX | 0.120% | 6.4% | 480 |
| CHRS@2014-11-06 | CHRS | -0.114% | -6.2% | 375 |
| IMGN@2004-01-02 | IMGN | 0.111% | 6.0% | 210 |
| EVA@2015-04-29 | EVA | 0.103% | 5.6% | 378 |
| ELF@2016-09-22 | ELF | -0.095% | -5.1% | 501 |
| CRTX@2019-05-09 | CRTX | -0.094% | -5.1% | 39 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00151 | 259.7% | 0.3911% | 10.6% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00114 | 198.9% | 0.2267% | 6.1% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00137 | 135.8% | 0.1855% | 5.0% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00127 | 124.8% | -0.1587% | -4.3% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00139 | 92.9% | -0.1291% | -3.5% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00134 | 93.9% | 0.1258% | 3.4% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00139 | 87.8% | -0.1221% | -3.3% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00068 | 165.7% | -0.1118% | -3.0% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | 0.00172 | -63.8% | -0.1095% | -3.0% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00085 | 118.4% | 0.1003% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.81

- Top 1% of name-days: 58% of the gross P&L (10% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.32% against 1.43%).
- Against the market: long side 1.21% a year (Sharpe 0.90), short side 0.22% (Sharpe 0.18; positive = its names lagged the market); long share 85%. Raw: long 2.14%, short -0.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.23% | -0.17 | 0.32 |
| mid | 20% | 0.29% | 0.33 | 0.33 |
| high | 96% | 1.36% | 1.41 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.168% | 11.7% | 436 |
| PRVB@2018-07-24 |  | 0.162% | 11.3% | 80 |
| PTGX@2016-08-11 | PTGX | 0.123% | 8.6% | 480 |
| LPG@2014-05-08 | LPG | 0.123% | 8.6% | 501 |
| CVNA@2017-04-28 | CVNA | 0.110% | 7.7% | 480 |
| SMCI@2007-03-29 | SMCI | -0.106% | -7.4% | 376 |
| EVA@2015-04-29 | EVA | 0.100% | 7.0% | 378 |
| CHRS@2014-11-06 | CHRS | -0.097% | -6.8% | 375 |
| EBS@2006-11-15 | EBS | -0.094% | -6.6% | 419 |
| ELF@2016-09-22 | ELF | -0.092% | -6.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00140 | 259.7% | 0.3643% | 12.8% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00095 | 198.9% | 0.1888% | 6.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00129 | 135.8% | 0.1746% | 6.1% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00123 | 124.8% | -0.1536% | -5.4% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00148 | 92.9% | -0.1379% | -4.9% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00141 | 87.8% | -0.1236% | -4.4% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00109 | 93.9% | 0.1024% | 3.6% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | 0.00157 | -63.8% | -0.1000% | -3.5% |  |
| 2022-11-10 | TGTX@2013-05-30 | TGTX | 0.00151 | 63.4% | 0.0958% | 3.4% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00081 | 118.4% | 0.0957% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | 0.16 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **5,804**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
