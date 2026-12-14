# ix_ofi_1

Tick-rule order-flow imbalance of the session (signed / total continuous volume).

Family J, catalogue idea J10,J16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.38 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, best half-life | 0.24 |
| **Sharpe, net of 5 bps/side** | **-1.87** |
| Sharpe, net, traded one session later | -1.84 |
| Sharpe, net of the cost model ($100M) | -2.63 |
| annual return, net of 5 bps | -2.39% |
| daily turnover | 19.5% |
| cost-model cost a year | 3.44% |
| long leg / short leg excess return a year | 0.27% / -0.00% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.04 | -0.03 | 0.03 | 0.05 | -0.09 | 0.13 | 0.13 | 0.16 | 0.04 | -0.04 | -0.10 | -0.06 | -0.08 | 0.06 | 0.10 | -2.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -13.60 | 0.28 | -15.31% | 15.38% | 122.0% |
| 2 | -6.80 | 0.19 | -8.04% | 8.02% | 63.6% |
| 5 | -4.36 | 0.10 | -5.22% | 5.08% | 40.3% |
| 10 | -2.97 | 0.12 | -3.63% | 3.52% | 28.0% |
| 20 | -1.87 | 0.24 | -2.39% | 2.45% | 19.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.11 | -0.08 | 0.11 | 0.05 | 0.01 | -0.07 | -0.07 | -0.02 | 0.03 | 0.06 | -0.05 | 0.06 | 0.07 | 0.08 | -0.02 | -0.08 | -0.05 | 0.05 | -0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.02 | -0.26 | -2.65 |
| 2013 | -0.02 | 0.68 | -1.82 |
| 2014 | 0.04 | 1.09 | -1.40 |
| 2015 | -0.06 | 0.02 | -1.87 |
| 2016 | -0.00 | -0.12 | -1.91 |
| 2017 | -0.10 | 0.02 | -2.19 |
| 2018 | 0.05 | -0.20 | -2.14 |
| 2019 | 0.33 | 0.92 | -1.02 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.06 | 0.16 |
