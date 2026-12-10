# ivol.plain

Minus the 21-session volatility of industry-relative returns.

Family G, catalogue idea G1; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0091 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 3.79 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, best half-life | 0.16 |
| **Sharpe, net of 5 bps/side** | **0.02** |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.53% |
| long leg / short leg excess return a year | 1.01% / -0.29% |
| beta to the equal-weighted market | -0.20 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.66 | -0.85 | -0.64 | 0.25 | -0.11 | 0.14 | 0.25 | 0.05 | 0.26 | 0.08 | 0.91 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.25 | -1.08% | 1.73% | 13.7% |
| 2 | -0.14 | 0.19 | -0.52% | 0.99% | 7.8% |
| 5 | -0.06 | 0.19 | -0.23% | 0.74% | 5.8% |
| 10 | -0.01 | 0.18 | -0.04% | 0.56% | 4.4% |
| 20 | 0.02 | 0.16 | 0.08% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.91 | 0.85 | 0.81 | 0.80 | 0.79 | 0.81 | 0.83 | 0.84 | 0.84 | 0.83 | 0.83 | 0.80 | 0.80 | 0.78 | 0.81 | 0.79 | 0.76 | 0.77 | 0.77 | 0.77 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.41 | -0.52 | -0.66 |
| 2013 | 1.02 | -1.15 | -1.34 |
| 2014 | 1.21 | 0.54 | 0.40 |
| 2015 | 1.83 | 1.59 | 1.46 |
| 2016 | 0.41 | -0.26 | -0.37 |
| 2017 | 0.94 | 0.27 | 0.09 |
| 2018 | 0.14 | 0.63 | 0.48 |
| 2019 | 0.30 | -0.15 | -0.30 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.01 | 0.95 | 0.73 |
