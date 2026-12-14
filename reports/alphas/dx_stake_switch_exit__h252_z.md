# dx_stake_switch_exit__h252_z

+1 for 252 sessions after a 13G -> 13D switch, -1 for 84 sessions after a 13D holder drops below 5% [h=252, z].

Family D, catalogue idea O14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 2.26 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0012 / -0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.42 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, best half-life | 0.91 |
| **Sharpe, net of 5 bps/side** | **0.70** |
| Sharpe, net, traded one session later | 0.64 |
| Sharpe, net of the cost model ($100M) | 0.57 |
| annual return, net of 5 bps | 2.48% |
| daily turnover | 4.0% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year | -0.38% / 3.49% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.00 | -0.00 | -0.03 | -0.00 | 0.04 | -0.08 | 0.05 | -0.10 | -0.04 | 0.02 | 0.00 | 0.01 | 0.04 | 0.05 | 0.03 | 0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.58 | 0.87 | 2.15% | 0.80% | 6.3% |
| 2 | 0.63 | 0.86 | 2.32% | 0.61% | 4.9% |
| 5 | 0.68 | 0.90 | 2.48% | 0.55% | 4.3% |
| 10 | 0.70 | 0.91 | 2.48% | 0.50% | 4.0% |
| 20 | 0.66 | 0.86 | 2.27% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.43 | 0.43 | 0.44 | 0.44 | 0.45 | 0.43 | 0.42 | 0.44 | 0.41 | 0.42 | 0.48 | 0.52 | 0.51 | 0.41 | 0.42 | 0.38 | 0.37 | 0.40 | 0.39 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.37 | 0.85 | 0.62 |
| 2013 | 0.60 | 0.30 | 0.09 |
| 2014 | 0.71 | 0.41 | 0.19 |
| 2015 | 1.49 | 1.32 | 1.15 |
| 2016 | -0.16 | 1.03 | 0.83 |
| 2017 | 0.44 | 0.10 | -0.17 |
| 2018 | -0.12 | 1.63 | 1.41 |
| 2019 | 0.09 | 1.41 | 1.20 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.43 | 0.45 |
