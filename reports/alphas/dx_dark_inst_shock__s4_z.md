# dx_dark_inst_shock__s4_z

Jump in the non-retail TRF share of volume (to 15:30): S-session mean minus the 63-session mean before [S=4, z].

Family D, catalogue idea M12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.16 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.14 |
| Sharpe, gross, best half-life | 0.83 |
| **Sharpe, net of 5 bps/side** | **-0.33** |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 10.5% |
| cost-model cost a year | 1.69% |
| long leg / short leg excess return a year | 1.03% / 0.12% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.29 | -0.24 | -0.14 | 0.09 | -0.01 | -0.03 | -0.02 | 0.04 | 0.01 | 0.18 | 0.01 | -0.00 | -0.01 | 0.02 | -0.04 | 0.11 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.23 | 1.14 | -5.29% | 6.47% | 51.3% |
| 2 | -2.06 | 0.89 | -2.60% | 3.47% | 27.5% |
| 5 | -1.13 | 0.85 | -1.45% | 2.30% | 18.3% |
| 10 | -0.63 | 0.85 | -0.83% | 1.70% | 13.5% |
| 20 | -0.33 | 0.83 | -0.45% | 1.33% | 10.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | -0.09 | -0.11 | -0.09 | -0.08 | -0.04 | 0.01 | 0.01 | 0.05 | 0.06 | 0.03 | 0.04 | 0.00 | 0.00 | -0.05 | -0.04 | 0.02 | -0.02 | 0.03 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.21 | -0.24 | -1.31 |
| 2013 | 0.55 | 2.05 | 0.81 |
| 2014 | 0.21 | 1.94 | 0.74 |
| 2015 | -0.13 | 1.25 | 0.17 |
| 2016 | -0.48 | 0.68 | -0.41 |
| 2017 | -0.06 | 0.30 | -1.00 |
| 2018 | -0.04 | 0.12 | -1.12 |
| 2019 | 0.44 | 0.64 | -0.43 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.13 | 0.15 |
