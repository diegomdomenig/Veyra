# dx_semibeta_spread__w32_rank

z(beta_N) - z(beta_M-): realised semibetas of 5-minute returns on SPY (to 15:30) over W sessions (Bollerslev, Patton & Quaedvlieg 2022) [W=32, rank].

Family D, catalogue idea M2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.81 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, best half-life | 0.27 |
| **Sharpe, net of 5 bps/side** | **-0.13** |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 6.5% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year | 0.17% / 0.50% |
| beta to the equal-weighted market | 0.09 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.48 | 0.39 | -0.11 | -0.02 | 0.01 | 0.03 | 0.07 | -0.15 | 0.01 | -0.12 | 0.01 | 0.10 | 0.15 | 0.08 | -0.05 | 0.32 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.33 | -0.96% | 1.60% | 12.7% |
| 2 | -0.13 | 0.27 | -0.35% | 0.82% | 6.5% |
| 5 | -0.13 | 0.19 | -0.36% | 0.62% | 4.9% |
| 10 | -0.14 | 0.14 | -0.38% | 0.50% | 4.0% |
| 20 | -0.14 | 0.10 | -0.39% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.32 | 0.29 | 0.28 | 0.26 | 0.22 | 0.22 | 0.19 | 0.17 | 0.17 | 0.17 | 0.15 | 0.12 | 0.14 | 0.14 | 0.14 | 0.15 | 0.11 | 0.10 | 0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.12 | -0.23 | -0.61 |
| 2013 | 0.52 | 0.93 | 0.42 |
| 2014 | -0.22 | -0.90 | -1.26 |
| 2015 | 0.70 | 0.85 | 0.49 |
| 2016 | 1.25 | 1.41 | 1.07 |
| 2017 | 0.51 | 0.33 | -0.07 |
| 2018 | -0.06 | -0.66 | -1.15 |
| 2019 | 0.21 | 0.27 | -0.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.46 | 0.52 |
