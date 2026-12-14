# dx_fund_accel__h40_z

Earnings acceleration: [(NI_q - NI_q-4) - (NI_q-1 - NI_q-5)] / market cap when the quarter's net income becomes available, held h sessions [h=40, z].

Family D, catalogue idea EA5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.29 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, best half-life | 0.11 |
| **Sharpe, net of 5 bps/side** | **-0.35** |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.68% |
| daily turnover | 5.0% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year | -0.09% / 0.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | -0.01 | -0.00 | -0.02 | 0.03 | 0.15 | 0.03 | 0.06 | -0.01 | -0.07 | -0.15 | -0.04 | -0.10 | 0.02 | 0.05 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.57 | -1.03% | 1.98% | 15.7% |
| 2 | -0.51 | 0.27 | -1.02% | 1.31% | 10.4% |
| 5 | -0.44 | 0.20 | -0.85% | 0.98% | 7.8% |
| 10 | -0.38 | 0.15 | -0.72% | 0.77% | 6.1% |
| 20 | -0.35 | 0.11 | -0.68% | 0.64% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.12 | 0.08 | 0.11 | 0.09 | 0.08 | 0.11 | 0.14 | 0.11 | 0.07 | 0.03 | 0.08 | 0.04 | -0.00 | -0.01 | -0.06 | -0.04 | 0.03 | -0.01 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.25 | 0.06 | -0.41 |
| 2013 | 0.77 | -1.31 | -1.83 |
| 2014 | -0.24 | 0.58 | 0.11 |
| 2015 | 0.35 | 1.11 | 0.73 |
| 2016 | 0.38 | -0.18 | -0.58 |
| 2017 | 0.08 | 0.82 | 0.37 |
| 2018 | -0.08 | -1.16 | -1.71 |
| 2019 | 0.12 | 0.35 | -0.08 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.09 | 0.31 |
