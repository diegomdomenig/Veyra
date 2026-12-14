# dx_new_exec_first_buy__h120_z

A new chief's first purchase: +1 for h sessions after the first open-market purchase by a CEO/CFO-titled officer within 183 days of their Form 3 [h=120, z].

Family D, catalogue idea IN12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 0.90 |
| IC t-stat (Newey-West, 10 lags) | 0.21 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, best half-life | 0.11 |
| **Sharpe, net of 5 bps/side** | **-0.03** |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | -0.00% |
| daily turnover | 0.1% |
| cost-model cost a year | 0.04% |
| long leg / short leg excess return a year | 0.03% / -0.02% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 0% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.02 | -0.03 | -0.01 | 0.00 | 0.01 | -0.00 | -0.02 | -0.01 | 0.01 | 0.01 | 0.00 | 0.01 | -0.01 | -0.02 | 0.00 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.11 | -0.00% | 0.01% | 0.1% |
| 2 | -0.50 | -0.42 | -1.14% | 0.10% | 0.8% |
| 5 | -0.50 | -0.42 | -1.14% | 0.10% | 0.8% |
| 10 | -0.50 | -0.42 | -1.14% | 0.10% | 0.8% |
| 20 | -0.50 | -0.42 | -1.14% | 0.10% | 0.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 1.50 | 1.94 | -1.57 | -0.64 | -3.12 | 1.00 | 3.81 | 0.37 | -6.63 | -8.91 | -11.71 | -15.55 | -12.64 | -10.25 | -8.64 | -8.55 | -7.30 | -3.52 | -2.57 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | nan | n/a | n/a |
| 2015 | nan | n/a | n/a |
| 2016 | nan | n/a | n/a |
| 2017 | 0.41 | 0.30 | -0.08 |
| 2018 | nan | n/a | n/a |
| 2019 | nan | n/a | n/a |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.99 | -1.17 | 2.13 |
