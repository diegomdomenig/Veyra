# dx_legal_shock_drift__h40_z

Legal shocks: -1 after a session with a material (>= 2) Jev legal article pointing down and a market-model residual below -2%; linear decay over h sessions [h=40, z].

Family D, catalogue idea NW8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -0.57 |
| IC t-stat (Newey-West, 10 lags) | -1.66 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.95 |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, best half-life | 0.33 |
| **Sharpe, net of 5 bps/side** | **0.07** |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 9.5% |
| cost-model cost a year | 3.06% |
| long leg / short leg excess return a year | 0.20% / 1.66% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | -0.04 | 0.04 | -0.03 | -0.08 | 0.13 | 0.14 | 0.03 | 0.01 | 0.02 | -0.08 | -0.03 | -0.08 | 0.07 | 0.06 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.33 | 0.42% | 1.20% | 9.5% |
| 2 | 0.06 | 0.27 | 0.29% | 0.87% | 6.9% |
| 5 | 0.03 | 0.23 | 0.12% | 0.72% | 5.7% |
| 10 | -0.00 | 0.19 | -0.00% | 0.61% | 4.9% |
| 20 | -0.06 | 0.12 | -0.24% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.30 | -0.28 | -0.24 | -0.24 | -0.27 | -0.26 | -0.32 | -0.32 | -0.33 | -0.37 | -0.39 | -0.40 | -0.38 | -0.39 | -0.40 | -0.39 | -0.40 | -0.40 | -0.36 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.39 | -1.97 | -2.24 |
| 2013 | -0.75 | 0.06 | -0.21 |
| 2014 | -0.23 | 0.60 | 0.39 |
| 2015 | -1.45 | 0.75 | 0.49 |
| 2016 | 0.19 | 1.22 | 0.97 |
| 2017 | -0.12 | -0.27 | -0.59 |
| 2018 | 0.88 | 1.28 | 1.00 |
| 2019 | 0.30 | 0.83 | 0.58 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | -0.59 | -0.30 |
