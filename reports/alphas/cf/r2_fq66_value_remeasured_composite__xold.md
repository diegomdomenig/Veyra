# r2_fq66_value_remeasured_composite__xold

Rank of the main score less its fit on the rank of the rebuilt old composite (__ctrl_old): what the remeasurement adds at equal plain value.

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.16** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.26 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.07 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 10% / 20% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 0.83 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.84 |
| Sharpe, net, traded one session later | 0.80 |
| Sharpe, net of the cost model ($100M) | 0.53 |
| annual return, net of 5 bps | 1.44% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.58% / 0.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.47.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.16 | 0.70 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.87 | 0.70 |
| residual Sharpe after momentum and reversal | 1.26 | 1.06 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 0.71 |
| rank IC x 100 | 0.14 | 0.63 |
| IC t-stat | 0.83 | 2.02 |
| P&L t-stat, gross, unsmoothed | 1.22 | 1.09 |
| Sharpe, gross, best-net half-life | 1.16 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.84 | 0.56 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.16 | **1.26** | -0.06 | -0.07 | 0.05 |
| unsmoothed (h0) | 0.87 | 1.01 | -0.11 | -0.03 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.10 | -0.19 | -0.22 | 0.13 | 0.06 | -0.15 | 0.18 | -0.24 | -0.00 | 0.32 | 0.05 | 0.02 | -0.04 | -0.32 | 0.30 | 0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.87 | 0.39% | 0.87% | 6.9% |
| 2 | 0.47 | 0.88 | 0.82% | 0.45% | 3.6% |
| 5 | 0.53 | 0.89 | 0.91% | 0.37% | 3.0% |
| 10 | 0.57 | 0.92 | 0.99% | 0.34% | 2.7% |
| 20 | 0.66 | 0.99 | 1.13% | 0.32% | 2.5% |
| 40 | 0.77 | 1.10 | 1.32% | 0.31% | 2.4% |
| 60 | 0.84 | 1.16 | 1.44% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.14 | 0.12 | 0.10 | 0.11 | 0.12 | 0.10 | 0.11 | 0.09 | 0.09 | 0.09 | 0.09 | 0.11 | 0.09 | 0.07 | 0.07 | 0.08 | 0.07 | 0.08 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.41 | 1.71 | 1.38 | 1.22 | 0.56 | 1.71 | 1.38 |
| 2023 | -0.14 | 0.56 | 0.25 | 0.50 | -0.13 | 0.56 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.16

- Top 1% of name-days: 44% of the gross P&L (10% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 1.75% against 1.99%).
- Against the market: long side 1.58% a year (Sharpe 1.20), short side 0.42% (Sharpe 0.34; positive = its names lagged the market); long share 79%. Raw: long 2.48%, short -0.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.11% | 0.08 | 0.32 |
| mid | 35% | 0.70% | 0.88 | 0.33 |
| high | 59% | 1.18% | 1.11 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.203% | 10.2% | 439 |
| PRVB@2018-07-24 |  | 0.180% | 9.0% | 81 |
| LPG@2014-05-08 | LPG | 0.125% | 6.3% | 501 |
| SMCI@2007-03-29 | SMCI | -0.119% | -6.0% | 376 |
| CHRS@2014-11-06 | CHRS | -0.115% | -5.8% | 375 |
| PTGX@2016-08-11 | PTGX | 0.113% | 5.7% | 480 |
| IMGN@2004-01-02 | IMGN | 0.109% | 5.5% | 210 |
| EVA@2015-04-29 | EVA | 0.098% | 4.9% | 378 |
| CRTX@2019-05-09 | CRTX | -0.096% | -4.8% | 39 |
| EGRX@2014-02-12 | EGRX | -0.095% | -4.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00156 | 259.7% | 0.4043% | 10.2% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00118 | 198.9% | 0.2341% | 5.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00140 | 135.8% | 0.1905% | 4.8% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00126 | 124.8% | -0.1579% | -4.0% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00141 | 92.9% | -0.1306% | -3.3% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00136 | 93.9% | 0.1272% | 3.2% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00141 | 87.8% | -0.1235% | -3.1% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | 0.00173 | -63.8% | -0.1106% | -2.8% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00081 | 118.4% | 0.0953% | 2.4% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00055 | 165.7% | -0.0915% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.87

- Top 1% of name-days: 47% of the gross P&L (10% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 1.37% against 1.51%).
- Against the market: long side 1.31% a year (Sharpe 0.98), short side 0.21% (Sharpe 0.17; positive = its names lagged the market); long share 86%. Raw: long 2.23%, short -0.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.21% | -0.16 | 0.32 |
| mid | 23% | 0.34% | 0.41 | 0.33 |
| high | 91% | 1.38% | 1.40 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.174% | 11.5% | 436 |
| PRVB@2018-07-24 |  | 0.165% | 10.9% | 80 |
| LPG@2014-05-08 | LPG | 0.123% | 8.1% | 501 |
| PTGX@2016-08-11 | PTGX | 0.117% | 7.7% | 480 |
| CVNA@2017-04-28 | CVNA | 0.113% | 7.5% | 480 |
| SMCI@2007-03-29 | SMCI | -0.103% | -6.8% | 376 |
| EVA@2015-04-29 | EVA | 0.098% | 6.5% | 378 |
| CHRS@2014-11-06 | CHRS | -0.098% | -6.5% | 375 |
| ELF@2016-09-22 | ELF | -0.093% | -6.1% | 501 |
| EBS@2006-11-15 | EBS | -0.088% | -5.8% | 419 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00142 | 259.7% | 0.3701% | 12.3% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00102 | 198.9% | 0.2023% | 6.7% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00129 | 135.8% | 0.1748% | 5.8% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00122 | 124.8% | -0.1524% | -5.1% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00151 | 92.9% | -0.1399% | -4.7% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00144 | 87.8% | -0.1263% | -4.2% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00114 | 93.9% | 0.1070% | 3.6% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | 0.00154 | -63.8% | -0.0980% | -3.3% |  |
| 2022-11-10 | TGTX@2013-05-30 | TGTX | 0.00154 | 63.4% | 0.0974% | 3.2% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00072 | 118.4% | 0.0857% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.37 | 0.18 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **5,818**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
