# dx_stake_switch_exit__h252_rank

+1 for 252 sessions after a 13G -> 13D switch, -1 for 84 sessions after a 13D holder drops below 5% [h=252, rank].

Family D, catalogue idea O14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 2.30 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, best half-life | 0.89 |
| **Sharpe, net of 5 bps/side** | **0.69** |
| Sharpe, net, traded one session later | 0.63 |
| Sharpe, net of the cost model ($100M) | 0.56 |
| annual return, net of 5 bps | 2.46% |
| daily turnover | 4.0% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year | -0.40% / 3.50% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.00 | -0.00 | -0.03 | -0.00 | 0.04 | -0.08 | 0.05 | -0.10 | -0.04 | 0.02 | 0.00 | 0.01 | 0.05 | 0.05 | 0.03 | 0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.57 | 0.86 | 2.13% | 0.79% | 6.3% |
| 2 | 0.62 | 0.85 | 2.29% | 0.61% | 4.9% |
| 5 | 0.67 | 0.89 | 2.45% | 0.55% | 4.3% |
| 10 | 0.69 | 0.89 | 2.46% | 0.50% | 4.0% |
| 20 | 0.65 | 0.85 | 2.25% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.44 | 0.44 | 0.46 | 0.45 | 0.46 | 0.44 | 0.44 | 0.45 | 0.42 | 0.44 | 0.50 | 0.53 | 0.52 | 0.43 | 0.43 | 0.39 | 0.38 | 0.41 | 0.40 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.37 | 0.86 | 0.63 |
| 2013 | 0.63 | 0.29 | 0.09 |
| 2014 | 0.73 | 0.38 | 0.16 |
| 2015 | 1.51 | 1.31 | 1.14 |
| 2016 | -0.13 | 1.01 | 0.82 |
| 2017 | 0.44 | 0.09 | -0.18 |
| 2018 | -0.13 | 1.64 | 1.41 |
| 2019 | 0.08 | 1.38 | 1.17 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.44 | 0.46 |
