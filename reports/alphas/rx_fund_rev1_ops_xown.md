# rx_fund_rev1_ops_xown

Operating-profile kNN (k=10): 1-day peer-spread reversal residualised on own 1-day residual return (the peer part only).

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.00 |
| IC t-stat (Newey-West, 10 lags) | 2.65 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.21 |
| Sharpe, gross, best half-life | 0.94 |
| **Sharpe, net of 5 bps/side** | **-1.54** |
| Sharpe, net, traded one session later | -1.83 |
| Sharpe, net of the cost model ($100M) | -2.80 |
| annual return, net of 5 bps | -2.37% |
| daily turnover | 28.3% |
| cost-model cost a year | 5.53% |
| long leg / short leg excess return a year | 1.34% / 0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 83% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.02 | 0.02 | -0.04 | -0.01 | 0.02 | 0.02 | 0.08 | 0.01 | -0.02 | 0.01 | -0.09 | 0.04 | -0.09 | 0.02 | 0.02 | -1.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.42 | 1.21 | -15.46% | 17.01% | 135.0% |
| 2 | -5.19 | 1.33 | -8.10% | 9.92% | 78.7% |
| 5 | -3.22 | 1.24 | -5.06% | 6.76% | 53.7% |
| 10 | -2.25 | 1.09 | -3.49% | 4.93% | 39.1% |
| 20 | -1.54 | 0.94 | -2.37% | 3.56% | 28.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.13 | -0.01 | 0.06 | 0.07 | 0.03 | 0.18 | -0.01 | 0.14 | 0.04 | -0.05 | -0.01 | 0.03 | 0.03 | -0.05 | -0.00 | 0.13 | 0.04 | 0.04 | -0.24 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.05 | -0.24 | -2.98 |
| 2013 | 0.38 | 0.92 | -1.97 |
| 2014 | 0.51 | 2.96 | 0.18 |
| 2015 | 0.28 | -0.40 | -3.09 |
| 2016 | -0.17 | 1.61 | -0.55 |
| 2017 | 0.11 | 1.74 | -0.62 |
| 2018 | 0.53 | 1.50 | -0.77 |
| 2019 | 0.46 | -0.43 | -2.67 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.15 | 0.44 |
