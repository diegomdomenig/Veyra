# dx_hidden_liabilities__k40_rank

Hidden liabilities: minus (pension liability + k% of undiscounted operating-lease commitments) / market cap (ASC 842 switches the lease table in 2019) [k=40, rank].

Family D, catalogue idea FN15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 0.89 |
| IC t-stat (Newey-West, 10 lags) | 2.56 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, best half-life | 0.21 |
| **Sharpe, net of 5 bps/side** | **0.02** |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.05% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.34% |
| long leg / short leg excess return a year | 0.49% / 0.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.04 | 0.30 | -0.10 | 0.07 | 0.18 | 0.56 | 0.04 | 0.45 | -0.09 | -0.26 | -0.40 | -0.34 | -0.53 | 0.28 | 0.70 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.13 | -0.24% | 0.33% | 2.6% |
| 2 | -0.01 | 0.19 | -0.02% | 0.26% | 2.1% |
| 5 | 0.00 | 0.20 | 0.00% | 0.25% | 2.0% |
| 10 | 0.01 | 0.20 | 0.02% | 0.24% | 1.9% |
| 20 | 0.02 | 0.21 | 0.05% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.41 | 0.40 | 0.39 | 0.39 | 0.40 | 0.40 | 0.40 | 0.39 | 0.40 | 0.40 | 0.39 | 0.39 | 0.40 | 0.40 | 0.40 | 0.40 | 0.40 | 0.40 | 0.39 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.13 | -1.71 | -1.97 |
| 2013 | 0.05 | 0.28 | 0.01 |
| 2014 | 0.28 | 0.22 | -0.01 |
| 2015 | 1.08 | 1.28 | 1.11 |
| 2016 | -0.18 | -0.93 | -1.08 |
| 2017 | 0.69 | 1.33 | 1.13 |
| 2018 | 0.79 | 0.81 | 0.61 |
| 2019 | 0.70 | 0.34 | 0.18 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.47 | 0.53 |
