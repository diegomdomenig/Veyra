# dx_dark_inst_shock

Jump in the non-retail TRF share of volume (to 15:30): S-session mean minus the 63-session mean before [S=2, rank].

Family D, catalogue idea M12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 2.81 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, best half-life | 0.65 |
| **Sharpe, net of 5 bps/side** | **-0.85** |
| Sharpe, net, traded one session later | -0.93 |
| Sharpe, net of the cost model ($100M) | -1.22 |
| annual return, net of 5 bps | -1.13% |
| daily turnover | 13.8% |
| cost-model cost a year | 2.25% |
| long leg / short leg excess return a year | 0.78% / 0.09% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.26 | -0.20 | -0.08 | 0.06 | -0.02 | 0.04 | -0.02 | 0.01 | -0.02 | 0.13 | 0.01 | 0.00 | -0.03 | -0.00 | -0.04 | 0.09 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.35 | 0.96 | -8.40% | 9.25% | 73.4% |
| 2 | -3.38 | 0.87 | -4.08% | 4.88% | 38.7% |
| 5 | -1.95 | 0.79 | -2.42% | 3.15% | 25.0% |
| 10 | -1.24 | 0.74 | -1.58% | 2.28% | 18.1% |
| 20 | -0.85 | 0.65 | -1.13% | 1.74% | 13.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | -0.06 | -0.05 | -0.11 | -0.09 | -0.06 | -0.06 | 0.01 | 0.02 | 0.01 | 0.07 | 0.06 | -0.02 | -0.02 | 0.01 | 0.01 | -0.07 | -0.02 | 0.12 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.28 | -0.68 | -2.09 |
| 2013 | 0.58 | 2.24 | 0.64 |
| 2014 | 0.31 | 1.29 | -0.24 |
| 2015 | 0.14 | 1.08 | -0.38 |
| 2016 | -0.26 | 0.42 | -0.99 |
| 2017 | 0.01 | 0.03 | -1.65 |
| 2018 | -0.10 | 0.41 | -1.20 |
| 2019 | 0.75 | 0.55 | -0.82 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.28 | 0.29 |
