# dx_flow_explained_return__n4_z

Flow-explained return split (quarterly OLS of return on 13F net buying): z of the unexplained part summed over the last 4 quarters minus z of the flow-explained part summed over quarters 2-6 back [n=4, z].

Family D, catalogue idea O11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 1.38 |
| IC t-stat (Newey-West, 10 lags) | 4.10 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, best half-life | 0.67 |
| **Sharpe, net of 5 bps/side** | **0.43** |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.34 |
| annual return, net of 5 bps | 1.10% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year | 0.65% / 1.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.13 | -0.02 | 0.08 | -0.03 | -0.06 | 0.71 | -0.00 | 0.20 | 0.11 | -0.11 | -0.19 | 0.03 | -0.12 | 0.01 | 0.58 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.38 | 0.64 | 0.97% | 0.43% | 3.4% |
| 2 | 0.43 | 0.67 | 1.10% | 0.37% | 3.0% |
| 5 | 0.39 | 0.62 | 1.00% | 0.34% | 2.7% |
| 10 | 0.33 | 0.55 | 0.84% | 0.32% | 2.6% |
| 20 | 0.28 | 0.49 | 0.70% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.52 | 0.52 | 0.52 | 0.52 | 0.51 | 0.50 | 0.52 | 0.50 | 0.48 | 0.48 | 0.46 | 0.45 | 0.42 | 0.40 | 0.40 | 0.40 | 0.37 | 0.36 | 0.37 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.87 | 1.21 | 0.96 |
| 2013 | 0.19 | 1.52 | 1.21 |
| 2014 | 0.54 | 1.13 | 0.85 |
| 2015 | 1.48 | 2.51 | 2.30 |
| 2016 | 0.31 | 0.43 | 0.22 |
| 2017 | 0.35 | 0.25 | -0.02 |
| 2018 | 0.39 | -0.83 | -1.07 |
| 2019 | 0.06 | -0.75 | -0.98 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.67 | 0.51 |
