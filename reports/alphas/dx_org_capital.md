# dx_org_capital

Organisation capital: perpetual inventory of 30% of quarterly SG&A depreciated at d% a year (steady-state start), over total assets [d=15, rank].

Family D, catalogue idea FN10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.14 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, best half-life | 0.28 |
| **Sharpe, net of 5 bps/side** | **0.05** |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | 0.00 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 1.7% |
| cost-model cost a year | 0.31% |
| long leg / short leg excess return a year | 0.78% / -0.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 50% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.12 | -0.05 | -0.04 | 0.08 | -0.09 | 0.05 | 0.10 | -0.04 | 0.10 | 0.04 | -0.25 | -0.08 | -0.05 | -0.11 | 0.16 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.27 | 0.06% | 0.27% | 2.1% |
| 2 | 0.04 | 0.28 | 0.09% | 0.23% | 1.9% |
| 5 | 0.05 | 0.28 | 0.09% | 0.23% | 1.8% |
| 10 | 0.05 | 0.28 | 0.10% | 0.22% | 1.8% |
| 20 | 0.05 | 0.28 | 0.10% | 0.22% | 1.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.01 | 0.02 | 0.01 | 0.02 | 0.03 | 0.03 | 0.03 | 0.02 | 0.03 | 0.03 | 0.04 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.02 | 0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.27 | -1.15 | -1.38 |
| 2013 | -0.10 | -0.62 | -0.86 |
| 2014 | -0.29 | 0.31 | 0.08 |
| 2015 | 0.01 | -0.09 | -0.32 |
| 2016 | 0.22 | 2.02 | 1.80 |
| 2017 | -0.25 | -1.14 | -1.39 |
| 2018 | 0.69 | 1.79 | 1.58 |
| 2019 | 0.14 | 0.57 | 0.35 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | -0.05 | -0.00 |
