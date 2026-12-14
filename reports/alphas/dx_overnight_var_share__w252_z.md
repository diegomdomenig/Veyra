# dx_overnight_var_share__w252_z

Share of squared overnight log returns in the total over W sessions [W=252, z].

Family D, catalogue idea V7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.77 |
| IC t-stat (Newey-West, 10 lags) | -2.35 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, best half-life | -0.10 |
| **Sharpe, net of 5 bps/side** | **-0.42** |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.72% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year | 0.02% / -0.12% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.14 | -0.28 | 0.04 | 0.03 | 0.16 | -0.19 | 0.06 | -0.05 | -0.05 | 0.03 | -0.06 | 0.06 | -0.08 | -0.06 | 0.17 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | -0.07 | -0.87% | 0.51% | 4.0% |
| 2 | -0.46 | -0.11 | -0.80% | 0.36% | 2.8% |
| 5 | -0.44 | -0.11 | -0.76% | 0.32% | 2.5% |
| 10 | -0.42 | -0.10 | -0.72% | 0.30% | 2.3% |
| 20 | -0.43 | -0.12 | -0.74% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.23 | -0.22 | -0.21 | -0.22 | -0.23 | -0.22 | -0.22 | -0.20 | -0.20 | -0.20 | -0.21 | -0.21 | -0.21 | -0.20 | -0.19 | -0.18 | -0.18 | -0.18 | -0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.12 | -0.34 | -0.68 |
| 2013 | 0.14 | 0.08 | -0.24 |
| 2014 | -0.30 | -0.88 | -1.23 |
| 2015 | -0.25 | 0.74 | 0.43 |
| 2016 | 0.29 | 0.27 | 0.01 |
| 2017 | -0.48 | -0.45 | -0.83 |
| 2018 | -0.50 | -0.97 | -1.32 |
| 2019 | -0.55 | 0.28 | -0.00 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.26 | -0.29 |
