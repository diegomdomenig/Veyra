# dx_overnight_var_share__w126_z

Share of squared overnight log returns in the total over W sessions [W=126, z].

Family D, catalogue idea V7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.84 |
| IC t-stat (Newey-West, 10 lags) | -2.51 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, best half-life | 0.07 |
| **Sharpe, net of 5 bps/side** | **-0.28** |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year | 0.30% / -0.10% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.29 | -0.26 | -0.32 | 0.11 | 0.01 | 0.10 | -0.16 | 0.10 | -0.03 | 0.02 | 0.06 | -0.07 | 0.09 | -0.07 | -0.04 | 0.20 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.15 | -0.72% | 0.74% | 5.9% |
| 2 | -0.32 | 0.10 | -0.55% | 0.47% | 3.7% |
| 5 | -0.30 | 0.08 | -0.51% | 0.40% | 3.2% |
| 10 | -0.28 | 0.07 | -0.48% | 0.36% | 2.8% |
| 20 | -0.31 | 0.04 | -0.52% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.25 | -0.22 | -0.21 | -0.20 | -0.21 | -0.20 | -0.19 | -0.18 | -0.18 | -0.18 | -0.19 | -0.19 | -0.19 | -0.19 | -0.16 | -0.15 | -0.15 | -0.16 | -0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.01 | 0.04 | -0.33 |
| 2013 | 0.00 | -0.34 | -0.70 |
| 2014 | -0.20 | -0.53 | -0.91 |
| 2015 | -0.12 | 2.02 | 1.67 |
| 2016 | 0.15 | -0.48 | -0.78 |
| 2017 | -0.63 | -0.62 | -1.06 |
| 2018 | -0.78 | -0.57 | -0.94 |
| 2019 | -0.33 | 0.81 | 0.49 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.34 | -0.36 |
