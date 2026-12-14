# dx_jump_drift

Sum of signed jump returns (5-minute to 15:30 and overnight) over W sessions, over 63-session volatility [W=63, rank].

Family D, catalogue idea M7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.18 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, best half-life | -0.21 |
| **Sharpe, net of 5 bps/side** | **-0.67** |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -1.00% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | -0.06% / -0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.10 | 0.12 | 0.04 | 0.03 | -0.00 | 0.51 | 0.00 | 0.17 | 0.12 | -0.20 | -0.13 | -0.22 | -0.11 | 0.10 | 0.33 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.18 | -0.11 | -1.57% | 1.17% | 9.3% |
| 2 | -0.95 | -0.24 | -1.29% | 0.71% | 5.6% |
| 5 | -0.89 | -0.30 | -1.23% | 0.57% | 4.5% |
| 10 | -0.81 | -0.29 | -1.17% | 0.49% | 3.9% |
| 20 | -0.67 | -0.21 | -1.00% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.00 | 0.01 | 0.01 | 0.00 | 0.01 | 0.01 | 0.02 | 0.01 | 0.02 | 0.03 | 0.00 | 0.01 | 0.00 | 0.01 | 0.00 | 0.02 | 0.03 | 0.02 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.11 | -0.42 | -0.86 |
| 2013 | 0.03 | -0.07 | -0.58 |
| 2014 | -0.16 | 0.21 | -0.29 |
| 2015 | 0.70 | -0.05 | -0.57 |
| 2016 | -0.23 | -2.37 | -2.83 |
| 2017 | 0.12 | 0.76 | 0.32 |
| 2018 | -0.03 | 1.18 | 0.80 |
| 2019 | -0.40 | -1.05 | -1.49 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.15 | -0.00 |
