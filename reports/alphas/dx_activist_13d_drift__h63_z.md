# dx_activist_13d_drift__h63_z

First-time activist 13D (board / strategy / sale / buyback / management / engagement intent, no deal), linearly decaying score over 63 sessions from `known` [h=63, z].

Family D, catalogue idea O13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0058 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 0.96 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.48 |
| Sharpe, gross, best half-life | -0.14 |
| **Sharpe, net of 5 bps/side** | **-0.28** |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.95% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year | -0.21% / -0.28% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 10% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | -0.09 | 0.08 | -0.03 | -0.01 | -0.11 | -0.05 | -0.08 | -0.03 | 0.01 | 0.09 | 0.06 | 0.16 | -0.09 | 0.05 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | -0.48 | -0.83% | 0.23% | 1.8% |
| 2 | -0.30 | -0.16 | -1.17% | 0.34% | 2.7% |
| 5 | -0.28 | -0.14 | -1.03% | 0.32% | 2.5% |
| 10 | -0.28 | -0.14 | -0.95% | 0.30% | 2.4% |
| 20 | -0.31 | -0.16 | -0.99% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.58 | 0.06 | 0.55 | 0.49 | 0.36 | 0.50 | 0.49 | 0.12 | 0.53 | 0.57 | 0.53 | 0.28 | -0.18 | 0.23 | 0.43 | 0.83 | 0.89 | 0.77 | 0.56 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | 2.58 | -0.39 | -0.50 |
| 2014 | -0.86 | -0.82 | -0.97 |
| 2015 | 1.37 | 0.63 | 0.44 |
| 2016 | 1.65 | 0.43 | 0.23 |
| 2017 | -0.27 | -0.35 | -0.54 |
| 2018 | nan | -0.96 | -1.11 |
| 2019 | 1.47 | 0.22 | 0.09 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.55 | 0.47 | -0.24 |
