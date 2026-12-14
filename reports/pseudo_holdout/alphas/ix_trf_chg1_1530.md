# ix_trf_chg1_1530

**Pseudo-holdout run** (one frozen run): the half-life is the in-sample one (h = 20), not chosen on this window; the in-sample tear sheet is [reports/alphas/ix_trf_chg1_1530.md](../../alphas/ix_trf_chg1_1530.md).

As ix_trf_chg1 with the TRF share of volume before 15:30.

Family J, catalogue idea J16; neutralisation: industry+style; window ph (2020-01-02 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.05 |
| years with positive IC | 50% |
| smoothing half-life, frozen from in-sample (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, frozen half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.93** |
| Sharpe, net, traded one session later | -1.11 |
| Sharpe, net of the cost model ($100M) | -1.53 |
| annual return, net of 5 bps | -2.02% |
| daily turnover | 15.5% |
| cost-model cost a year | 3.24% |
| long leg / short leg excess return a year | -0.17% / 0.29% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the frozen half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.08 | -0.17 | -0.03 | 0.07 | 0.03 | -0.29 | -0.07 | -0.21 | 0.18 | 0.07 | 0.22 | 0.24 | 0.11 | 0.00 | 0.21 | -1.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.89 | 1.07 | -11.99% | 13.90% | 110.4% |
| 20 | -0.93 | 0.08 | -2.02% | 1.95% | 15.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.32 | -0.26 | -0.35 | -0.20 | -0.13 | -0.02 | -0.21 | -0.23 | -0.11 | -0.11 | -0.00 | -0.08 | -0.02 | -0.14 | 0.05 | 0.10 | 0.01 | -0.29 | 0.02 |

## By year (frozen half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2020 | 0.09 | -0.98 | -1.90 |
| 2021 | -0.10 | 1.36 | 0.21 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.10 | 0.13 |
