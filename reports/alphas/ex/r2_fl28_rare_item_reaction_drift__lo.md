# r2_fl28_rare_item_reaction_drift__lo

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; only the routine half (u < 0.5: the fade leg); held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.20 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 109% / 26% / -25% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.92 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.75 |
| Sharpe, net, traded one session later | -0.85 |
| Sharpe, net of the cost model ($100M) | -1.46 |
| annual return, net of 5 bps | -1.18% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.65% / 0.32% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.36 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.37 | 0.33 |
| residual Sharpe after momentum and reversal | 0.20 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.39 |
| rank IC x 100 | 0.23 | 0.24 |
| IC t-stat | 1.92 | 2.41 |
| P&L t-stat, gross, unsmoothed | 1.17 | 1.04 |
| Sharpe, gross, best-net half-life | -0.23 | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 | -0.77 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.37 | **0.20** | -0.02 | 0.12 | 0.07 |
| unsmoothed (h0) | 0.37 | 0.20 | -0.02 | 0.12 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.18 | 0.01 | -0.03 | -0.01 | 0.04 | -0.34 | -0.04 | -0.13 | -0.18 | 0.15 | 0.18 | 0.12 | 0.16 | -0.10 | 0.18 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.75 | 0.37 | -3.11% | 3.51% | 27.9% |
| 2 | -1.32 | 0.36 | -2.18% | 2.52% | 20.0% |
| 5 | -1.21 | 0.24 | -1.82% | 1.93% | 15.3% |
| 10 | -1.02 | 0.16 | -1.43% | 1.41% | 11.2% |
| 20 | -0.88 | 0.02 | -1.20% | 0.98% | 7.8% |
| 40 | -0.85 | -0.15 | -1.17% | 0.71% | 5.6% |
| 60 | -0.84 | -0.23 | -1.18% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.17 | 0.21 | 0.12 | 0.16 | 0.11 | -0.03 | -0.07 | -0.07 | -0.06 | -0.11 | -0.11 | -0.02 | 0.09 | 0.07 | 0.13 | 0.12 | 0.21 | 0.16 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | -0.24 | -2.72 | -0.24 | -2.72 | -2.12 | -2.78 |
| 2013 | 0.19 | -0.00 | -2.46 | -0.00 | -2.46 | -0.63 | -1.39 |
| 2014 | -0.01 | -0.14 | -2.85 | -0.14 | -2.85 | -0.78 | -1.50 |
| 2015 | -0.06 | -0.58 | -2.83 | -0.58 | -2.83 | -1.37 | -1.91 |
| 2016 | 0.39 | 0.06 | -2.11 | 0.06 | -2.11 | 0.62 | 0.01 |
| 2017 | -0.04 | 1.51 | -1.01 | 1.51 | -1.01 | -0.30 | -1.06 |
| 2018 | 0.63 | 2.03 | -0.11 | 2.03 | -0.11 | 0.70 | -0.00 |
| 2019 | 0.01 | 0.23 | -1.98 | 0.23 | -1.98 | 0.30 | -0.35 |
| 2020 | 0.19 | 1.66 | 0.15 | 1.66 | 0.15 | 1.01 | 0.59 |
| 2021 | 0.47 | -1.16 | -2.94 | -1.16 | -2.94 | -0.70 | -1.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.37

- Top 1% of name-days: 109% of the gross P&L (26% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.68% against 0.66%).
- Against the market: long side -0.73% a year (Sharpe -0.48), short side 1.42% (Sharpe 0.99; positive = its names lagged the market); long share -106%. Raw: long 7.12%, short -6.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -49% | -0.32% | -0.28 | 0.29 |
| mid | 85% | 0.56% | 0.47 | 0.31 |
| high | 65% | 0.42% | 0.38 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.088% | 13.4% | 1742 |
| LXU@2004-01-02 | LXU | -0.084% | -12.9% | 1592 |
| PATK@2004-01-02 | PATK | -0.084% | -12.8% | 1491 |
| CHGO@2004-01-02 | BJRI | -0.075% | -11.4% | 2517 |
| OII@2004-01-02 | OII | 0.074% | 11.2% | 2075 |
| ACOR@2006-02-10 | ACOR | -0.072% | -10.9% | 1929 |
| NVAX@2004-01-02 | NVAX | -0.071% | -10.9% | 985 |
| AAOI@2013-09-26 | AAOI | -0.070% | -10.6% | 1553 |
| TLRY@2018-07-19 | TLRY | 0.067% | 10.2% | 588 |
| ANF@2004-01-02 | ANF | 0.066% | 10.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00362 | 230.9% | 0.8352% | 12.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00357 | 96.0% | -0.3425% | -5.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00419 | -81.2% | 0.3399% | 5.2% | yes |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00417 | 81.4% | -0.3394% | -5.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00383 | 74.6% | 0.2860% | 4.4% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00340 | 81.6% | 0.2776% | 4.2% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00385 | -69.4% | -0.2670% | -4.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00261 | 99.8% | 0.2601% | 4.0% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00295 | 87.0% | 0.2570% | 3.9% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00296 | -85.4% | -0.2528% | -3.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.20 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **23,088**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
