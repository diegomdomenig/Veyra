# rx_supply_cust_1d

Supply chain from filing text (sc): customers' industry-relative return today -> supplier tomorrow (1-day upstream propagation).

Family B, catalogue idea B6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.28 |
| IC t-stat (Newey-West, 10 lags) | 3.70 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, best half-life | 0.16 |
| **Sharpe, net of 5 bps/side** | **-1.74** |
| Sharpe, net, traded one session later | -1.78 |
| Sharpe, net of the cost model ($100M) | -2.74 |
| annual return, net of 5 bps | -2.85% |
| daily turnover | 22.6% |
| cost-model cost a year | 4.51% |
| long leg / short leg excess return a year | 0.08% / 0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 45% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.07 | 0.01 | 0.01 | -0.00 | -0.01 | 0.21 | 0.08 | 0.06 | -0.01 | -0.09 | -0.10 | -0.05 | -0.04 | 0.08 | 0.06 | -1.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.87 | 0.92 | -15.55% | 16.90% | 134.2% |
| 2 | -5.03 | 0.19 | -7.65% | 7.70% | 61.1% |
| 5 | -3.54 | 0.07 | -5.45% | 5.30% | 42.1% |
| 10 | -2.56 | 0.07 | -4.01% | 3.87% | 30.7% |
| 20 | -1.74 | 0.16 | -2.85% | 2.85% | 22.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | -0.14 | -0.01 | -0.09 | 0.01 | -0.15 | -0.03 | -0.07 | -0.03 | 0.07 | 0.10 | 0.02 | 0.01 | 0.05 | -0.07 | 0.06 | 0.10 | -0.03 | 0.02 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.30 | 0.06 | -2.10 |
| 2013 | 0.77 | -0.17 | -2.43 |
| 2014 | 0.41 | -0.00 | -2.05 |
| 2015 | 0.00 | 1.04 | -0.77 |
| 2016 | 0.18 | 1.11 | -0.66 |
| 2017 | 0.19 | -0.93 | -2.87 |
| 2018 | 0.52 | -0.70 | -2.32 |
| 2019 | 0.70 | 0.62 | -1.04 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.55 | 0.08 |
