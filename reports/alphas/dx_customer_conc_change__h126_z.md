# dx_customer_conc_change__h126_z

Major-customer change: change in the largest 10%-customer share (10-K text) against the previous fiscal year, held h sessions after the 10-K [h=126, z].

Family D, catalogue idea SG3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0075 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 2.13 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, best half-life | 0.39 |
| **Sharpe, net of 5 bps/side** | **0.18** |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | 1.37% |
| daily turnover | 10.1% |
| cost-model cost a year | 6.06% |
| long leg / short leg excess return a year | 3.43% / -0.56% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 5% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | 0.01 | 0.01 | 0.04 | 0.03 | 0.03 | 0.04 | 0.02 | -0.04 | -0.03 | 0.00 | -0.04 | -0.04 | -0.03 | 0.01 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.18 | 0.39 | 1.37% | 1.28% | 10.1% |
| 2 | -0.12 | 0.06 | -0.47% | 0.45% | 3.6% |
| 5 | -0.09 | 0.07 | -0.37% | 0.41% | 3.2% |
| 10 | -0.08 | 0.08 | -0.32% | 0.38% | 3.0% |
| 20 | -0.15 | 0.00 | -0.60% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.75 | 0.60 | 0.64 | 0.58 | 0.59 | 0.63 | 0.58 | 0.61 | 0.56 | 0.49 | 0.51 | 0.51 | 0.59 | 0.53 | 0.50 | 0.48 | 0.43 | 0.37 | 0.42 | 0.52 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.39 | 0.47 | 0.29 |
| 2013 | -0.76 | -2.05 | -2.27 |
| 2014 | 0.45 | -0.44 | -0.65 |
| 2015 | 1.38 | 2.81 | 2.62 |
| 2016 | 0.75 | 0.12 | -0.06 |
| 2017 | 1.74 | 1.13 | 0.89 |
| 2018 | 2.64 | 2.30 | 2.07 |
| 2019 | -0.67 | -1.13 | -1.33 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
