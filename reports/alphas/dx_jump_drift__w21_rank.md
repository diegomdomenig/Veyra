# dx_jump_drift__w21_rank

Sum of signed jump returns (5-minute to 15:30 and overnight) over W sessions, over 63-session volatility [W=21, rank].

Family D, catalogue idea M7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.13 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, best half-life | -0.17 |
| **Sharpe, net of 5 bps/side** | **-0.92** |
| Sharpe, net, traded one session later | -0.92 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | -1.25% |
| daily turnover | 6.1% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year | -0.18% / -0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.13 | 0.07 | 0.04 | 0.02 | -0.02 | 0.29 | 0.05 | 0.12 | 0.08 | -0.17 | -0.11 | -0.18 | -0.08 | 0.07 | 0.15 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.60 | -0.35 | -3.10% | 2.44% | 19.4% |
| 2 | -1.92 | -0.49 | -2.33% | 1.48% | 11.8% |
| 5 | -1.57 | -0.42 | -1.95% | 1.18% | 9.3% |
| 10 | -1.25 | -0.30 | -1.59% | 0.96% | 7.6% |
| 20 | -0.92 | -0.17 | -1.25% | 0.76% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.00 | 0.02 | 0.03 | 0.01 | 0.02 | 0.02 | 0.07 | 0.03 | 0.01 | 0.06 | 0.06 | 0.08 | 0.07 | 0.06 | 0.05 | 0.09 | 0.11 | 0.05 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.00 | 0.06 | -0.69 |
| 2013 | 0.11 | -0.32 | -1.11 |
| 2014 | -0.17 | 0.49 | -0.32 |
| 2015 | 0.38 | 0.15 | -0.54 |
| 2016 | -0.35 | -2.46 | -3.14 |
| 2017 | 0.03 | 0.69 | -0.14 |
| 2018 | -0.02 | 0.82 | 0.14 |
| 2019 | -0.07 | -0.61 | -1.45 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | -0.13 | -0.10 |
