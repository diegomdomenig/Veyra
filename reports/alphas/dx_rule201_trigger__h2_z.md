# dx_rule201_trigger__h2_z

Rule 201 trigger: +1 for names whose 15:30 low is >= 10% below the previous close, -1 for near misses (8-10%), held 2 sessions [h=2, z].

Family D, catalogue idea S6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0092 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 1.74 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, best half-life | -0.14 |
| **Sharpe, net of 5 bps/side** | **-0.44** |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -1.41% |
| daily turnover | 5.7% |
| cost-model cost a year | 2.10% |
| long leg / short leg excess return a year | -0.78% / 0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 28% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.05 | -0.03 | -0.01 | 0.00 | -0.04 | -0.09 | -0.08 | -0.01 | 0.06 | 0.05 | 0.06 | 0.04 | 0.13 | -0.06 | 0.04 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.50 | -0.17 | -5.00% | 4.36% | 34.6% |
| 2 | -0.94 | -0.37 | -3.73% | 2.01% | 15.9% |
| 5 | -0.76 | -0.33 | -2.63% | 1.25% | 9.9% |
| 10 | -0.57 | -0.21 | -1.84% | 0.91% | 7.2% |
| 20 | -0.44 | -0.14 | -1.41% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.92 | -0.27 | 0.24 | 0.15 | -0.11 | -1.19 | 0.51 | 1.13 | 0.32 | 0.67 | -0.64 | -1.18 | -0.76 | -0.81 | -0.30 | 0.37 | -0.20 | 0.01 | 0.15 | -0.38 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -2.61 | -0.04 | -0.33 |
| 2013 | 2.69 | -1.45 | -1.71 |
| 2014 | 2.85 | 1.05 | 0.78 |
| 2015 | 1.98 | -0.12 | -0.50 |
| 2016 | 0.92 | 0.57 | 0.23 |
| 2017 | 0.36 | -1.21 | -1.51 |
| 2018 | -0.51 | 0.07 | -0.23 |
| 2019 | 1.63 | -0.58 | -0.91 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.16 | 0.71 | 0.97 |
