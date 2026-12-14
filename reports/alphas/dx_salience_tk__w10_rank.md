# dx_salience_tk__w10_rank

Minus the salience-theory value (covariance of salience weights with daily returns) over W sessions [W=10, rank].

Family D, catalogue idea P8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 1.93 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, best half-life | 0.34 |
| **Sharpe, net of 5 bps/side** | **-0.25** |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.63% |
| daily turnover | 9.5% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year | 0.12% / 0.72% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.24 | -0.01 | -0.11 | -0.04 | 0.13 | -0.47 | -0.28 | -0.15 | -0.15 | 0.18 | 0.23 | 0.20 | 0.17 | -0.08 | 0.40 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.10 | 0.32 | -4.24% | 4.63% | 36.8% |
| 2 | -0.89 | 0.54 | -1.83% | 2.68% | 21.3% |
| 5 | -0.48 | 0.59 | -1.02% | 2.03% | 16.1% |
| 10 | -0.31 | 0.51 | -0.69% | 1.57% | 12.5% |
| 20 | -0.25 | 0.34 | -0.63% | 1.20% | 9.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.23 | 0.26 | 0.25 | 0.22 | 0.17 | 0.11 | 0.13 | 0.04 | 0.03 | 0.05 | 0.12 | 0.03 | -0.03 | -0.00 | 0.17 | 0.18 | 0.11 | 0.10 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.22 | 2.01 | 1.36 |
| 2013 | 0.50 | 0.25 | -0.48 |
| 2014 | 0.08 | -1.39 | -1.90 |
| 2015 | -0.15 | -1.55 | -2.05 |
| 2016 | 0.25 | 2.35 | 1.73 |
| 2017 | 0.77 | 0.21 | -0.41 |
| 2018 | 0.63 | 0.40 | -0.21 |
| 2019 | -0.12 | 1.08 | 0.51 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.17 | 0.45 |
