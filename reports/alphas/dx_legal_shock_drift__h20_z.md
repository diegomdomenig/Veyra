# dx_legal_shock_drift__h20_z

Legal shocks: -1 after a session with a material (>= 2) Jev legal article pointing down and a market-model residual below -2%; linear decay over h sessions [h=20, z].

Family D, catalogue idea NW8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -0.35 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, best half-life | 0.70 |
| **Sharpe, net of 5 bps/side** | **0.54** |
| Sharpe, net, traded one session later | 0.57 |
| Sharpe, net of the cost model ($100M) | 0.45 |
| annual return, net of 5 bps | 2.06% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year | 0.21% / 2.45% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 9% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | -0.04 | 0.04 | -0.06 | -0.09 | 0.15 | 0.01 | 0.08 | 0.05 | 0.07 | -0.09 | -0.03 | -0.07 | 0.03 | 0.06 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | -0.05 | -0.51% | 0.40% | 3.1% |
| 2 | 0.54 | 0.70 | 2.16% | 0.42% | 3.4% |
| 5 | 0.54 | 0.70 | 2.06% | 0.38% | 3.0% |
| 10 | 0.48 | 0.64 | 1.75% | 0.35% | 2.8% |
| 20 | 0.40 | 0.56 | 1.40% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | 0.91 | 0.88 | 0.46 | 0.16 | 0.08 | 0.53 | 0.61 | 1.04 | 0.43 | 0.80 | 0.21 | 0.18 | 0.59 | 0.10 | 0.95 | 0.73 | 0.31 | 0.63 | 0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 8.51 | 1.05 | 0.92 |
| 2013 | nan | 0.77 | 0.64 |
| 2014 | -1.77 | 0.51 | 0.31 |
| 2015 | -0.09 | -0.24 | -0.40 |
| 2016 | -1.03 | 0.95 | 0.77 |
| 2017 | -11.71 | -0.25 | -0.40 |
| 2018 | 1.35 | 2.07 | 1.83 |
| 2019 | -0.34 | 1.09 | 0.93 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.95 | -0.24 | -0.21 |
