# dx_flow_explained_return__n1_z

Flow-explained return split (quarterly OLS of return on 13F net buying): z of the unexplained part summed over the last 1 quarters minus z of the flow-explained part summed over quarters 2-6 back [n=1, z].

Family D, catalogue idea O11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.25 |
| IC t-stat (Newey-West, 10 lags) | 3.74 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, best half-life | 0.75 |
| **Sharpe, net of 5 bps/side** | **0.45** |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.32 |
| annual return, net of 5 bps | 1.05% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year | 0.66% / 1.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.14 | -0.05 | 0.12 | -0.03 | -0.09 | 0.52 | 0.02 | -0.01 | 0.18 | -0.06 | -0.10 | 0.03 | -0.03 | -0.06 | 0.39 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.39 | 0.72 | 0.92% | 0.52% | 4.1% |
| 2 | 0.45 | 0.75 | 1.05% | 0.47% | 3.7% |
| 5 | 0.41 | 0.70 | 0.96% | 0.43% | 3.4% |
| 10 | 0.33 | 0.61 | 0.78% | 0.40% | 3.2% |
| 20 | 0.32 | 0.58 | 0.74% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.42 | 0.42 | 0.43 | 0.44 | 0.43 | 0.42 | 0.41 | 0.40 | 0.38 | 0.38 | 0.35 | 0.34 | 0.31 | 0.32 | 0.30 | 0.30 | 0.30 | 0.28 | 0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.36 | 0.06 | -0.27 |
| 2013 | 0.32 | 1.57 | 1.20 |
| 2014 | 0.75 | 1.75 | 1.43 |
| 2015 | 1.10 | 2.64 | 2.35 |
| 2016 | 0.51 | 0.93 | 0.66 |
| 2017 | 0.10 | 0.05 | -0.25 |
| 2018 | 0.34 | -0.48 | -0.77 |
| 2019 | -0.15 | -0.57 | -0.92 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.60 | 0.26 |
