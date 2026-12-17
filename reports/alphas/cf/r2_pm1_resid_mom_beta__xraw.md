# r2_pm1_resid_mom_beta__xraw

Main with raw 12-1 momentum T-stat regressed out each day.

Family PM, catalogue idea PM1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.08 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.13 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -579% / 12% / 90% |
| rank IC (1 session ahead), mean | 0.0078 |
| IC information ratio, annualised | 1.58 |
| IC t-stat (Newey-West, 10 lags) | 2.29 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0078 / 2.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.24 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / -0.47% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.16 | 0.37 |
| residual Sharpe after momentum and reversal | -0.08 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.38 |
| rank IC x 100 | 0.78 | 1.21 |
| IC t-stat | 2.29 | 3.16 |
| P&L t-stat, gross, unsmoothed | 0.24 | 0.58 |
| Sharpe, gross, best-net half-life | 0.10 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.12 |
| best-net half-life | 10 | 2 |
| style R² | 0.83 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.16 | **-0.08** | 0.78 | 0.00 | 0.79 |
| unsmoothed (h0) | 0.16 | -0.08 | 0.78 | 0.00 | 0.79 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.29 | -0.35 | -0.05 | -0.01 | -0.06 | -0.35 | 0.85 | 0.08 | 0.03 | 0.35 | -0.10 | 0.14 | 0.33 | 0.14 | 0.07 | 0.83 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.16 | -0.91% | 1.38% | 11.0% |
| 2 | -0.07 | 0.14 | -0.32% | 0.68% | 5.4% |
| 5 | -0.06 | 0.11 | -0.26% | 0.51% | 4.0% |
| 10 | -0.05 | 0.10 | -0.23% | 0.42% | 3.4% |
| 20 | -0.07 | 0.08 | -0.28% | 0.37% | 3.0% |
| 40 | -0.12 | 0.03 | -0.48% | 0.34% | 2.7% |
| 60 | -0.19 | -0.04 | -0.72% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.78 | 0.78 | 0.80 | 0.79 | 0.83 | 0.87 | 0.85 | 0.83 | 0.84 | 0.89 | 0.87 | 0.83 | 0.85 | 0.84 | 0.85 | 0.88 | 0.92 | 0.91 | 0.89 | 0.93 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.06 | 0.56 | 0.27 | 0.56 | 0.27 | 0.37 | 0.24 |
| 2023 | 0.50 | -0.48 | -1.00 | -0.48 | -1.00 | -0.32 | -0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.16

- Top 1% of name-days: -579% of the gross P&L (12% of the absolute contributions); top 10 names: 90%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.56% against 0.72%).
- Against the market: long side 0.89% a year (Sharpe 0.39), short side -0.23% (Sharpe -0.09; positive = its names lagged the market); long share 134%. Raw: long 1.74%, short -1.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.26% | 0.15 | 0.31 |
| mid | 52% | 0.38% | 0.22 | 0.33 |
| high | 11% | 0.08% | 0.04 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.158% | 22.0% | 481 |
| PBF@2012-12-13 | PBF | 0.103% | 14.2% | 501 |
| CUBI@2013-05-16 | CUBI | -0.102% | -14.2% | 501 |
| MHO@2004-01-02 | MHO | 0.102% | 14.2% | 501 |
| EVA@2015-04-29 | EVA | 0.102% | 14.2% | 378 |
| WAL@2005-06-30 | WAL | -0.102% | -14.1% | 501 |
| NVTA@2015-02-12 | NVTA | 0.100% | 13.9% | 104 |
| CDLX@2018-02-09 | CDLX | 0.098% | 13.6% | 293 |
| HMST@2012-02-10 | HMST | 0.097% | 13.5% | 461 |
| SMCI@2007-03-29 | SMCI | 0.095% | 13.2% | 376 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-05 | PACW@2008-05-14 | PACW | -0.00210 | 81.7% | -0.1714% | -11.9% |  |
| 2023-05-04 | PACW@2008-05-14 | PACW | -0.00213 | -50.6% | 0.1077% | 7.5% |  |
| 2022-10-17 | RICE@2020-12-14 | LFG | 0.00194 | 54.1% | 0.1051% | 7.3% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | -0.00180 | -55.0% | 0.0991% | 6.9% |  |
| 2022-08-09 | VTNR@2013-02-13 | VTNR | 0.00221 | -44.2% | -0.0979% | -6.8% |  |
| 2023-03-10 | PACW@2008-05-14 | PACW | -0.00233 | -37.9% | 0.0884% | 6.2% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | 0.00171 | 50.6% | 0.0865% | 6.0% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | -0.00174 | 49.2% | -0.0855% | -6.0% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00030 | 268.1% | 0.0798% | 5.6% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | 0.00078 | 95.5% | 0.0749% | 5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.76 | 0.73 | 1.03 |

## Trials

Trials in this window, every evaluation counted: **218**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
