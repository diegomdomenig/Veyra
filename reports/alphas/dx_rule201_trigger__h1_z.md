# dx_rule201_trigger__h1_z

Rule 201 trigger: +1 for names whose 15:30 low is >= 10% below the previous close, -1 for near misses (8-10%), held 1 sessions [h=1, z].

Family D, catalogue idea S6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0072 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 0.70 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, best half-life | 0.07 |
| **Sharpe, net of 5 bps/side** | **-0.17** |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.81% |
| long leg / short leg excess return a year | -0.98% / 1.23% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 11% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.02 | -0.06 | -0.02 | -0.00 | -0.03 | -0.14 | -0.06 | -0.09 | 0.05 | 0.06 | 0.07 | 0.06 | 0.11 | -0.10 | 0.04 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 0.35 | -1.66% | 2.48% | 19.7% |
| 2 | -0.70 | -0.38 | -3.00% | 1.13% | 8.9% |
| 5 | -0.37 | -0.09 | -1.35% | 0.77% | 6.1% |
| 10 | -0.21 | 0.05 | -0.72% | 0.63% | 5.0% |
| 20 | -0.17 | 0.07 | -0.58% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.72 | -0.31 | -0.08 | -0.33 | 0.27 | -0.45 | -0.97 | 2.71 | 1.43 | 0.88 | 0.07 | -0.73 | -1.19 | -0.66 | -0.07 | -0.17 | 0.80 | 0.03 | -0.68 | -1.38 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.33 | 0.98 | 0.72 |
| 2013 | 6.41 | -1.11 | -1.34 |
| 2014 | 0.43 | 0.68 | 0.44 |
| 2015 | 0.16 | -0.06 | -0.31 |
| 2016 | -0.93 | 0.65 | 0.37 |
| 2017 | -0.56 | -1.81 | -2.02 |
| 2018 | 2.40 | 1.64 | 1.39 |
| 2019 | 2.05 | -1.05 | -1.33 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.72 | 0.44 | 1.25 |
