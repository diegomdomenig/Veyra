# roe

Return on equity: TTM net income over book equity (positive equity only).

Family D, catalogue idea D13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 1.60 |
| IC t-stat (Newey-West, 10 lags) | 4.28 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.24** |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.48% |
| long leg / short leg excess return a year | 0.48% / -0.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.07 | -0.33 | 0.16 | -0.04 | -0.15 | -0.20 | 0.03 | -0.09 | 0.17 | 0.14 | -0.05 | 0.59 | 0.20 | -0.12 | 0.46 | -0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.08 | -0.45% | 0.35% | 2.8% |
| 2 | -0.25 | 0.04 | -0.46% | 0.28% | 2.2% |
| 5 | -0.28 | -0.00 | -0.52% | 0.26% | 2.1% |
| 10 | -0.30 | -0.03 | -0.56% | 0.25% | 2.0% |
| 20 | -0.31 | -0.04 | -0.57% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.52 | 0.51 | 0.51 | 0.50 | 0.49 | 0.50 | 0.49 | 0.48 | 0.47 | 0.46 | 0.45 | 0.45 | 0.44 | 0.43 | 0.43 | 0.43 | 0.43 | 0.43 | 0.43 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.79 | -0.36 | -0.72 |
| 2013 | 0.34 | -0.94 | -1.32 |
| 2014 | 0.46 | 0.36 | 0.03 |
| 2015 | 0.37 | -0.17 | -0.48 |
| 2016 | 0.67 | 1.69 | 1.41 |
| 2017 | 1.04 | 0.08 | -0.25 |
| 2018 | 0.13 | -0.51 | -0.81 |
| 2019 | 0.43 | 0.02 | -0.29 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.37 | 0.68 |
