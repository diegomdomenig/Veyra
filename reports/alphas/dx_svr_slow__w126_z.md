# dx_svr_slow__w126_z

Minus the 126-session mean of FINRA SVR, residual on the mean TRF share of volume (persistent level of short-sale flow) [w=126, z].

Family D, catalogue idea S1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 1.79 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 1.20 |
| Sharpe, gross, best half-life | 1.20 |
| **Sharpe, net of 5 bps/side** | **0.82** |
| Sharpe, net, traded one session later | 0.81 |
| Sharpe, net of the cost model ($100M) | 0.77 |
| annual return, net of 5 bps | 1.17% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.37% |
| long leg / short leg excess return a year | 1.09% / 0.66% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | 0.01 | 0.07 | -0.05 | -0.09 | 0.20 | -0.11 | 0.15 | 0.05 | -0.13 | 0.04 | -0.03 | 0.12 | 0.03 | 0.12 | 0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.75 | 1.20 | 1.08% | 0.40% | 3.2% |
| 2 | 0.82 | 1.20 | 1.17% | 0.30% | 2.4% |
| 5 | 0.81 | 1.18 | 1.15% | 0.27% | 2.2% |
| 10 | 0.79 | 1.15 | 1.12% | 0.26% | 2.0% |
| 20 | 0.76 | 1.11 | 1.07% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.17 | 0.17 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.14 | 0.14 | 0.13 | 0.12 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.43 | 1.88 | 1.46 |
| 2013 | 0.13 | 0.71 | 0.24 |
| 2014 | 0.53 | 2.30 | 1.90 |
| 2015 | 0.31 | 1.90 | 1.49 |
| 2016 | 0.28 | 0.61 | 0.29 |
| 2017 | 0.32 | 2.74 | 2.33 |
| 2018 | -0.51 | -0.60 | -0.95 |
| 2019 | -0.05 | 0.58 | 0.19 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.24 | 0.23 |
