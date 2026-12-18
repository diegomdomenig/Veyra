# r2_pa7_resid_on_id_split__blend

Equal blend of the finished __tri_1530 and __1530_gap scores (the kernel and the five-session form to 15:30).

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.57 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 10% / 22% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.31 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.94 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 8.0% |
| cost-model cost a year | 2.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.44% / 0.89% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.79 |
| residual Sharpe after momentum and reversal | 0.66 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.79 |
| rank IC x 100 | 0.09 | 0.18 |
| IC t-stat | 0.31 | 0.62 |
| P&L t-stat, gross, unsmoothed | 0.81 | 1.12 |
| Sharpe, gross, best-net half-life | 0.14 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.66** | 0.04 | 0.51 | 0.57 |
| unsmoothed (h0) | 0.58 | 0.66 | 0.04 | 0.51 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.49 | 0.42 | -0.03 | -0.01 | -0.01 | 0.41 | -0.55 | -0.36 | 0.05 | -0.44 | 0.09 | 0.10 | -0.08 | 0.03 | 0.00 | 0.58 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.94 | 0.58 | -5.36% | 6.72% | 53.3% |
| 2 | -0.88 | 0.26 | -2.45% | 2.93% | 23.3% |
| 5 | -0.82 | -0.03 | -2.24% | 1.90% | 15.1% |
| 10 | -0.77 | -0.15 | -2.09% | 1.45% | 11.5% |
| 20 | -0.57 | -0.06 | -1.63% | 1.20% | 9.5% |
| 40 | -0.33 | 0.09 | -1.03% | 1.06% | 8.4% |
| 60 | -0.23 | 0.14 | -0.78% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | -0.28 | -0.20 | -0.26 | -0.23 | -0.18 | -0.09 | -0.30 | -0.29 | -0.28 | -0.17 | -0.16 | -0.12 | -0.10 | -0.23 | -0.33 | -0.27 | -0.30 | -0.32 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.04 | 0.49 | -1.69 | 0.49 | -1.69 | 0.10 | -0.24 |
| 2023 | 0.14 | 0.74 | -2.39 | 0.74 | -2.39 | 0.19 | -0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: 25% of the gross P&L (10% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.55% against 1.61%).
- Against the market: long side 1.14% a year (Sharpe 0.75), short side 0.46% (Sharpe 0.33; positive = its names lagged the market); long share 71%. Raw: long 2.07%, short -0.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -32% | -0.51% | -0.44 | 0.33 |
| mid | 118% | 1.89% | 1.51 | 0.33 |
| high | 14% | 0.22% | 0.16 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.160% | -9.9% | 430 |
| RETA@2016-05-26 | RETA | 0.150% | 9.4% | 407 |
| FVRR@2019-06-13 | FVRR | 0.108% | 6.7% | 501 |
| HMST@2012-02-10 | HMST | -0.096% | -6.0% | 461 |
| RNG@2013-09-27 | RNG | 0.095% | 5.9% | 501 |
| SPWRA@2008-09-30 | SPWR | 0.091% | 5.7% | 461 |
| MRTX@2013-07-15 | MRTX | -0.089% | -5.5% | 455 |
| NOVA@2019-07-25 | NOVA | 0.088% | 5.5% | 501 |
| RUN@2015-08-05 | RUN | 0.083% | 5.2% | 501 |
| BLI@2004-01-02 | BIG | 0.082% | 5.1% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00086 | 268.1% | 0.2316% | 7.3% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00096 | 198.9% | 0.1911% | 6.0% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00124 | 81.8% | -0.1019% | -3.2% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00113 | 81.7% | 0.0924% | 2.9% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | 0.00141 | -61.8% | -0.0870% | -2.7% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00079 | 109.2% | 0.0863% | 2.7% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | 0.00151 | -55.0% | -0.0832% | -2.6% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00085 | 97.0% | 0.0828% | 2.6% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00109 | 75.9% | -0.0825% | -2.6% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | 0.00110 | -70.5% | -0.0772% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.49 | 0.29 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **3,270**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
