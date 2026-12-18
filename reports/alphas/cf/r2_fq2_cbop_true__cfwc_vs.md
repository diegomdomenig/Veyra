# r2_fq2_cbop_true__cfwc_vs

__cfwc sized by inverse volatility.

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.74 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.89 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -55% / 9% / -11% |
| rank IC (1 session ahead), mean | 0.0080 |
| IC information ratio, annualised | 2.26 |
| IC t-stat (Newey-West, 10 lags) | 3.23 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0080 / 3.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.09 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | 0.29 |
| annual return, net of 5 bps | 1.11% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.80% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 64% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.57 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 0.77 | 0.57 |
| residual Sharpe after momentum and reversal | 0.74 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.65 |
| rank IC x 100 | 0.80 | 1.39 |
| IC t-stat | 3.23 | 3.51 |
| P&L t-stat, gross, unsmoothed | 1.09 | 0.90 |
| Sharpe, gross, best-net half-life | 0.78 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.42 |
| best-net half-life | 20 | 10 |
| style R² | 0.52 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.78 | **0.74** | 0.10 | 0.00 | 0.05 |
| unsmoothed (h0) | 0.77 | 0.73 | 0.10 | 0.02 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.13 | -0.28 | 0.06 | -0.09 | -0.13 | 0.18 | 0.07 | 0.24 | 0.10 | -0.00 | -0.14 | 0.57 | -0.01 | 0.01 | 0.52 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.47 | 0.77 | 1.05% | 0.42% | 3.3% |
| 2 | 0.45 | 0.73 | 1.00% | 0.38% | 3.0% |
| 5 | 0.48 | 0.76 | 1.06% | 0.37% | 2.9% |
| 10 | 0.50 | 0.77 | 1.10% | 0.36% | 2.9% |
| 20 | 0.50 | 0.78 | 1.11% | 0.36% | 2.8% |
| 40 | 0.44 | 0.71 | 0.98% | 0.35% | 2.8% |
| 60 | 0.44 | 0.71 | 0.98% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.80 | 0.77 | 0.77 | 0.75 | 0.78 | 0.79 | 0.80 | 0.79 | 0.78 | 0.80 | 0.81 | 0.78 | 0.81 | 0.81 | 0.80 | 0.81 | 0.80 | 0.79 | 0.80 | 0.83 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.59 | -0.04 | -0.30 | -0.08 | -0.37 | -0.04 | -0.30 |
| 2023 | 1.01 | 1.77 | 1.48 | 1.81 | 1.49 | 1.77 | 1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.78

- Top 1% of name-days: -55% of the gross P&L (9% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.95% against 1.72%).
- Against the market: long side 0.91% a year (Sharpe 0.49), short side 0.80% (Sharpe 0.57; positive = its names lagged the market); long share 53%. Raw: long 1.81%, short -0.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.19% | 0.19 | 0.31 |
| mid | 14% | 0.24% | 0.23 | 0.33 |
| high | 75% | 1.29% | 1.24 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | 0.165% | 9.6% | 378 |
| SNTA@2007-02-06 | MDGL | -0.134% | -7.8% | 501 |
| RXDX@2021-03-12 |  | -0.126% | -7.3% | 187 |
| BRBR@2019-10-17 | BRBR | 0.120% | 7.0% | 418 |
| EGRX@2014-02-12 | EGRX | -0.116% | -6.7% | 501 |
| GSAH@2018-07-30 | VRT | -0.108% | -6.3% | 501 |
| FIC@2004-01-02 | FICO | 0.101% | 5.9% | 501 |
| BCC@2013-02-06 | BCC | 0.087% | 5.1% | 501 |
| MED@2004-01-02 | MED | -0.087% | -5.1% | 501 |
| KRTX@2019-06-28 | KRTX | -0.083% | -4.8% | 480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00100 | 268.1% | -0.2693% | -7.9% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00111 | 165.7% | -0.1843% | -5.4% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00156 | 68.4% | -0.1067% | -3.1% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00155 | -67.2% | 0.1039% | 3.0% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00138 | -74.6% | 0.1031% | 3.0% |  |
| 2022-11-02 | ROG@2004-01-02 | ROG | -0.00227 | -44.3% | 0.1006% | 2.9% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00114 | 87.5% | 0.0999% | 2.9% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | -0.00134 | 69.7% | -0.0933% | -2.7% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.00137 | 65.7% | -0.0900% | -2.6% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00177 | 49.9% | 0.0881% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.77

- Top 1% of name-days: -78% of the gross P&L (9% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.96% against 1.72%).
- Against the market: long side 1.00% a year (Sharpe 0.54), short side 0.71% (Sharpe 0.49; positive = its names lagged the market); long share 59%. Raw: long 1.91%, short -0.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.17% | 0.17 | 0.31 |
| mid | 13% | 0.22% | 0.21 | 0.33 |
| high | 77% | 1.33% | 1.28 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | 0.164% | 9.5% | 378 |
| SNTA@2007-02-06 | MDGL | -0.134% | -7.8% | 501 |
| RXDX@2021-03-12 |  | -0.126% | -7.3% | 187 |
| BRBR@2019-10-17 | BRBR | 0.118% | 6.8% | 418 |
| GSAH@2018-07-30 | VRT | -0.110% | -6.4% | 501 |
| EGRX@2014-02-12 | EGRX | -0.107% | -6.2% | 501 |
| FIC@2004-01-02 | FICO | 0.099% | 5.7% | 501 |
| MED@2004-01-02 | MED | -0.084% | -4.9% | 501 |
| BBIO@2019-06-27 | BBIO | -0.080% | -4.7% | 462 |
| BCC@2013-02-06 | BCC | 0.080% | 4.6% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00101 | 268.1% | -0.2709% | -7.9% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00109 | 165.7% | -0.1798% | -5.2% |  |
| 2022-11-02 | ROG@2004-01-02 | ROG | -0.00237 | -44.3% | 0.1048% | 3.1% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00152 | 68.4% | -0.1041% | -3.0% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00137 | -74.6% | 0.1020% | 3.0% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | -0.00142 | 69.7% | -0.0992% | -2.9% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00145 | -67.2% | 0.0972% | 2.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00066 | 135.8% | -0.0900% | -2.6% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00102 | 87.5% | 0.0896% | 2.6% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00175 | 49.9% | 0.0873% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 1.05 | 0.85 |

## Trials

Trials in this window, every evaluation counted: **568**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
