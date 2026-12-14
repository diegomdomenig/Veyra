# ix_vs_pre_cut_shock

**Pseudo-holdout run** (one frozen run): the half-life is the in-sample one (h = 20), not chosen on this window; the in-sample tear sheet is [reports/alphas/ix_vs_pre_cut_shock.md](../../alphas/ix_vs_pre_cut_shock.md).

Share of volume (to 15:30) traded 15:00-15:30, 5-session over previous 63-session mean (log).

Family J, catalogue idea J16; neutralisation: industry+style; window ph (2020-01-02 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 2.15 |
| IC t-stat (Newey-West, 10 lags) | 2.93 |
| years with positive IC | 100% |
| smoothing half-life, frozen from in-sample (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.70 |
| Sharpe, gross, frozen half-life | 0.53 |
| **Sharpe, net of 5 bps/side** | **-0.22** |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 12.7% |
| cost-model cost a year | 2.67% |
| long leg / short leg excess return a year | 0.55% / 0.74% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the frozen half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.22 | 0.10 | 0.07 | -0.07 | -0.00 | 0.26 | 0.01 | 0.15 | -0.35 | -0.21 | -0.20 | -0.26 | -0.21 | 0.15 | 0.30 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.44 | 1.70 | -4.14% | 6.77% | 53.7% |
| 20 | -0.22 | 0.53 | -0.54% | 1.60% | 12.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.30 | 0.05 | 0.04 | -0.05 | 0.03 | 0.11 | 0.26 | 0.11 | 0.06 | -0.13 | -0.17 | -0.06 | 0.07 | -0.05 | 0.09 | 0.04 | 0.12 | 0.01 | 0.05 |

## By year (frozen half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2020 | 0.54 | 1.31 | 0.65 |
| 2021 | 0.40 | -0.49 | -1.37 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.79 | 0.25 |
