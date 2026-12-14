# dx_stake_switch_exit__h63_z

+1 for 63 sessions after a 13G -> 13D switch, -1 for 21 sessions after a 13D holder drops below 5% [h=63, z].

Family D, catalogue idea O14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.45 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0274 / -1.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, best half-life | 0.65 |
| **Sharpe, net of 5 bps/side** | **0.44** |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 1.97% |
| daily turnover | 5.8% |
| cost-model cost a year | 1.49% |
| long leg / short leg excess return a year | -0.69% / 3.48% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.01 | -0.01 | -0.03 | 0.03 | 0.02 | -0.09 | 0.04 | -0.03 | -0.03 | 0.02 | -0.03 | 0.02 | 0.02 | 0.08 | 0.03 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.37 | 0.05% | 2.03% | 16.1% |
| 2 | 0.03 | 0.30 | 0.20% | 1.41% | 11.2% |
| 5 | 0.13 | 0.38 | 0.74% | 1.13% | 8.9% |
| 10 | 0.28 | 0.51 | 1.41% | 0.92% | 7.3% |
| 20 | 0.44 | 0.65 | 1.97% | 0.73% | 5.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.28 | 0.35 | 0.29 | 0.28 | 0.27 | 0.16 | 0.30 | 0.24 | 0.13 | 0.19 | 0.27 | 0.29 | 0.24 | 0.11 | 0.12 | -0.02 | -0.05 | -0.06 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.24 | 1.83 | 1.56 |
| 2013 | -0.13 | -0.11 | -0.30 |
| 2014 | 0.89 | 0.23 | 0.04 |
| 2015 | 1.39 | -0.36 | -0.54 |
| 2016 | -0.07 | 0.57 | 0.33 |
| 2017 | 0.38 | 0.76 | 0.47 |
| 2018 | -1.24 | 2.08 | 1.83 |
| 2019 | 0.11 | 0.97 | 0.76 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.42 | 0.20 |
