# ix_range_shock_e

**Pseudo-holdout run** (one frozen run): the half-life is the in-sample one (h = 20), not chosen on this window; the in-sample tear sheet is [reports/alphas/ix_range_shock_e.md](../../alphas/ix_range_shock_e.md).

Minus log of today's 09:30-15:30 high/low range over its previous 63-session mean.

Family J, catalogue idea J16; neutralisation: industry+style; window ph (2020-01-02 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.04 |
| years with positive IC | 50% |
| smoothing half-life, frozen from in-sample (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, frozen half-life | 0.14 |
| **Sharpe, net of 5 bps/side** | **-0.46** |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -2.01% |
| daily turnover | 19.0% |
| cost-model cost a year | 4.08% |
| long leg / short leg excess return a year | 0.07% / 0.67% |
| beta to the equal-weighted market | -0.07 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the frozen half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.48 | -0.41 | 0.09 | 0.11 | -0.14 | 0.14 | 0.16 | 0.23 | 0.04 | -0.21 | -0.19 | -0.28 | -0.27 | -0.21 | 0.05 | 0.44 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.93 | -0.13 | -16.15% | 15.47% | 122.8% |
| 20 | -0.46 | 0.14 | -2.01% | 2.40% | 19.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.11 | -0.12 | 0.01 | 0.37 | 0.19 | 0.51 | -0.18 | -0.23 | -0.00 | 0.25 | 0.06 | -0.06 | 0.08 | 0.09 | 0.12 | 0.24 | -0.35 | 0.40 | -0.05 |

## By year (frozen half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2020 | 0.92 | 0.81 | 0.32 |
| 2021 | -0.95 | -0.88 | -1.69 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.02 | -0.07 |
