# dx_stake_switch_exit__h126_z

+1 for 126 sessions after a 13G -> 13D switch, -1 for 42 sessions after a 13D holder drops below 5% [h=126, z].

Family D, catalogue idea O14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.59 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0110 / -1.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.29 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, best half-life | 1.01 |
| **Sharpe, net of 5 bps/side** | **0.80** |
| Sharpe, net, traded one session later | 0.71 |
| Sharpe, net of the cost model ($100M) | 0.66 |
| annual return, net of 5 bps | 3.49% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year | 0.08% / 4.15% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | 0.00 | -0.03 | 0.02 | 0.04 | -0.10 | 0.02 | -0.03 | -0.04 | 0.02 | -0.04 | 0.02 | 0.01 | 0.08 | 0.03 | 0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.56 | 0.88 | 2.62% | 1.24% | 9.9% |
| 2 | 0.67 | 0.91 | 3.10% | 0.89% | 7.1% |
| 5 | 0.77 | 0.99 | 3.48% | 0.76% | 6.0% |
| 10 | 0.80 | 1.01 | 3.49% | 0.66% | 5.3% |
| 20 | 0.80 | 1.00 | 3.23% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.28 | 0.32 | 0.36 | 0.34 | 0.38 | 0.34 | 0.41 | 0.37 | 0.38 | 0.38 | 0.47 | 0.46 | 0.39 | 0.29 | 0.28 | 0.25 | 0.26 | 0.30 | 0.36 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.46 | 1.79 | 1.55 |
| 2013 | 0.04 | 0.33 | 0.12 |
| 2014 | 0.83 | 0.63 | 0.44 |
| 2015 | 1.71 | 0.50 | 0.34 |
| 2016 | -0.58 | 0.34 | 0.11 |
| 2017 | 0.59 | 1.19 | 0.92 |
| 2018 | -0.40 | 2.96 | 2.71 |
| 2019 | -0.08 | 1.00 | 0.80 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.31 | 0.35 |
