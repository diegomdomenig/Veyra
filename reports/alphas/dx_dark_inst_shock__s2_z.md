# dx_dark_inst_shock__s2_z

Jump in the non-retail TRF share of volume (to 15:30): S-session mean minus the 63-session mean before [S=2, z].

Family D, catalogue idea M12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.63 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.37 |
| Sharpe, gross, best half-life | 0.85 |
| **Sharpe, net of 5 bps/side** | **-0.55** |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 13.2% |
| cost-model cost a year | 2.20% |
| long leg / short leg excess return a year | 1.10% / 0.09% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.30 | -0.24 | -0.13 | 0.10 | -0.01 | -0.03 | -0.02 | 0.02 | 0.01 | 0.17 | 0.01 | -0.00 | -0.02 | 0.02 | -0.04 | 0.11 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.80 | 1.37 | -8.49% | 9.95% | 79.0% |
| 2 | -2.96 | 1.06 | -3.76% | 4.86% | 38.6% |
| 5 | -1.59 | 0.97 | -2.05% | 3.05% | 24.2% |
| 10 | -0.92 | 0.92 | -1.22% | 2.18% | 17.3% |
| 20 | -0.55 | 0.85 | -0.75% | 1.67% | 13.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | -0.08 | -0.07 | -0.13 | -0.12 | -0.07 | -0.06 | 0.00 | 0.03 | 0.00 | 0.05 | 0.05 | -0.04 | -0.03 | -0.01 | -0.01 | -0.10 | -0.04 | 0.11 | 0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.27 | -0.27 | -1.54 |
| 2013 | 0.51 | 2.21 | 0.68 |
| 2014 | 0.33 | 1.94 | 0.49 |
| 2015 | 0.07 | 1.13 | -0.18 |
| 2016 | -0.26 | 0.68 | -0.66 |
| 2017 | 0.00 | 0.26 | -1.34 |
| 2018 | -0.07 | 0.20 | -1.32 |
| 2019 | 0.74 | 0.81 | -0.45 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.28 | 0.25 |
