# ix_rev_pre_cut

Minus the 15:00-15:30 return (12:00-12:30 on early closes), 5-minute bars.

Family J, catalogue idea J16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 3.38 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.15 |
| Sharpe, gross, best half-life | 0.43 |
| **Sharpe, net of 5 bps/side** | **-1.71** |
| Sharpe, net, traded one session later | -2.16 |
| Sharpe, net of the cost model ($100M) | -2.99 |
| annual return, net of 5 bps | -2.95% |
| daily turnover | 27.3% |
| cost-model cost a year | 5.64% |
| long leg / short leg excess return a year | 0.09% / 0.66% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.02 | 0.05 | -0.04 | -0.04 | 0.09 | -0.11 | -0.11 | -0.05 | -0.05 | 0.06 | 0.04 | -0.07 | 0.03 | 0.01 | 0.05 | -1.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.94 | 1.15 | -15.18% | 16.88% | 134.0% |
| 2 | -4.94 | 0.87 | -8.53% | 9.78% | 77.6% |
| 5 | -3.34 | 0.71 | -5.64% | 6.59% | 52.3% |
| 10 | -2.43 | 0.56 | -4.08% | 4.76% | 37.8% |
| 20 | -1.71 | 0.43 | -2.95% | 3.44% | 27.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.08 | -0.01 | 0.03 | -0.12 | 0.11 | 0.07 | -0.00 | 0.01 | -0.09 | -0.10 | 0.05 | -0.06 | 0.08 | -0.03 | -0.03 | -0.22 | 0.01 | -0.02 | -0.21 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.18 | 1.39 | -1.13 |
| 2013 | 0.15 | 1.51 | -1.14 |
| 2014 | 0.48 | -1.75 | -3.95 |
| 2015 | 0.44 | 1.70 | -0.25 |
| 2016 | 0.24 | -1.27 | -3.13 |
| 2017 | 0.89 | 1.06 | -1.18 |
| 2018 | 0.56 | 1.58 | -0.47 |
| 2019 | 0.32 | -0.44 | -2.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.24 | 0.61 |
