# dx_customer_conc_change

Major-customer change: change in the largest 10%-customer share (10-K text) against the previous fiscal year, held h sessions after the 10-K [h=126, rank].

Family D, catalogue idea SG3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 1.75 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, best half-life | 0.71 |
| **Sharpe, net of 5 bps/side** | **0.50** |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 3.32% |
| daily turnover | 9.1% |
| cost-model cost a year | 4.87% |
| long leg / short leg excess return a year | 4.97% / -0.30% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 5% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.05 | -0.01 | -0.00 | 0.01 | 0.00 | 0.02 | 0.04 | -0.00 | -0.02 | -0.03 | 0.01 | 0.00 | -0.03 | -0.03 | 0.01 | 0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.50 | 0.71 | 3.32% | 1.15% | 9.1% |
| 2 | 0.21 | 0.40 | 0.70% | 0.41% | 3.2% |
| 5 | 0.28 | 0.46 | 0.92% | 0.37% | 3.0% |
| 10 | 0.29 | 0.47 | 0.96% | 0.35% | 2.8% |
| 20 | 0.19 | 0.36 | 0.62% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | 0.51 | 0.56 | 0.54 | 0.61 | 0.67 | 0.62 | 0.58 | 0.57 | 0.53 | 0.49 | 0.53 | 0.56 | 0.58 | 0.58 | 0.46 | 0.44 | 0.39 | 0.42 | 0.45 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.07 | 0.75 | 0.53 |
| 2013 | -0.85 | -0.59 | -0.85 |
| 2014 | 0.09 | -0.43 | -0.63 |
| 2015 | 1.43 | 3.01 | 2.82 |
| 2016 | 0.32 | 0.71 | 0.51 |
| 2017 | 1.52 | 0.08 | -0.13 |
| 2018 | 2.24 | 2.35 | 2.14 |
| 2019 | 0.02 | -0.75 | -0.98 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
