# mom_resid

12-1 month industry-relative return over its volatility (residual momentum).

Family C, catalogue idea C2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0097 |
| IC information ratio, annualised | 1.46 |
| IC t-stat (Newey-West, 10 lags) | 4.13 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, best half-life | 0.40 |
| **Sharpe, net of 5 bps/side** | **0.20** |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.48% |
| long leg / short leg excess return a year | 0.91% / 0.42% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 86% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.18 | 0.10 | 0.05 | 0.03 | -0.00 | 0.89 | 0.02 | 0.34 | 0.09 | -0.27 | -0.30 | -0.23 | -0.26 | 0.16 | 0.87 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.47 | 0.16% | 1.17% | 9.2% |
| 2 | 0.19 | 0.43 | 0.63% | 0.56% | 4.4% |
| 5 | 0.20 | 0.40 | 0.66% | 0.41% | 3.3% |
| 10 | 0.18 | 0.36 | 0.61% | 0.35% | 2.7% |
| 20 | 0.16 | 0.33 | 0.53% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.97 | 0.92 | 0.88 | 0.88 | 0.89 | 0.89 | 0.89 | 0.88 | 0.86 | 0.84 | 0.83 | 0.83 | 0.83 | 0.81 | 0.78 | 0.78 | 0.78 | 0.78 | 0.76 | 0.75 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.94 | 0.41 | 0.19 |
| 2013 | 0.57 | 0.60 | 0.29 |
| 2014 | 0.98 | 0.80 | 0.53 |
| 2015 | 2.61 | 1.81 | 1.65 |
| 2016 | -0.24 | -1.11 | -1.32 |
| 2017 | 1.33 | 0.96 | 0.75 |
| 2018 | 1.33 | 0.42 | 0.23 |
| 2019 | 0.23 | -0.52 | -0.69 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.83 | 1.09 | 1.00 |
