# dx_activist_13d_drift__h252_rank

First-time activist 13D (board / strategy / sale / buyback / management / engagement intent, no deal), linearly decaying score over 252 sessions from `known` [h=252, rank].

Family D, catalogue idea O13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.40 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.53 |
| Sharpe, gross, best half-life | -0.50 |
| **Sharpe, net of 5 bps/side** | **-0.69** |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -2.51% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year | -1.76% / -0.06% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.05 | -0.02 | 0.02 | -0.04 | -0.00 | -0.14 | -0.07 | -0.11 | -0.02 | -0.01 | 0.19 | 0.02 | 0.19 | -0.03 | 0.07 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | -0.53 | -2.71% | 0.51% | 4.1% |
| 2 | -0.69 | -0.50 | -2.51% | 0.42% | 3.3% |
| 5 | -0.69 | -0.52 | -2.53% | 0.39% | 3.1% |
| 10 | -0.71 | -0.54 | -2.60% | 0.37% | 3.0% |
| 20 | -0.71 | -0.54 | -2.56% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.28 | 0.28 | 0.29 | 0.30 | 0.31 | 0.31 | 0.31 | 0.31 | 0.33 | 0.34 | 0.34 | 0.37 | 0.38 | 0.32 | 0.32 | 0.33 | 0.32 | 0.32 | 0.32 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.50 | 0.66 | 0.47 |
| 2013 | 0.65 | -1.33 | -1.53 |
| 2014 | 0.83 | -1.84 | -2.06 |
| 2015 | 0.57 | -1.00 | -1.19 |
| 2016 | -0.62 | 0.18 | 0.02 |
| 2017 | -0.12 | -0.77 | -0.98 |
| 2018 | -0.35 | -1.31 | -1.51 |
| 2019 | 0.84 | 0.50 | 0.35 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.18 | 0.27 |
