# dx_stake_switch_exit

+1 for 126 sessions after a 13G -> 13D switch, -1 for 42 sessions after a 13D holder drops below 5% [h=126, rank].

Family D, catalogue idea O14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.59 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0111 / -1.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.28 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, best half-life | 1.01 |
| **Sharpe, net of 5 bps/side** | **0.80** |
| Sharpe, net, traded one session later | 0.71 |
| Sharpe, net of the cost model ($100M) | 0.65 |
| annual return, net of 5 bps | 3.47% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year | 0.06% / 4.16% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | 0.00 | -0.03 | 0.02 | 0.03 | -0.10 | 0.02 | -0.03 | -0.04 | 0.02 | -0.04 | 0.02 | 0.01 | 0.08 | 0.03 | 0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.56 | 0.88 | 2.62% | 1.24% | 9.8% |
| 2 | 0.66 | 0.91 | 3.08% | 0.89% | 7.1% |
| 5 | 0.76 | 0.98 | 3.46% | 0.76% | 6.0% |
| 10 | 0.80 | 1.01 | 3.47% | 0.66% | 5.3% |
| 20 | 0.79 | 0.99 | 3.21% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.29 | 0.33 | 0.37 | 0.35 | 0.39 | 0.35 | 0.42 | 0.38 | 0.39 | 0.39 | 0.48 | 0.47 | 0.40 | 0.30 | 0.29 | 0.26 | 0.27 | 0.31 | 0.37 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.46 | 1.79 | 1.56 |
| 2013 | 0.06 | 0.33 | 0.13 |
| 2014 | 0.83 | 0.61 | 0.42 |
| 2015 | 1.73 | 0.50 | 0.35 |
| 2016 | -0.60 | 0.32 | 0.09 |
| 2017 | 0.60 | 1.19 | 0.92 |
| 2018 | -0.40 | 2.95 | 2.70 |
| 2019 | -0.10 | 0.99 | 0.79 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.31 | 0.34 |
