# dx_legal_shock_drift

Legal shocks: -1 after a session with a material (>= 2) Jev legal article pointing down and a market-model residual below -2%; linear decay over h sessions [h=40, rank].

Family D, catalogue idea NW8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0036 |
| IC information ratio, annualised | -0.64 |
| IC t-stat (Newey-West, 10 lags) | -1.84 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0023 / -0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.79 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, best half-life | 0.24 |
| **Sharpe, net of 5 bps/side** | **0.03** |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 5.6% |
| cost-model cost a year | 1.43% |
| long leg / short leg excess return a year | -0.41% / 1.44% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | -0.01 | 0.04 | -0.03 | -0.11 | 0.17 | 0.07 | 0.02 | 0.02 | -0.01 | -0.10 | -0.03 | -0.12 | 0.06 | 0.07 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.28 | -0.07% | 1.30% | 10.3% |
| 2 | 0.01 | 0.24 | 0.06% | 0.87% | 6.9% |
| 5 | 0.03 | 0.24 | 0.14% | 0.71% | 5.6% |
| 10 | 0.01 | 0.21 | 0.06% | 0.60% | 4.8% |
| 20 | -0.04 | 0.14 | -0.18% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.36 | -0.35 | -0.29 | -0.28 | -0.30 | -0.33 | -0.32 | -0.38 | -0.36 | -0.36 | -0.40 | -0.41 | -0.41 | -0.37 | -0.38 | -0.40 | -0.36 | -0.37 | -0.37 | -0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.51 | -1.76 | -1.96 |
| 2013 | -0.76 | -0.08 | -0.28 |
| 2014 | -0.23 | 1.15 | 0.95 |
| 2015 | -1.47 | 0.82 | 0.64 |
| 2016 | 0.18 | 1.10 | 0.89 |
| 2017 | -0.05 | -0.33 | -0.58 |
| 2018 | 0.79 | 0.37 | 0.14 |
| 2019 | 0.19 | 0.50 | 0.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.47 | -0.61 | -0.32 |
