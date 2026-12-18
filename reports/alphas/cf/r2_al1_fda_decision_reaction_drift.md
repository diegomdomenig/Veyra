# r2_al1_fda_decision_reaction_drift

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; x = clip(RZ, +-4) where |RZ| >= 1, decayed linearly over 20 sessions (catalogue main, variant a).

Family AL, catalogue idea AL1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 37% / 31% |
| rank IC (1 session ahead), mean | -0.0122 |
| IC information ratio, annualised | -1.19 |
| IC t-stat (Newey-West, 10 lags) | -1.49 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.92 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | 1.49% |
| daily turnover | 13.0% |
| cost-model cost a year | 9.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.60% / 0.69% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 5% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.50.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.98 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.55 | 0.82 |
| residual Sharpe after momentum and reversal | 0.56 | 1.00 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 1.07 |
| rank IC x 100 | -1.22 | 0.06 |
| IC t-stat | -1.49 | 0.06 |
| P&L t-stat, gross, unsmoothed | 0.92 | 1.39 |
| Sharpe, gross, best-net half-life | 0.55 | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.86 |
| best-net half-life | 0 | 5 |
| style R² | 0.03 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.56** | -0.00 | -0.07 | 0.00 |
| unsmoothed (h0) | 0.55 | 0.56 | -0.00 | -0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.03 | 0.04 | 0.03 | 0.01 | 0.07 | 0.02 | 0.06 | 0.03 | -0.05 | -0.00 | -0.04 | 0.03 | -0.04 | 0.06 | 0.03 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.55 | 1.49% | 1.64% | 13.0% |
| 2 | 0.17 | 0.39 | 1.05% | 1.26% | 10.0% |
| 5 | 0.01 | 0.21 | 0.07% | 1.03% | 8.1% |
| 10 | -0.07 | 0.10 | -0.43% | 0.85% | 6.8% |
| 20 | -0.32 | -0.19 | -2.32% | 0.69% | 5.4% |
| 40 | -0.18 | -0.07 | -1.44% | 0.60% | 4.8% |
| 60 | -0.93 | -0.88 | -14.57% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.22 | -1.27 | -1.91 | -1.91 | -2.40 | -1.71 | -1.46 | -1.08 | -1.24 | -1.64 | -2.08 | -1.96 | -2.21 | -1.97 | -1.55 | -0.93 | -1.28 | -0.77 | -0.26 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.01 | 1.30 | 1.00 | 1.30 | 1.00 | 1.30 | 1.00 |
| 2023 | -2.30 | -0.22 | -0.52 | -0.22 | -0.52 | -0.22 | -0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: 63% of the gross P&L (37% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 3.75% against 3.26%).
- Against the market: long side 2.60% a year (Sharpe 0.38), short side 0.69% (Sharpe 0.11; positive = its names lagged the market); long share 79%. Raw: long 9.14%, short -5.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.45% | 0.15 | 0.08 |
| mid | 129% | 4.22% | 1.16 | 0.10 |
| high | -43% | -1.41% | -0.28 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GILD@2004-01-02 | GILD | -2.542% | -78.0% | 266 |
| SWTX@2019-09-13 | SWTX | 2.334% | 71.7% | 10 |
| VTRS@2020-11-17 | VTRS | 1.781% | 54.7% | 266 |
| LLY@2004-01-02 | LLY | 1.517% | 46.6% | 266 |
| BIIB@2004-01-02 | BIIB | -1.342% | -41.2% | 266 |
| RVNC@2014-02-06 | RVNC | 1.300% | 39.9% | 266 |
| TGTX@2013-05-30 | TGTX | 1.279% | 39.3% | 250 |
| MRK@2004-01-02 | MRK | -1.265% | -38.8% | 266 |
| GBT@2015-08-12 |  | -1.072% | -32.9% | 90 |
| CPRX@2006-11-08 | CPRX | -0.989% | -30.4% | 185 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-28 | VTRS@2020-11-17 | VTRS | -0.11179 | -24.3% | 2.7141% | 41.9% |  |
| 2022-10-28 | GILD@2004-01-02 | GILD | -0.18941 | 12.9% | -2.4472% | -37.8% |  |
| 2023-11-07 | BMRN@2004-01-02 | BMRN | 0.16048 | 12.2% | 1.9518% | 30.1% |  |
| 2023-11-30 | SWTX@2019-09-13 | SWTX | 0.14603 | 13.3% | 1.9377% | 29.9% |  |
| 2023-01-11 | TGTX@2013-05-30 | TGTX | 0.14960 | 8.7% | 1.3014% | 20.1% |  |
| 2022-01-18 | GBT@2015-08-12 | GBT | 0.23561 | -5.4% | -1.2679% | -19.6% |  |
| 2023-01-09 | TGTX@2013-05-30 | TGTX | 0.15159 | 7.9% | 1.1930% | 18.4% |  |
| 2023-01-04 | TGTX@2013-05-30 | TGTX | 0.15050 | -7.3% | -1.1057% | -17.1% |  |
| 2023-12-21 | GKOS@2015-06-25 | GKOS | 0.15316 | 6.9% | 1.0602% | 16.4% |  |
| 2023-12-22 | SWTX@2019-09-13 | SWTX | 0.15479 | 6.7% | 1.0384% | 16.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.56 | -1.08 | -0.34 |

## Trials

Trials in this window, every evaluation counted: **1,240**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
