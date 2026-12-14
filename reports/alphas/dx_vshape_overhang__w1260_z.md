# dx_vshape_overhang__w1260_z

V-shaped disposition: turnover-weighted unrealised gain overhang minus 0.2 x loss overhang (cost basis at past VWAPs) [window=1260, z].

Family D, catalogue idea P2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.27 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, best half-life | 0.00 |
| **Sharpe, net of 5 bps/side** | **-0.12** |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.84% |
| daily turnover | 4.9% |
| cost-model cost a year | 2.67% |
| long leg / short leg excess return a year | 0.19% / -0.21% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 10% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | 0.07 | 0.02 | -0.03 | -0.12 | 0.24 | 0.00 | 0.03 | 0.13 | -0.05 | -0.01 | -0.07 | -0.01 | 0.03 | 0.10 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.02 | -1.36% | 1.23% | 9.8% |
| 2 | -0.13 | 0.04 | -0.86% | 0.91% | 7.2% |
| 5 | -0.13 | 0.02 | -0.85% | 0.72% | 5.7% |
| 10 | -0.12 | 0.00 | -0.84% | 0.62% | 4.9% |
| 20 | -0.13 | -0.02 | -0.89% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.36 | 0.40 | 0.45 | 0.42 | 0.48 | 0.49 | 0.47 | 0.43 | 0.47 | 0.44 | 0.53 | 0.39 | 0.44 | 0.46 | 0.34 | 0.44 | 0.43 | 0.42 | 0.45 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | -0.89 | -0.99 |
| 2013 | nan | 0.49 | 0.39 |
| 2014 | 1.04 | 0.54 | 0.40 |
| 2015 | 0.42 | 0.21 | 0.06 |
| 2016 | -0.46 | 0.07 | -0.07 |
| 2017 | -0.76 | -0.34 | -0.52 |
| 2018 | 1.39 | 0.89 | 0.72 |
| 2019 | 0.51 | -0.46 | -0.64 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.89 | -3.04 |
