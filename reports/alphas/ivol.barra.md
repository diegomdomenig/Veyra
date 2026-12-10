# ivol.barra

Minus the 21-session volatility of industry-relative returns.

Family G, catalogue idea G1; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 1.86 |
| IC t-stat (Newey-West, 10 lags) | 4.91 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, best half-life | 0.77 |
| **Sharpe, net of 5 bps/side** | **0.05** |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 6.2% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year | 0.86% / 0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.09 | 0.02 | 0.01 | 0.02 | 0.08 | 0.02 | 0.13 | 0.06 | -0.02 | 0.03 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | 0.99 | -1.44% | 2.50% | 19.8% |
| 2 | -0.38 | 0.87 | -0.50% | 1.38% | 11.0% |
| 5 | -0.11 | 0.89 | -0.15% | 1.08% | 8.6% |
| 10 | 0.02 | 0.86 | 0.02% | 0.91% | 7.2% |
| 20 | 0.05 | 0.77 | 0.08% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.41 | 0.37 | 0.39 | 0.37 | 0.39 | 0.41 | 0.41 | 0.43 | 0.43 | 0.41 | 0.37 | 0.37 | 0.34 | 0.37 | 0.34 | 0.31 | 0.31 | 0.30 | 0.32 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.60 | 0.02 | -0.77 |
| 2013 | 0.47 | -1.49 | -2.35 |
| 2014 | 0.46 | -0.24 | -1.03 |
| 2015 | 0.95 | 3.58 | 2.92 |
| 2016 | 0.47 | 0.43 | -0.13 |
| 2017 | 0.64 | 1.57 | 0.78 |
| 2018 | 0.01 | 1.82 | 1.05 |
| 2019 | 0.16 | -0.06 | -0.76 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.55 | 0.46 |
