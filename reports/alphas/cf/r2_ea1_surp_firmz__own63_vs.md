# r2_ea1_surp_firmz__own63_vs

EA1 on releases with their own scale (at least 4 previous surprises), held 63 sessions, inverse-volatility sizing: the three levers that helped together.

Family EA, catalogue idea EA1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.17** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.27 / -0.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.00 / -0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 478% / 8% / -6% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 1.59 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | 0.0030 / 1.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.97 |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -0.93% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / -0.69% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.17 | 0.09 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | -0.17 | -0.04 |
| residual Sharpe after momentum and reversal | -0.27 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | -0.00 | 0.19 |
| rank IC x 100 | 0.27 | 0.42 |
| IC t-stat | 1.59 | 2.23 |
| P&L t-stat, gross, unsmoothed | -0.24 | -0.06 |
| Sharpe, gross, best-net half-life | -0.21 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 | -0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.17 | **-0.27** | 0.09 | 0.00 | 0.11 |
| unsmoothed (h0) | -0.17 | -0.27 | 0.09 | 0.00 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.06 | -0.24 | 0.16 | -0.11 | -0.20 | 0.32 | 0.00 | 0.03 | 0.22 | -0.10 | -0.14 | 0.35 | -0.01 | 0.15 | 0.39 | -1.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.97 | -0.17 | -1.27% | 0.80% | 6.3% |
| 2 | -0.97 | -0.34 | -1.28% | 0.59% | 4.7% |
| 5 | -0.86 | -0.28 | -1.14% | 0.52% | 4.1% |
| 10 | -0.78 | -0.23 | -1.02% | 0.47% | 3.7% |
| 20 | -0.73 | -0.23 | -0.99% | 0.43% | 3.4% |
| 40 | -0.68 | -0.23 | -0.97% | 0.39% | 3.1% |
| 60 | -0.63 | -0.21 | -0.93% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.26 | 0.25 | 0.26 | 0.30 | 0.32 | 0.34 | 0.32 | 0.32 | 0.31 | 0.32 | 0.30 | 0.28 | 0.27 | 0.23 | 0.26 | 0.25 | 0.24 | 0.23 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.47 | 0.40 | -0.38 | 0.40 | -0.38 | -0.26 | -0.67 |
| 2023 | 0.07 | -0.79 | -1.61 | -0.79 | -1.61 | -0.15 | -0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.17

- Top 1% of name-days: 478% of the gross P&L (8% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.00% against -0.23%).
- Against the market: long side 0.68% a year (Sharpe 0.34), short side -0.94% (Sharpe -0.51; positive = its names lagged the market); long share -270%. Raw: long 1.61%, short -1.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -140% | 0.32% | 0.46 | 0.32 |
| mid | 181% | -0.41% | -0.60 | 0.32 |
| high | 59% | -0.13% | -0.19 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.095% | -41.9% | 432 |
| SNTA@2007-02-06 | MDGL | -0.088% | 39.1% | 475 |
| EVA@2015-04-29 | EVA | 0.072% | -31.7% | 361 |
| MNDL@2013-06-12 | APPS | -0.070% | 31.1% | 430 |
| MCY@2004-01-02 | MCY | 0.057% | -25.5% | 482 |
| EBC@2020-10-15 | EBC | 0.056% | -24.9% | 374 |
| LGND@2004-01-02 | LGND | -0.055% | 24.5% | 479 |
| SCH@2004-01-02 | SCHW | 0.054% | -23.9% | 499 |
| BA@2004-01-02 | BA | -0.054% | 23.8% | 436 |
| JDSU@2004-01-02 | VIAV | -0.053% | 23.5% | 489 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00054 | 268.1% | -0.1456% | 32.5% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00069 | 124.8% | -0.0860% | 19.2% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00072 | 99.7% | 0.0719% | -16.0% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00060 | 109.2% | -0.0651% | 14.5% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00077 | 81.8% | -0.0626% | 14.0% |  |
| 2022-08-03 | ALNY@2004-05-28 | ALNY | -0.00123 | 49.3% | -0.0605% | 13.5% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00086 | -67.2% | 0.0581% | -13.0% |  |
| 2022-11-02 | ROG@2004-01-02 | ROG | -0.00126 | -44.3% | 0.0560% | -12.5% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00073 | 68.4% | -0.0502% | 11.2% |  |
| 2022-02-22 | ARM@2004-01-02 | MTOR | 0.00112 | 43.8% | 0.0489% | -10.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.20 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **764**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
