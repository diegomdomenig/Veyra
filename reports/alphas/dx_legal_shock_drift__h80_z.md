# dx_legal_shock_drift__h80_z

Legal shocks: -1 after a session with a material (>= 2) Jev legal article pointing down and a market-model residual below -2%; linear decay over h sessions [h=80, z].

Family D, catalogue idea NW8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0037 |
| IC information ratio, annualised | -0.69 |
| IC t-stat (Newey-West, 10 lags) | -1.99 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, best half-life | 0.15 |
| **Sharpe, net of 5 bps/side** | **-0.10** |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.58% |
| long leg / short leg excess return a year | -0.20% / 0.78% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.02 | -0.02 | 0.05 | -0.03 | -0.13 | 0.20 | 0.08 | 0.03 | 0.03 | -0.00 | -0.11 | -0.04 | -0.11 | 0.06 | 0.09 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.15 | -0.41% | 0.76% | 6.0% |
| 2 | -0.15 | 0.06 | -0.59% | 0.57% | 4.5% |
| 5 | -0.25 | -0.06 | -0.96% | 0.50% | 4.0% |
| 10 | -0.29 | -0.10 | -1.08% | 0.46% | 3.6% |
| 20 | -0.31 | -0.12 | -1.11% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.37 | -0.33 | -0.32 | -0.31 | -0.31 | -0.29 | -0.28 | -0.30 | -0.30 | -0.30 | -0.29 | -0.29 | -0.28 | -0.26 | -0.28 | -0.29 | -0.30 | -0.31 | -0.32 | -0.31 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.58 | -1.85 | -2.10 |
| 2013 | -1.00 | -0.15 | -0.44 |
| 2014 | 0.09 | 0.28 | 0.04 |
| 2015 | -1.28 | 0.74 | 0.51 |
| 2016 | 0.18 | 0.34 | 0.08 |
| 2017 | -0.37 | -0.25 | -0.53 |
| 2018 | 0.57 | 0.75 | 0.48 |
| 2019 | 0.27 | 1.00 | 0.75 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.59 | -0.61 | -0.20 |
