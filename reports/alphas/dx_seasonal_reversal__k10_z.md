# dx_seasonal_reversal__k10_z

Minus the mean other-months return (the coming 252-session year minus its first 21 sessions) over years 2..K ago [last year=10, z].

Family D, catalogue idea C3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.37 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, best half-life | 0.11 |
| **Sharpe, net of 5 bps/side** | **-0.29** |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 5.2% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year | -0.44% / 0.68% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.08 | -0.06 | 0.03 | -0.05 | -0.16 | -0.26 | -0.03 | -0.60 | 0.06 | 0.17 | 0.39 | 0.18 | 0.41 | -0.22 | 0.55 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | 0.19 | -1.21% | 1.41% | 11.2% |
| 2 | -0.29 | 0.11 | -0.66% | 0.65% | 5.2% |
| 5 | -0.29 | 0.03 | -0.66% | 0.47% | 3.7% |
| 10 | -0.34 | -0.07 | -0.78% | 0.37% | 3.0% |
| 20 | -0.42 | -0.17 | -0.96% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.20 | -0.23 | -0.25 | -0.27 | -0.25 | -0.26 | -0.27 | -0.28 | -0.28 | -0.30 | -0.31 | -0.31 | -0.31 | -0.31 | -0.32 | -0.35 | -0.39 | -0.39 | -0.41 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.02 | 0.50 | 0.06 |
| 2013 | 0.73 | 2.80 | 2.25 |
| 2014 | 0.12 | 0.36 | -0.12 |
| 2015 | -0.24 | -0.30 | -0.72 |
| 2016 | 0.37 | 1.57 | 1.28 |
| 2017 | -0.60 | -1.18 | -1.67 |
| 2018 | -0.66 | -0.48 | -0.86 |
| 2019 | -1.12 | -1.72 | -2.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.22 | -0.10 |
