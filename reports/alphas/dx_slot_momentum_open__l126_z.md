# dx_slot_momentum_open__l126_z

POST-HOC: t(09:30-10:00) + t(10:00-15:30) - t(15:30->close) slot returns over L-21 sessions, skipping 21 [L=126, z].

Family D, catalogue idea M1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 3.89 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, best half-life | 0.97 |
| **Sharpe, net of 5 bps/side** | **0.63** |
| Sharpe, net, traded one session later | 0.63 |
| Sharpe, net of the cost model ($100M) | 0.58 |
| annual return, net of 5 bps | 1.07% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.41% |
| long leg / short leg excess return a year | 0.79% / 0.85% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.12 | -0.15 | 0.07 | 0.06 | -0.10 | 0.38 | 0.09 | 0.07 | 0.16 | -0.16 | -0.10 | 0.03 | -0.05 | -0.04 | 0.25 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.89 | -0.17% | 1.44% | 11.4% |
| 2 | 0.37 | 0.92 | 0.64% | 0.68% | 5.4% |
| 5 | 0.50 | 0.94 | 0.86% | 0.49% | 3.9% |
| 10 | 0.56 | 0.94 | 0.96% | 0.40% | 3.2% |
| 20 | 0.63 | 0.97 | 1.07% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.41 | 0.40 | 0.42 | 0.44 | 0.45 | 0.46 | 0.47 | 0.47 | 0.46 | 0.46 | 0.46 | 0.46 | 0.44 | 0.45 | 0.45 | 0.45 | 0.45 | 0.44 | 0.43 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.51 | 0.24 | -0.04 |
| 2013 | 0.54 | 1.55 | 1.12 |
| 2014 | 0.58 | 1.77 | 1.38 |
| 2015 | 0.27 | 0.52 | 0.21 |
| 2016 | 0.30 | 1.31 | 0.91 |
| 2017 | 0.27 | 1.25 | 0.85 |
| 2018 | 0.41 | 1.04 | 0.73 |
| 2019 | 0.40 | 0.71 | 0.37 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.29 | 0.45 |
