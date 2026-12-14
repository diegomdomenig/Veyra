# dx_activist_13d_drift__h126_z

First-time activist 13D (board / strategy / sale / buyback / management / engagement intent, no deal), linearly decaying score over 126 sessions from `known` [h=126, z].

Family D, catalogue idea O13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.59 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.50 |
| Sharpe, gross, best half-life | -0.32 |
| **Sharpe, net of 5 bps/side** | **-0.49** |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -2.22% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year | -1.13% / -0.30% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 78% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.03 | -0.03 | 0.02 | -0.01 | -0.03 | -0.10 | -0.05 | -0.04 | -0.01 | 0.01 | 0.16 | 0.01 | 0.14 | -0.05 | 0.04 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | -0.50 | -2.76% | 0.69% | 5.5% |
| 2 | -0.49 | -0.32 | -2.22% | 0.51% | 4.1% |
| 5 | -0.56 | -0.39 | -2.46% | 0.47% | 3.7% |
| 10 | -0.64 | -0.48 | -2.73% | 0.43% | 3.4% |
| 20 | -0.70 | -0.54 | -2.84% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.39 | 0.40 | 0.42 | 0.36 | 0.33 | 0.22 | 0.30 | 0.25 | 0.31 | 0.33 | 0.27 | 0.22 | 0.28 | 0.22 | 0.23 | 0.29 | 0.34 | 0.39 | 0.44 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 2.03 | 0.80 | 0.65 |
| 2013 | 0.58 | -1.30 | -1.50 |
| 2014 | 1.04 | -0.83 | -1.03 |
| 2015 | 0.31 | -0.71 | -0.91 |
| 2016 | -0.67 | -0.50 | -0.66 |
| 2017 | 0.23 | -0.16 | -0.36 |
| 2018 | -1.21 | -1.17 | -1.36 |
| 2019 | 2.02 | 0.53 | 0.41 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.26 | 0.48 |
