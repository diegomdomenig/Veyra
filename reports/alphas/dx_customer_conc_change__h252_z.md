# dx_customer_conc_change__h252_z

Major-customer change: change in the largest 10%-customer share (10-K text) against the previous fiscal year, held h sessions after the 10-K [h=252, z].

Family D, catalogue idea SG3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.19 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, best half-life | 0.07 |
| **Sharpe, net of 5 bps/side** | **-0.08** |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.57% |
| long leg / short leg excess return a year | -2.10% / 2.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 10% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.00 | -0.03 | -0.05 | 0.01 | 0.06 | 0.01 | 0.01 | 0.03 | -0.03 | 0.04 | -0.01 | 0.02 | -0.02 | -0.06 | 0.01 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.07 | -0.42% | 0.55% | 4.4% |
| 2 | -0.16 | -0.00 | -0.67% | 0.40% | 3.2% |
| 5 | -0.09 | 0.06 | -0.39% | 0.38% | 3.0% |
| 10 | -0.08 | 0.06 | -0.36% | 0.37% | 2.9% |
| 20 | -0.13 | 0.01 | -0.57% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | -0.00 | 0.02 | -0.00 | 0.01 | 0.02 | 0.01 | 0.01 | -0.04 | -0.01 | -0.03 | -0.00 | 0.02 | -0.04 | -0.04 | -0.07 | -0.07 | -0.08 | -0.10 | -0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.19 | -0.01 | -0.15 |
| 2013 | -0.65 | -0.77 | -0.92 |
| 2014 | -0.73 | -1.65 | -1.82 |
| 2015 | 0.89 | 2.18 | 2.03 |
| 2016 | 0.15 | -0.14 | -0.29 |
| 2017 | 0.61 | 0.42 | 0.25 |
| 2018 | 0.29 | 0.50 | 0.34 |
| 2019 | -0.06 | -0.17 | -0.29 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
