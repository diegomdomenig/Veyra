# ix_rv_e_21

**Pseudo-holdout run** (one frozen run): the half-life is the in-sample one (h = 10), not chosen on this window; the in-sample tear sheet is [reports/alphas/ix_rv_e_21.md](../../alphas/ix_rv_e_21.md).

Minus the 21-session mean realised variance of 5-minute returns (to 15:30).

Family J, catalogue idea J16; neutralisation: industry+style; window ph (2020-01-02 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.14 |
| years with positive IC | 50% |
| smoothing half-life, frozen from in-sample (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, frozen half-life | -0.44 |
| **Sharpe, net of 5 bps/side** | **-0.65** |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -2.77% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year | -1.25% / -0.57% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the frozen half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.10 | -0.32 | 0.05 | -0.05 | 0.10 | -0.44 | 0.19 | -0.57 | 0.03 | 0.44 | 0.20 | 0.25 | 0.17 | -0.35 | 0.54 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | -0.20 | -2.79% | 1.68% | 13.3% |
| 10 | -0.65 | -0.44 | -2.77% | 0.65% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.13 | -0.14 | -0.12 | -0.21 | -0.21 | -0.23 | -0.21 | -0.21 | -0.23 | -0.27 | -0.33 | -0.30 | -0.31 | -0.26 | -0.24 | -0.28 | -0.23 | -0.28 | -0.30 |

## By year (frozen half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2020 | -0.17 | -1.54 | -1.77 |
| 2021 | 0.05 | 0.63 | 0.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.39 | -0.51 |
