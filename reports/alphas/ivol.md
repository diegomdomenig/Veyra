# ivol

Minus the 21-session volatility of industry-relative returns.

Family G, catalogue idea G1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 2.02 |
| IC t-stat (Newey-West, 10 lags) | 5.57 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, best half-life | 0.62 |
| **Sharpe, net of 5 bps/side** | **0.06** |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 4.8% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year | 0.78% / 0.14% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.03 | -0.10 | 0.04 | -0.11 | -0.10 | 0.03 | 0.04 | 0.10 | -0.03 | 0.05 | 0.01 | 0.04 | -0.00 | -0.03 | 0.08 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.92 | 0.95 | -1.27% | 2.32% | 18.4% |
| 2 | -0.33 | 0.81 | -0.45% | 1.31% | 10.4% |
| 5 | -0.10 | 0.79 | -0.15% | 1.00% | 8.0% |
| 10 | 0.01 | 0.73 | 0.02% | 0.79% | 6.3% |
| 20 | 0.06 | 0.62 | 0.09% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.47 | 0.42 | 0.42 | 0.41 | 0.43 | 0.46 | 0.46 | 0.47 | 0.46 | 0.46 | 0.41 | 0.40 | 0.37 | 0.40 | 0.36 | 0.32 | 0.31 | 0.31 | 0.32 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.79 | -0.45 | -1.11 |
| 2013 | 0.61 | -1.27 | -1.98 |
| 2014 | 0.42 | -0.19 | -0.91 |
| 2015 | 0.95 | 3.03 | 2.57 |
| 2016 | 0.70 | 0.35 | -0.10 |
| 2017 | 0.81 | 1.39 | 0.75 |
| 2018 | -0.11 | 0.55 | -0.09 |
| 2019 | 0.16 | 0.58 | 0.13 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.64 | 0.47 |
