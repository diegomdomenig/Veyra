# dx_legal_shock_drift__h40_z

Legal shocks: -1 after a session with a material (>= 2) Jev legal article pointing down and a market-model residual below -2%; linear decay over h sessions [h=40, z].

Family D, catalogue idea NW8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.06 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, best half-life | 0.10 |
| **Sharpe, net of 5 bps/side** | **-0.11** |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 5.2% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year | -0.13% / 0.53% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 58% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.00 | 0.02 | 0.04 | -0.04 | -0.13 | 0.17 | 0.02 | 0.00 | 0.03 | 0.00 | -0.13 | -0.02 | -0.12 | 0.07 | 0.08 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | -0.03 | -1.37% | 1.13% | 8.9% |
| 2 | -0.11 | 0.10 | -0.47% | 0.65% | 5.2% |
| 5 | -0.32 | -0.13 | -1.31% | 0.55% | 4.4% |
| 10 | -0.40 | -0.21 | -1.55% | 0.48% | 3.8% |
| 20 | -0.32 | -0.14 | -1.16% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.04 | -0.07 | -0.05 | -0.07 | -0.14 | -0.10 | -0.16 | -0.01 | -0.01 | -0.05 | -0.24 | -0.15 | -0.00 | -0.11 | -0.10 | -0.15 | -0.07 | -0.02 | -0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.51 | -2.12 | -2.34 |
| 2013 | -3.92 | -1.70 | -1.88 |
| 2014 | 0.34 | 0.10 | -0.12 |
| 2015 | -0.01 | 0.97 | 0.80 |
| 2016 | -0.28 | 1.25 | 1.03 |
| 2017 | -0.02 | 0.09 | -0.19 |
| 2018 | 1.05 | 0.53 | 0.28 |
| 2019 | 0.19 | 0.85 | 0.66 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.25 | -0.16 |
