# r2_pm10_jump_mom__on_w126_rank

Overnight jumps of the last six months, ranked.

Family PM, catalogue idea PM10; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.47** |
| Sharpe, gross, unsmoothed | -0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -1.04 / -1.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.66 / -0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 188% / 10% / -38% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 0.71 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0017 / 0.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.61 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.87 |
| Sharpe, net, traded one session later | -0.89 |
| Sharpe, net of the cost model ($100M) | -1.20 |
| annual return, net of 5 bps | -2.00% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.19% / 0.02% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.47 | -0.36 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.47 | -0.36 |
| residual Sharpe after momentum and reversal | -1.04 | -0.83 |
| Sharpe, gross, returns clipped at ±30% | -0.66 | -0.50 |
| rank IC x 100 | 0.17 | 0.23 |
| IC t-stat | 0.71 | 0.88 |
| P&L t-stat, gross, unsmoothed | -0.61 | -0.47 |
| Sharpe, gross, best-net half-life | -0.53 | -0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 | -0.70 |
| best-net half-life | 2 | 2 |
| style R² | 0.72 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.47 | **-1.04** | 0.35 | -0.09 | 0.64 |
| unsmoothed (h0) | -0.47 | -1.04 | 0.35 | -0.09 | 0.64 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.45 | -0.30 | 0.09 | 0.07 | 0.01 | -0.29 | 0.73 | 0.21 | -0.04 | 0.34 | -0.17 | -0.20 | -0.03 | -0.15 | 0.12 | 0.72 | -1.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | -0.47 | -2.02% | 0.68% | 5.4% |
| 2 | -0.86 | -0.53 | -2.00% | 0.53% | 4.2% |
| 5 | -0.89 | -0.58 | -2.07% | 0.47% | 3.7% |
| 10 | -0.92 | -0.63 | -2.14% | 0.43% | 3.4% |
| 20 | -0.98 | -0.70 | -2.28% | 0.39% | 3.1% |
| 40 | -0.98 | -0.71 | -2.30% | 0.37% | 2.9% |
| 60 | -0.98 | -0.72 | -2.31% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.18 | 0.17 | 0.16 | 0.17 | 0.16 | 0.15 | 0.15 | 0.15 | 0.17 | 0.17 | 0.18 | 0.19 | 0.19 | 0.20 | 0.18 | 0.18 | 0.19 | 0.19 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.36 | -0.46 | -0.84 | -0.46 | -0.84 | -0.54 | -0.86 |
| 2023 | -0.03 | -0.49 | -0.91 | -0.49 | -0.91 | -0.51 | -0.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.47

- Top 1% of name-days: 188% of the gross P&L (10% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe -0.66 (return a year -1.46% against -1.10%).
- Against the market: long side -1.11% a year (Sharpe -0.99), short side 0.06% (Sharpe 0.04; positive = its names lagged the market); long share 106%. Raw: long -0.31%, short -0.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | -0.07% | -0.07 | 0.33 |
| mid | 39% | -0.43% | -0.44 | 0.34 |
| high | 54% | -0.59% | -0.51 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | 0.125% | -11.4% | 333 |
| MARA@2014-07-28 | MARA | 0.110% | -10.0% | 481 |
| SI@2019-11-07 | SI | 0.106% | -9.7% | 314 |
| GCP@2016-02-04 | AMV | -0.103% | 9.4% | 248 |
| PRVB@2018-07-24 |  | 0.102% | -9.3% | 81 |
| DMYI@2021-01-04 | IONQ | -0.096% | 8.7% | 418 |
| SNTA@2007-02-06 | MDGL | 0.090% | -8.2% | 501 |
| VRT@2020-02-10 | VRT | 0.086% | -7.9% | 501 |
| QNST@2010-02-11 | QNST | -0.084% | 7.7% | 501 |
| ELF@2016-09-22 | ELF | 0.078% | -7.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00088 | 259.7% | 0.2274% | -10.4% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00076 | 268.1% | 0.2045% | -9.4% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | 0.00136 | 95.5% | 0.1300% | -6.0% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00084 | 135.8% | 0.1144% | -5.3% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00054 | 198.9% | 0.1066% | -4.9% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00063 | 124.8% | -0.0786% | 3.6% |  |
| 2023-09-26 | ICPT@2004-01-02 | ICPT | -0.00099 | 79.2% | -0.0785% | 3.6% |  |
| 2023-08-10 | KORS@2011-12-15 | CPRI | -0.00139 | 55.7% | -0.0773% | 3.5% |  |
| 2023-05-05 | PACW@2008-05-14 | PACW | -0.00091 | 81.7% | -0.0747% | 3.4% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00091 | -80.6% | 0.0733% | -3.4% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.40 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **120**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
