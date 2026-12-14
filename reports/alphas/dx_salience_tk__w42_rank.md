# dx_salience_tk__w42_rank

Minus the salience-theory value (covariance of salience weights with daily returns) over W sessions [W=42, rank].

Family D, catalogue idea P8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 0.83 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, best half-life | 0.30 |
| **Sharpe, net of 5 bps/side** | **-0.07** |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 4.5% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year | 0.11% / 0.55% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.16 | -0.11 | -0.08 | -0.01 | 0.09 | -0.52 | -0.11 | -0.11 | -0.16 | 0.17 | 0.18 | 0.24 | 0.13 | -0.07 | 0.39 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | -0.02 | -1.90% | 1.61% | 12.8% |
| 2 | -0.47 | 0.17 | -0.90% | 0.98% | 7.8% |
| 5 | -0.29 | 0.23 | -0.58% | 0.78% | 6.2% |
| 10 | -0.16 | 0.29 | -0.32% | 0.67% | 5.3% |
| 20 | -0.07 | 0.30 | -0.14% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.12 | 0.12 | 0.17 | 0.20 | 0.20 | 0.18 | 0.13 | 0.12 | 0.12 | 0.11 | 0.13 | 0.11 | 0.13 | 0.17 | 0.18 | 0.19 | 0.17 | 0.18 | 0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.27 | 0.97 | 0.59 |
| 2013 | 0.06 | 0.54 | 0.09 |
| 2014 | 0.05 | -0.41 | -0.76 |
| 2015 | -0.58 | -0.24 | -0.59 |
| 2016 | 0.68 | 2.21 | 1.85 |
| 2017 | 0.45 | -0.57 | -0.93 |
| 2018 | 0.08 | -0.31 | -0.67 |
| 2019 | -0.07 | 0.29 | -0.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.12 | 0.41 |
