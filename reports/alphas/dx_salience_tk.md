# dx_salience_tk

Minus the salience-theory value (covariance of salience weights with daily returns) over W sessions [W=21, rank].

Family D, catalogue idea P8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 1.88 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, best half-life | 0.35 |
| **Sharpe, net of 5 bps/side** | **-0.11** |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 6.4% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year | 0.02% / 0.79% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.21 | -0.06 | -0.10 | -0.02 | 0.13 | -0.48 | -0.20 | -0.13 | -0.16 | 0.17 | 0.20 | 0.21 | 0.13 | -0.07 | 0.37 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | 0.38 | -2.22% | 2.73% | 21.6% |
| 2 | -0.35 | 0.58 | -0.69% | 1.59% | 12.6% |
| 5 | -0.16 | 0.57 | -0.32% | 1.24% | 9.8% |
| 10 | -0.12 | 0.47 | -0.27% | 1.01% | 8.0% |
| 20 | -0.11 | 0.35 | -0.25% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.27 | 0.22 | 0.25 | 0.27 | 0.29 | 0.29 | 0.22 | 0.22 | 0.21 | 0.16 | 0.17 | 0.06 | 0.01 | 0.02 | 0.02 | 0.03 | 0.01 | -0.00 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.41 | 1.74 | 1.25 |
| 2013 | 0.16 | 0.21 | -0.35 |
| 2014 | 0.14 | -0.95 | -1.36 |
| 2015 | -0.39 | -0.86 | -1.28 |
| 2016 | 0.96 | 2.38 | 1.90 |
| 2017 | 0.54 | -0.21 | -0.67 |
| 2018 | 0.04 | 0.02 | -0.45 |
| 2019 | 0.30 | 0.74 | 0.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.16 | 0.52 |
