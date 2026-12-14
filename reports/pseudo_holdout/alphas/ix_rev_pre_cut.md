# ix_rev_pre_cut

**Pseudo-holdout run** (one frozen run): the half-life is the in-sample one (h = 20), not chosen on this window; the in-sample tear sheet is [reports/alphas/ix_rev_pre_cut.md](../../alphas/ix_rev_pre_cut.md).

Minus the 15:00-15:30 return (12:00-12:30 on early closes), 5-minute bars.

Family J, catalogue idea J16; neutralisation: industry+style; window ph (2020-01-02 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 0.83 |
| years with positive IC | 100% |
| smoothing half-life, frozen from in-sample (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, frozen half-life | 1.31 |
| **Sharpe, net of 5 bps/side** | **0.28** |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | 1.01% |
| daily turnover | 26.8% |
| cost-model cost a year | 7.11% |
| long leg / short leg excess return a year | 1.73% / 2.89% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the frozen half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.08 | 0.39 | -0.25 | -0.07 | 0.26 | 0.22 | -0.40 | 0.32 | -0.13 | -0.28 | -0.18 | -0.33 | -0.25 | 0.21 | 0.44 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.61 | 0.61 | -15.21% | 16.98% | 134.8% |
| 20 | 0.28 | 1.31 | 1.01% | 3.38% | 26.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | -0.23 | -0.21 | 0.26 | -0.22 | -0.06 | 0.10 | 0.27 | -0.28 | 0.11 | 0.19 | 0.43 | 0.34 | -0.08 | -0.04 | -0.39 | 0.15 | -0.29 | -0.43 | 0.03 |

## By year (frozen half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2020 | 0.20 | 2.09 | 1.09 |
| 2021 | 0.28 | 0.45 | -0.62 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.22 | 0.89 |
