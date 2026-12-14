# dx_semibeta_spread__w126_z

z(beta_N) - z(beta_M-): realised semibetas of 5-minute returns on SPY (to 15:30) over W sessions (Bollerslev, Patton & Quaedvlieg 2022) [W=126, z].

Family D, catalogue idea M2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.16 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, best half-life | 0.06 |
| **Sharpe, net of 5 bps/side** | **-0.14** |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.54% |
| long leg / short leg excess return a year | -0.04% / 0.17% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.21 | -0.28 | 0.04 | -0.01 | 0.09 | 0.06 | -0.05 | 0.05 | -0.08 | 0.06 | 0.08 | 0.22 | 0.04 | -0.06 | 0.27 | -0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.09 | -0.78% | 0.80% | 6.3% |
| 2 | -0.18 | 0.06 | -0.54% | 0.47% | 3.8% |
| 5 | -0.18 | 0.04 | -0.52% | 0.40% | 3.1% |
| 10 | -0.17 | 0.04 | -0.49% | 0.36% | 2.8% |
| 20 | -0.14 | 0.06 | -0.40% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.18 | 0.19 | 0.18 | 0.18 | 0.17 | 0.17 | 0.15 | 0.14 | 0.14 | 0.14 | 0.14 | 0.13 | 0.12 | 0.13 | 0.14 | 0.15 | 0.15 | 0.15 | 0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.09 | 0.23 | -0.00 |
| 2013 | 0.32 | -0.29 | -0.50 |
| 2014 | 0.31 | 0.94 | 0.72 |
| 2015 | 0.68 | 0.80 | 0.64 |
| 2016 | 0.62 | 0.23 | 0.05 |
| 2017 | 0.22 | -0.69 | -0.91 |
| 2018 | -0.26 | -0.39 | -0.64 |
| 2019 | -0.17 | -0.62 | -0.80 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.14 | 0.51 |
