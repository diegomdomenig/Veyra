# dx_vshape_overhang__w252_rank

V-shaped disposition: turnover-weighted unrealised gain overhang minus 0.2 x loss overhang (cost basis at past VWAPs) [window=252, rank].

Family D, catalogue idea P2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 1.69 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, best half-life | 0.16 |
| **Sharpe, net of 5 bps/side** | **0.03** |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.16% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year | 2.63% / -1.69% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 14% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.03 | 0.10 | -0.01 | 0.03 | -0.10 | 0.36 | 0.03 | 0.10 | 0.13 | -0.08 | -0.05 | -0.11 | -0.08 | 0.04 | 0.18 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | -0.21 | -2.85% | 1.38% | 11.0% |
| 2 | -0.38 | -0.16 | -2.17% | 1.02% | 8.1% |
| 5 | -0.24 | -0.06 | -1.38% | 0.76% | 6.0% |
| 10 | -0.11 | 0.04 | -0.65% | 0.61% | 4.9% |
| 20 | 0.03 | 0.16 | 0.16% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.34 | 0.32 | 0.26 | 0.25 | 0.26 | 0.30 | 0.32 | 0.34 | 0.37 | 0.34 | 0.35 | 0.27 | 0.34 | 0.32 | 0.28 | 0.36 | 0.30 | 0.29 | 0.37 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | -0.12 | -0.20 |
| 2013 | 0.33 | 0.14 | 0.03 |
| 2014 | 0.41 | 0.11 | -0.05 |
| 2015 | 0.56 | -0.36 | -0.54 |
| 2016 | -0.61 | 0.05 | -0.13 |
| 2017 | 0.19 | 0.67 | 0.49 |
| 2018 | 1.30 | 0.84 | 0.69 |
| 2019 | 0.67 | 0.41 | 0.24 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.68 | 0.38 |
