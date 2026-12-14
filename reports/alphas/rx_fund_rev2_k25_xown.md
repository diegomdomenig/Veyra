# rx_fund_rev2_k25_xown

Fundamental kNN (k=25): 2-day peer-spread reversal residualised on own 2-day residual return.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.52 |
| IC t-stat (Newey-West, 10 lags) | 4.27 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.23 |
| Sharpe, gross, best half-life | 0.68 |
| **Sharpe, net of 5 bps/side** | **-0.83** |
| Sharpe, net, traded one session later | -1.03 |
| Sharpe, net of the cost model ($100M) | -1.56 |
| annual return, net of 5 bps | -1.54% |
| daily turnover | 20.3% |
| cost-model cost a year | 3.90% |
| long leg / short leg excess return a year | 0.88% / 0.36% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | 0.03 | -0.04 | -0.06 | 0.02 | -0.04 | 0.01 | -0.04 | -0.02 | 0.03 | -0.03 | 0.02 | 0.06 | -0.00 | 0.02 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.64 | 1.23 | -10.29% | 12.28% | 97.4% |
| 2 | -2.60 | 1.35 | -4.83% | 7.07% | 56.1% |
| 5 | -1.58 | 1.13 | -2.97% | 4.83% | 38.3% |
| 10 | -1.15 | 0.88 | -2.14% | 3.53% | 28.0% |
| 20 | -0.83 | 0.68 | -1.54% | 2.56% | 20.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.19 | 0.13 | 0.10 | 0.13 | 0.01 | -0.08 | 0.02 | 0.06 | 0.05 | -0.03 | -0.12 | -0.11 | -0.05 | 0.05 | 0.05 | 0.12 | 0.04 | -0.09 | -0.20 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.10 | 0.88 | -0.69 |
| 2013 | 0.73 | 2.35 | 0.43 |
| 2014 | 0.57 | 0.82 | -0.95 |
| 2015 | -0.16 | -0.96 | -2.53 |
| 2016 | 0.05 | 2.16 | 0.93 |
| 2017 | 0.82 | -0.15 | -1.70 |
| 2018 | 1.11 | 1.11 | -0.41 |
| 2019 | 0.79 | -0.58 | -1.96 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.43 | 0.53 |
