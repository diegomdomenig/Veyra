# r2_al23_rec_event_surge__flag1

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months; x = -1 where SURGE >= 1, else 0.

Family AL, catalogue idea AL23; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.77 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.77 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 137% / 21% / 131% |
| rank IC (1 session ahead), mean | 0.0165 |
| IC information ratio, annualised | 1.57 |
| IC t-stat (Newey-West, 10 lags) | 2.55 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0165 / 2.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.15 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.56 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 2.21% |
| daily turnover | 4.5% |
| cost-model cost a year | 2.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.92% / 4.16% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.77 | 0.42 |
| residual Sharpe after momentum and reversal | 0.77 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.38 |
| rank IC x 100 | 1.65 | 0.06 |
| IC t-stat | 2.55 | 0.14 |
| P&L t-stat, gross, unsmoothed | 1.15 | 0.68 |
| Sharpe, gross, best-net half-life | 0.77 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.31 |
| best-net half-life | 0 | 0 |
| style R² | 0.06 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **0.77** | 0.06 | -0.08 | 0.02 |
| unsmoothed (h0) | 0.77 | 0.77 | 0.06 | -0.08 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.06 | 0.10 | -0.06 | 0.04 | -0.02 | 0.11 | 0.09 | 0.02 | -0.04 | -0.02 | -0.01 | -0.13 | -0.05 | 0.09 | 0.06 | 0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.56 | 0.77 | 2.21% | 0.56% | 4.5% |
| 2 | 0.53 | 0.73 | 2.09% | 0.50% | 4.0% |
| 5 | 0.54 | 0.72 | 2.08% | 0.47% | 3.7% |
| 10 | 0.44 | 0.62 | 1.66% | 0.43% | 3.4% |
| 20 | 0.31 | 0.48 | 1.13% | 0.40% | 3.1% |
| 40 | 0.24 | 0.41 | 0.84% | 0.36% | 2.9% |
| 60 | 0.20 | 0.37 | 0.68% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.65 | 1.68 | 1.60 | 1.60 | 1.61 | 1.55 | 1.57 | 1.47 | 1.42 | 1.53 | 1.45 | 1.38 | 1.38 | 1.25 | 1.21 | 1.23 | 1.20 | 1.17 | 1.26 | 1.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 2.29 | 1.03 | 0.82 | 1.03 | 0.82 | 1.03 | 0.82 |
| 2023 | 1.00 | 0.52 | 0.32 | 0.52 | 0.32 | 0.52 | 0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: 137% of the gross P&L (21% of the absolute contributions); top 10 names: 131%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 3.03% against 3.02%).
- Against the market: long side -0.92% a year (Sharpe -0.16), short side 4.16% (Sharpe 0.63; positive = its names lagged the market); long share -28%. Raw: long -0.06%, short 3.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | -0.51% | -0.25 | 0.16 |
| mid | 72% | 2.17% | 0.85 | 0.25 |
| high | 45% | 1.36% | 0.51 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAX@2004-01-02 | BAX | 0.898% | 29.7% | 501 |
| OMCL@2004-01-02 | OMCL | 0.729% | 24.1% | 418 |
| HYH@2014-11-03 | AVNS | 0.711% | 23.5% | 501 |
| ICUI@2004-01-02 | ICUI | 0.681% | 22.5% | 501 |
| HLF@2004-12-16 | HLF | 0.542% | 17.9% | 438 |
| ALGN@2004-01-02 | ALGN | -0.510% | -16.9% | 501 |
| QDEL@2004-01-02 | QDEL | 0.460% | 15.2% | 501 |
| MASI@2007-08-08 | MASI | 0.444% | 14.7% | 501 |
| APLS@2017-11-09 | APLS | -0.418% | -13.8% | 501 |
| PFE@2004-01-02 | PFE | 0.414% | 13.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-28 | VTRS@2020-11-17 | VTRS | -0.04105 | -24.3% | 0.9966% | 16.6% |  |
| 2023-07-18 | MASI@2007-08-08 | MASI | -0.03983 | -20.0% | 0.7965% | 13.3% |  |
| 2023-05-03 | HYH@2014-11-03 | AVNS | -0.04861 | -15.6% | 0.7587% | 12.6% |  |
| 2022-11-03 | TNDM@2013-11-14 | TNDM | -0.02621 | -28.4% | 0.7438% | 12.4% |  |
| 2023-01-10 | IRTC@2016-10-20 | IRTC | -0.05228 | 12.7% | -0.6643% | -11.1% |  |
| 2023-11-07 | ICUI@2004-01-02 | ICUI | -0.03671 | -17.3% | 0.6356% | 10.6% |  |
| 2023-12-14 | APLS@2017-11-09 | APLS | -0.03412 | -17.0% | 0.5806% | 9.7% |  |
| 2023-07-27 | ALGN@2004-01-02 | ALGN | -0.04202 | 13.4% | -0.5621% | -9.4% |  |
| 2023-02-09 | BAX@2004-01-02 | BAX | -0.04442 | -12.1% | 0.5387% | 9.0% |  |
| 2023-12-01 | APLS@2017-11-09 | APLS | -0.03614 | 14.3% | -0.5173% | -8.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.14 | 1.59 | 1.28 |

## Trials

Trials in this window, every evaluation counted: **1,814**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
