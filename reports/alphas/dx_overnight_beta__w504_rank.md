# dx_overnight_beta__w504_rank

Beta of overnight returns on the market's overnight return over W sessions [W=504, rank].

Family D, catalogue idea M3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.04 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.40 |
| Sharpe, gross, best half-life | -0.45 |
| **Sharpe, net of 5 bps/side** | **-0.69** |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -1.52% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.41% |
| long leg / short leg excess return a year | -0.62% / -0.37% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.14 | -0.16 | -0.01 | 0.06 | 0.16 | 0.03 | 0.02 | 0.17 | -0.11 | 0.02 | -0.03 | 0.07 | -0.01 | 0.05 | 0.14 | -1.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | -0.40 | -1.66% | 0.53% | 4.2% |
| 2 | -0.70 | -0.43 | -1.54% | 0.34% | 2.7% |
| 5 | -0.69 | -0.44 | -1.52% | 0.30% | 2.3% |
| 10 | -0.69 | -0.45 | -1.52% | 0.27% | 2.2% |
| 20 | -0.70 | -0.47 | -1.55% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.18 | -0.18 | -0.18 | -0.19 | -0.20 | -0.20 | -0.21 | -0.22 | -0.22 | -0.23 | -0.25 | -0.25 | -0.24 | -0.24 | -0.24 | -0.25 | -0.25 | -0.26 | -0.25 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.57 | 2.37 | 2.05 |
| 2013 | 0.22 | 0.29 | -0.00 |
| 2014 | -0.62 | -1.26 | -1.50 |
| 2015 | -0.34 | -0.49 | -0.71 |
| 2016 | -0.15 | -1.39 | -1.58 |
| 2017 | 0.55 | 0.55 | 0.27 |
| 2018 | -0.94 | -2.14 | -2.40 |
| 2019 | -0.59 | -0.41 | -0.61 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.20 | -0.29 |
