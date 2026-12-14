# dx_activist_13d_drift__h252_z

First-time activist 13D (board / strategy / sale / buyback / management / engagement intent, no deal), linearly decaying score over 252 sessions from `known` [h=252, z].

Family D, catalogue idea O13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.39 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0035 / -0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.64 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.55 |
| Sharpe, gross, best half-life | -0.53 |
| **Sharpe, net of 5 bps/side** | **-0.70** |
| Sharpe, net, traded one session later | -0.73 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -2.61% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year | -1.87% / -0.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.05 | -0.03 | 0.02 | -0.03 | -0.01 | -0.15 | -0.06 | -0.09 | -0.02 | -0.00 | 0.18 | 0.02 | 0.18 | -0.03 | 0.06 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | -0.55 | -2.78% | 0.48% | 3.8% |
| 2 | -0.71 | -0.53 | -2.63% | 0.41% | 3.2% |
| 5 | -0.70 | -0.53 | -2.61% | 0.38% | 3.0% |
| 10 | -0.72 | -0.55 | -2.66% | 0.37% | 2.9% |
| 20 | -0.71 | -0.55 | -2.62% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.29 | 0.28 | 0.29 | 0.30 | 0.30 | 0.29 | 0.30 | 0.30 | 0.31 | 0.32 | 0.32 | 0.34 | 0.35 | 0.32 | 0.32 | 0.33 | 0.34 | 0.33 | 0.32 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.50 | 0.70 | 0.52 |
| 2013 | 0.61 | -1.54 | -1.72 |
| 2014 | 1.03 | -1.45 | -1.65 |
| 2015 | 0.32 | -1.38 | -1.56 |
| 2016 | -0.60 | 0.41 | 0.25 |
| 2017 | -0.08 | -0.71 | -0.90 |
| 2018 | -0.32 | -1.46 | -1.64 |
| 2019 | 0.90 | 0.41 | 0.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.22 | 0.27 |
