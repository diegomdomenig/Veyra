# r2_ow1_skill_trade_follow__tb_h42_liq

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); skilled minus unskilled, live 42 sessions, only names in the top two thirds of 63-session dollar volume (as of t-1, held 21 sessions).

Family OW, catalogue idea OW1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.43 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 222% / 19% / -6% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -0.89 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.48 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.77 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.81% / 2.02% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.35 | 0.03 |
| residual Sharpe after momentum and reversal | 0.37 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.09 |
| rank IC x 100 | -0.11 | -0.23 |
| IC t-stat | -0.89 | -1.72 |
| P&L t-stat, gross, unsmoothed | 0.48 | 0.04 |
| Sharpe, gross, best-net half-life | 0.11 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.54 |
| best-net half-life | 20 | 20 |
| style R² | 0.08 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.35 | **0.37** | -0.05 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.35 | 0.37 | -0.05 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.06 | -0.07 | 0.12 | -0.06 | 0.00 | -0.07 | -0.14 | 0.06 | 0.05 | 0.08 | 0.13 | 0.07 | 0.15 | -0.00 | 0.08 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 0.35 | -1.65% | 2.16% | 17.2% |
| 2 | -0.55 | 0.20 | -1.15% | 1.31% | 10.4% |
| 5 | -0.51 | 0.12 | -0.99% | 0.98% | 7.8% |
| 10 | -0.46 | 0.10 | -0.83% | 0.77% | 6.1% |
| 20 | -0.38 | 0.11 | -0.66% | 0.61% | 4.8% |
| 40 | -0.48 | -0.06 | -0.86% | 0.51% | 4.1% |
| 60 | -0.52 | -0.12 | -0.95% | 0.47% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.15 | -0.11 | -0.09 | -0.04 | -0.09 | -0.14 | -0.21 | -0.20 | -0.19 | -0.16 | -0.15 | -0.15 | -0.16 | -0.05 | -0.02 | -0.03 | -0.10 | -0.20 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.02 | 1.09 | -0.00 | 1.09 | -0.00 | 0.87 | 0.37 |
| 2023 | -0.19 | -0.48 | -1.62 | -0.48 | -1.62 | -0.67 | -1.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.35

- Top 1% of name-days: 222% of the gross P&L (19% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.86% against 0.76%).
- Against the market: long side -0.97% a year (Sharpe -0.33), short side 1.67% (Sharpe 0.61; positive = its names lagged the market); long share -136%. Raw: long -0.12%, short 0.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -135% | -1.03% | -1.11 | 0.05 |
| mid | 8% | 0.06% | 0.03 | 0.54 |
| high | 227% | 1.73% | 1.16 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.342% | 44.9% | 481 |
| RSVA@2021-01-05 | ENVX | -0.319% | -42.0% | 441 |
| RICE@2020-12-14 |  | 0.316% | 41.6% | 149 |
| FRC@2010-12-09 |  | -0.298% | -39.2% | 333 |
| SI@2019-11-07 | SI | -0.250% | -32.8% | 314 |
| PAGS@2018-01-24 | PAGS | -0.240% | -31.6% | 501 |
| LBIO@2015-02-26 | IOVA | -0.236% | -31.1% | 457 |
| TWLO@2016-06-23 | TWLO | 0.218% | 28.7% | 501 |
| ROKU@2017-09-28 | ROKU | 0.217% | 28.5% | 501 |
| AYX@2017-03-24 | AYX | 0.208% | 27.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-10-17 | RICE@2020-12-14 | LFG | 0.00840 | 54.1% | 0.4547% | 30.1% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00409 | 75.9% | -0.3101% | -20.5% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00371 | 82.8% | -0.3071% | -20.3% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00099 | 268.1% | 0.2662% | 17.6% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00259 | 99.7% | -0.2577% | -17.1% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00366 | 66.3% | 0.2428% | 16.1% |  |
| 2023-07-20 | VIR@2019-10-11 | VIR | 0.00513 | -44.9% | -0.2304% | -15.2% |  |
| 2023-04-25 | FRC@2010-12-09 | FRC | 0.00461 | -49.4% | -0.2278% | -15.1% |  |
| 2023-11-07 | TMDX@2019-05-02 | TMDX | -0.00425 | 51.2% | -0.2178% | -14.4% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.00347 | -57.7% | -0.2002% | -13.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.11 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **1,198**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
