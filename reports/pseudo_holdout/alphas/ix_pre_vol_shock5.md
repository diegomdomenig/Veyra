# ix_pre_vol_shock5

**Pseudo-holdout run** (one frozen run): the half-life is the in-sample one (h = 20), not chosen on this window; the in-sample tear sheet is [reports/alphas/ix_pre_vol_shock5.md](../../alphas/ix_pre_vol_shock5.md).

Minus log of 5-session pre-market (04:00-09:30) volume over its previous 63-session mean.

Family J, catalogue idea J16; neutralisation: industry+style; window ph (2020-01-02 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 1.97 |
| IC t-stat (Newey-West, 10 lags) | 2.96 |
| years with positive IC | 100% |
| smoothing half-life, frozen from in-sample (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.32 |
| Sharpe, gross, frozen half-life | -0.01 |
| **Sharpe, net of 5 bps/side** | **-0.51** |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -1.19% |
| daily turnover | 7.3% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year | 0.44% / -0.45% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the frozen half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.23 | 0.02 | 0.11 | -0.02 | -0.08 | 0.37 | 0.12 | 0.26 | -0.15 | -0.39 | -0.27 | -0.23 | -0.09 | 0.21 | 0.37 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.74 | -0.32 | -6.28% | 5.31% | 42.2% |
| 20 | -0.51 | -0.01 | -1.19% | 0.92% | 7.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.60 | 0.64 | 0.50 | 0.50 | 0.52 | 0.44 | 0.43 | 0.39 | 0.30 | 0.22 | 0.27 | 0.27 | 0.29 | 0.24 | 0.26 | 0.39 | 0.44 | 0.48 | 0.56 |

## By year (frozen half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2020 | 0.80 | 0.30 | -0.13 |
| 2021 | 0.24 | -0.51 | -1.16 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.38 | 0.93 |
