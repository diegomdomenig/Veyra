# dx_activist_13d_drift__h252_z

First-time activist 13D (board / strategy / sale / buyback / management / engagement intent, no deal), linearly decaying score over 252 sessions from `known` [h=252, z].

Family D, catalogue idea O13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.40 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.52 |
| Sharpe, gross, best half-life | -0.51 |
| **Sharpe, net of 5 bps/side** | **-0.68** |
| Sharpe, net, traded one session later | -0.72 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -2.54% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year | -1.82% / -0.06% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.04 | -0.03 | 0.02 | -0.03 | -0.01 | -0.14 | -0.06 | -0.10 | -0.02 | -0.00 | 0.18 | 0.02 | 0.19 | -0.03 | 0.06 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | -0.52 | -2.66% | 0.47% | 3.7% |
| 2 | -0.68 | -0.51 | -2.54% | 0.41% | 3.2% |
| 5 | -0.68 | -0.51 | -2.54% | 0.38% | 3.0% |
| 10 | -0.71 | -0.54 | -2.62% | 0.37% | 2.9% |
| 20 | -0.70 | -0.54 | -2.58% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.29 | 0.29 | 0.30 | 0.31 | 0.31 | 0.29 | 0.30 | 0.31 | 0.32 | 0.32 | 0.33 | 0.34 | 0.35 | 0.33 | 0.32 | 0.33 | 0.34 | 0.33 | 0.33 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.50 | 0.65 | 0.47 |
| 2013 | 0.61 | -1.44 | -1.63 |
| 2014 | 1.01 | -1.52 | -1.72 |
| 2015 | 0.33 | -1.33 | -1.51 |
| 2016 | -0.61 | 0.51 | 0.35 |
| 2017 | -0.06 | -0.76 | -0.95 |
| 2018 | -0.32 | -1.41 | -1.60 |
| 2019 | 0.90 | 0.40 | 0.27 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.22 | 0.27 |
