# dx_stake_switch_exit__h63_z

+1 for 63 sessions after a 13G -> 13D switch, -1 for 21 sessions after a 13D holder drops below 5% [h=63, z].

Family D, catalogue idea O14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.11 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.46 |
| Sharpe, gross, best half-life | 0.80 |
| **Sharpe, net of 5 bps/side** | **0.61** |
| Sharpe, net, traded one session later | 0.60 |
| Sharpe, net of the cost model ($100M) | 0.51 |
| annual return, net of 5 bps | 2.07% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year | 0.12% / 2.64% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 7% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | -0.03 | 0.00 | 0.08 | 0.01 | 0.09 | 0.05 | 0.02 | -0.06 | 0.02 | -0.10 | -0.05 | -0.08 | 0.07 | 0.04 | 0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | -0.46 | -0.76% | 0.33% | 2.6% |
| 2 | 0.44 | 0.64 | 1.67% | 0.49% | 3.9% |
| 5 | 0.58 | 0.77 | 2.05% | 0.44% | 3.5% |
| 10 | 0.61 | 0.80 | 2.07% | 0.41% | 3.3% |
| 20 | 0.59 | 0.78 | 1.95% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.34 | -0.12 | 0.01 | -0.24 | -0.15 | -0.76 | -0.28 | -0.86 | -0.52 | -0.61 | -1.20 | -0.96 | -0.35 | -0.41 | -0.79 | -0.48 | -0.12 | -0.63 | -0.37 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | 0.60 | 0.47 |
| 2013 | 0.76 | -0.34 | -0.57 |
| 2014 | -11.03 | 1.94 | 1.75 |
| 2015 | 1.21 | 0.61 | 0.44 |
| 2016 | 0.78 | -0.05 | -0.30 |
| 2017 | 0.48 | 0.67 | 0.46 |
| 2018 | -0.16 | 0.53 | 0.31 |
| 2019 | -0.34 | 2.20 | 2.00 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.67 | 0.19 | 0.29 |
