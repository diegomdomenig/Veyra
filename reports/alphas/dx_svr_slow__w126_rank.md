# dx_svr_slow__w126_rank

Minus the 126-session mean of FINRA SVR, residual on the mean TRF share of volume (persistent level of short-sale flow) [w=126, rank].

Family D, catalogue idea S1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 1.72 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 1.27 |
| Sharpe, gross, best half-life | 1.28 |
| **Sharpe, net of 5 bps/side** | **0.87** |
| Sharpe, net, traded one session later | 0.87 |
| Sharpe, net of the cost model ($100M) | 0.82 |
| annual return, net of 5 bps | 1.18% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.36% |
| long leg / short leg excess return a year | 1.13% / 0.62% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.04 | -0.00 | 0.07 | -0.04 | -0.11 | 0.19 | -0.11 | 0.14 | 0.06 | -0.12 | 0.03 | -0.01 | 0.12 | 0.02 | 0.11 | 0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.79 | 1.27 | 1.08% | 0.40% | 3.2% |
| 2 | 0.87 | 1.28 | 1.18% | 0.30% | 2.4% |
| 5 | 0.86 | 1.25 | 1.16% | 0.27% | 2.1% |
| 10 | 0.84 | 1.22 | 1.12% | 0.25% | 2.0% |
| 20 | 0.80 | 1.17 | 1.06% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.16 | 0.16 | 0.15 | 0.15 | 0.15 | 0.16 | 0.15 | 0.15 | 0.14 | 0.15 | 0.14 | 0.14 | 0.15 | 0.14 | 0.14 | 0.13 | 0.12 | 0.11 | 0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.36 | 1.90 | 1.45 |
| 2013 | 0.12 | 0.83 | 0.35 |
| 2014 | 0.55 | 2.44 | 2.01 |
| 2015 | 0.29 | 1.97 | 1.55 |
| 2016 | 0.26 | 0.68 | 0.35 |
| 2017 | 0.35 | 2.91 | 2.48 |
| 2018 | -0.50 | -0.47 | -0.85 |
| 2019 | -0.05 | 0.50 | 0.10 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.23 | 0.24 |
