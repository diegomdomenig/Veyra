# dx_hidden_liabilities__k160_rank

Hidden liabilities: minus (pension liability + k% of undiscounted operating-lease commitments) / market cap (ASC 842 switches the lease table in 2019) [k=160, rank].

Family D, catalogue idea FN15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.27 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, best half-life | 0.19 |
| **Sharpe, net of 5 bps/side** | **-0.02** |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.34% |
| long leg / short leg excess return a year | 0.43% / 0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | 0.28 | -0.08 | 0.06 | 0.15 | 0.57 | 0.05 | 0.45 | -0.07 | -0.22 | -0.40 | -0.34 | -0.51 | 0.28 | 0.67 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.09 | -0.38% | 0.34% | 2.7% |
| 2 | -0.05 | 0.16 | -0.12% | 0.26% | 2.1% |
| 5 | -0.04 | 0.17 | -0.09% | 0.25% | 2.0% |
| 10 | -0.03 | 0.18 | -0.07% | 0.24% | 1.9% |
| 20 | -0.02 | 0.19 | -0.04% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.35 | 0.34 | 0.34 | 0.34 | 0.35 | 0.35 | 0.35 | 0.35 | 0.35 | 0.35 | 0.35 | 0.35 | 0.36 | 0.36 | 0.35 | 0.36 | 0.35 | 0.35 | 0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.16 | -1.58 | -1.85 |
| 2013 | -0.09 | 0.18 | -0.08 |
| 2014 | -0.02 | 0.02 | -0.22 |
| 2015 | 1.01 | 1.29 | 1.11 |
| 2016 | -0.11 | -0.80 | -0.96 |
| 2017 | 0.75 | 1.42 | 1.21 |
| 2018 | 0.64 | 0.61 | 0.39 |
| 2019 | 0.75 | 0.25 | 0.08 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.45 | 0.41 |
