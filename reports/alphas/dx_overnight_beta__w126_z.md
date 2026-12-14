# dx_overnight_beta__w126_z

Beta of overnight returns on the market's overnight return over W sessions [W=126, z].

Family D, catalogue idea M3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.23 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.32 |
| Sharpe, gross, best half-life | -0.30 |
| **Sharpe, net of 5 bps/side** | **-0.51** |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -1.45% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year | -0.55% / -0.33% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.25 | -0.23 | 0.03 | -0.06 | 0.09 | -0.08 | -0.05 | 0.04 | -0.08 | 0.08 | 0.08 | 0.18 | 0.08 | -0.09 | 0.20 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | -0.32 | -2.10% | 0.96% | 7.6% |
| 2 | -0.56 | -0.27 | -1.58% | 0.57% | 4.5% |
| 5 | -0.52 | -0.27 | -1.49% | 0.46% | 3.7% |
| 10 | -0.52 | -0.28 | -1.46% | 0.40% | 3.2% |
| 20 | -0.51 | -0.30 | -1.45% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.04 | -0.03 | -0.05 | -0.05 | -0.03 | -0.04 | -0.05 | -0.06 | -0.06 | -0.06 | -0.08 | -0.09 | -0.09 | -0.09 | -0.08 | -0.08 | -0.11 | -0.12 | -0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.04 | 0.23 | -0.01 |
| 2013 | 0.40 | 0.43 | 0.09 |
| 2014 | -0.26 | -1.24 | -1.53 |
| 2015 | 0.06 | -0.35 | -0.56 |
| 2016 | 0.30 | 0.42 | 0.25 |
| 2017 | -0.15 | -1.35 | -1.57 |
| 2018 | -0.42 | -1.14 | -1.40 |
| 2019 | -0.14 | 0.13 | -0.03 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.15 | 0.01 |
