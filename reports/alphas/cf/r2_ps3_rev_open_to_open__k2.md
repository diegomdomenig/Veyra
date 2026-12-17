# r2_ps3_rev_open_to_open__k2

Minus the 2-day open-to-open residual move over sigma*sqrt(2) (plateau check).

Family PS, catalogue idea PS3; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -14% / 11% / 11% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 0.92 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 0.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.99 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.98 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | 0.69% |
| daily turnover | 14.0% |
| cost-model cost a year | 5.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / 2.52% |
| beta to the equal-weighted market | 0.12 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.42.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 1.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 1.65 |
| residual Sharpe after momentum and reversal | 0.89 | 1.29 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 1.63 |
| rank IC x 100 | 0.30 | 1.13 |
| IC t-stat | 0.92 | 1.90 |
| P&L t-stat, gross, unsmoothed | 0.99 | 2.16 |
| Sharpe, gross, best-net half-life | 0.49 | 1.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.17 |
| best-net half-life | 60 | 2 |
| style R² | 0.78 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.70 | **0.89** | 0.03 | 0.61 | 0.55 |
| unsmoothed (h0) | 0.70 | 0.89 | 0.03 | 0.61 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.53 | 0.50 | 0.04 | 0.01 | -0.01 | 0.44 | -0.73 | -0.35 | 0.07 | -0.51 | 0.06 | -0.00 | -0.20 | -0.06 | 0.04 | 0.78 | 0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.98 | 0.70 | -9.94% | 12.02% | 95.4% |
| 2 | -1.49 | 0.32 | -6.18% | 7.23% | 57.4% |
| 5 | -1.05 | 0.10 | -4.75% | 4.96% | 39.4% |
| 10 | -0.68 | 0.13 | -3.26% | 3.65% | 28.9% |
| 20 | -0.31 | 0.28 | -1.55% | 2.69% | 21.4% |
| 40 | -0.05 | 0.37 | -0.30% | 2.04% | 16.2% |
| 60 | 0.13 | 0.49 | 0.69% | 1.76% | 14.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | -0.06 | -0.43 | -0.39 | -0.00 | -0.05 | -0.37 | -0.42 | -0.22 | -0.05 | -0.06 | -0.27 | -0.23 | 0.13 | 0.15 | 0.30 | -0.08 | -0.75 | -0.36 | 0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.20 | 0.30 | -2.97 | 0.30 | -2.97 | 0.16 | -0.16 |
| 2023 | 0.41 | 1.25 | -3.05 | 1.25 | -3.05 | 0.96 | 0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.70

- Top 1% of name-days: -14% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 2.14% against 2.32%).
- Against the market: long side 1.34% a year (Sharpe 0.71), short side 0.98% (Sharpe 0.61; positive = its names lagged the market); long share 58%. Raw: long 2.20%, short 0.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.19% | 0.15 | 0.34 |
| mid | 57% | 1.33% | 0.93 | 0.34 |
| high | 34% | 0.80% | 0.52 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.141% | 6.0% | 436 |
| BBIO@2019-06-27 | BBIO | 0.131% | 5.6% | 501 |
| MARA@2014-07-28 | MARA | -0.109% | -4.7% | 481 |
| FRC@2010-12-09 |  | -0.102% | -4.4% | 333 |
| HCCHW@2018-07-18 | RDBX | 0.097% | 4.2% | 41 |
| NVCR@2015-10-02 | NVCR | 0.092% | 4.0% | 501 |
| SNTA@2007-02-06 | MDGL | -0.091% | -3.9% | 501 |
| PATH@2021-04-21 | PATH | 0.087% | 3.8% | 438 |
| NSTG@2013-06-26 | NSTG | 0.084% | 3.6% | 376 |
| SD@2016-10-04 | SD | -0.082% | -3.5% | 397 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00110 | 198.9% | 0.2190% | 4.7% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00080 | 268.1% | -0.2147% | -4.6% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00091 | 165.7% | 0.1510% | 3.3% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00081 | 135.8% | -0.1105% | -2.4% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | 0.00102 | 95.5% | 0.0969% | 2.1% |  |
| 2022-07-25 | HCCHW@2018-07-18 | RDBX | 0.00112 | 82.0% | 0.0916% | 2.0% |  |
| 2022-06-14 | HCCHW@2018-07-18 | RDBX | -0.00266 | -33.9% | 0.0904% | 2.0% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00107 | 82.5% | -0.0884% | -1.9% |  |
| 2023-05-05 | PACW@2008-05-14 | PACW | 0.00106 | 81.7% | 0.0870% | 1.9% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | 0.00153 | 56.0% | 0.0859% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.34 | 0.68 |

## Trials

Trials in this window, every evaluation counted: **148**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
