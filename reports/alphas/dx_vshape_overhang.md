# dx_vshape_overhang

V-shaped disposition: turnover-weighted unrealised gain overhang minus 0.2 x loss overhang (cost basis at past VWAPs) [window=630, rank].

Family D, catalogue idea P2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 1.87 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, best half-life | 0.16 |
| **Sharpe, net of 5 bps/side** | **0.03** |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year | 2.65% / -1.76% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 13% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.03 | 0.09 | 0.01 | 0.03 | -0.14 | 0.34 | 0.01 | 0.10 | 0.14 | -0.08 | -0.03 | -0.10 | -0.05 | 0.01 | 0.18 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | -0.20 | -2.71% | 1.30% | 10.3% |
| 2 | -0.34 | -0.14 | -2.01% | 0.96% | 7.6% |
| 5 | -0.20 | -0.04 | -1.18% | 0.72% | 5.7% |
| 10 | -0.07 | 0.07 | -0.43% | 0.58% | 4.6% |
| 20 | 0.03 | 0.16 | 0.15% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.39 | 0.41 | 0.38 | 0.36 | 0.42 | 0.42 | 0.48 | 0.46 | 0.47 | 0.48 | 0.48 | 0.40 | 0.42 | 0.45 | 0.37 | 0.38 | 0.34 | 0.34 | 0.40 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | -0.10 | -0.19 |
| 2013 | 0.54 | 0.09 | -0.02 |
| 2014 | -0.01 | -0.28 | -0.42 |
| 2015 | 0.66 | 0.41 | 0.24 |
| 2016 | -0.35 | 0.03 | -0.13 |
| 2017 | 0.07 | 0.62 | 0.46 |
| 2018 | 1.47 | 0.96 | 0.81 |
| 2019 | 0.74 | 0.07 | -0.10 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.78 | 0.26 |
