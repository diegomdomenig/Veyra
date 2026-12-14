# dx_legal_shock_drift__h20_z

Legal shocks: -1 after a session with a material (>= 2) Jev legal article pointing down and a market-model residual below -2%; linear decay over h sessions [h=20, z].

Family D, catalogue idea NW8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0030 |
| IC information ratio, annualised | -0.51 |
| IC t-stat (Newey-West, 10 lags) | -1.50 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0074 / -0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.24 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, best half-life | 0.42 |
| **Sharpe, net of 5 bps/side** | **0.19** |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 1.41% |
| daily turnover | 10.7% |
| cost-model cost a year | 3.36% |
| long leg / short leg excess return a year | 0.28% / 2.60% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.00 | -0.05 | 0.03 | -0.04 | -0.08 | 0.11 | 0.13 | 0.02 | -0.01 | 0.03 | -0.06 | -0.03 | -0.07 | 0.09 | 0.06 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.40 | 1.33% | 1.97% | 15.7% |
| 2 | 0.19 | 0.42 | 1.41% | 1.35% | 10.7% |
| 5 | 0.11 | 0.32 | 0.67% | 1.03% | 8.2% |
| 10 | 0.03 | 0.23 | 0.16% | 0.80% | 6.3% |
| 20 | -0.04 | 0.15 | -0.17% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.30 | -0.27 | -0.23 | -0.18 | -0.17 | -0.20 | -0.19 | -0.19 | -0.17 | -0.19 | -0.29 | -0.29 | -0.25 | -0.13 | -0.18 | -0.20 | -0.19 | -0.21 | -0.27 | -0.23 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.37 | -1.73 | -1.98 |
| 2013 | -1.11 | 0.08 | -0.19 |
| 2014 | -0.52 | 0.85 | 0.68 |
| 2015 | -0.83 | 0.87 | 0.64 |
| 2016 | 0.32 | 1.10 | 0.89 |
| 2017 | -0.12 | 0.01 | -0.28 |
| 2018 | 0.66 | 1.20 | 0.95 |
| 2019 | 0.53 | 0.52 | 0.33 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | -0.54 | -0.46 |
