# amihud_chg.vol

Change in Amihud illiquidity, 21 over 252 sessions.

Family G, catalogue idea G9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0046 |
| IC information ratio, annualised | -0.99 |
| IC t-stat (Newey-West, 10 lags) | -2.63 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, best half-life | -0.12 |
| **Sharpe, net of 5 bps/side** | **-0.44** |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -1.08% |
| daily turnover | 4.3% |
| cost-model cost a year | 0.58% |
| long leg / short leg excess return a year | 0.27% / -0.64% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.22 | -0.19 | 0.02 | -0.02 | -0.12 | -0.79 | -0.04 | -0.35 | -0.18 | 0.27 | 0.28 | 0.29 | 0.29 | -0.20 | 0.81 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.34 | -0.16 | -2.79% | 2.20% | 17.5% |
| 2 | -0.69 | -0.05 | -1.46% | 1.10% | 8.7% |
| 5 | -0.56 | -0.07 | -1.23% | 0.83% | 6.6% |
| 10 | -0.49 | -0.10 | -1.14% | 0.67% | 5.3% |
| 20 | -0.44 | -0.12 | -1.08% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.46 | -0.34 | -0.36 | -0.37 | -0.39 | -0.40 | -0.39 | -0.43 | -0.43 | -0.46 | -0.46 | -0.46 | -0.47 | -0.50 | -0.52 | -0.55 | -0.55 | -0.57 | -0.57 | -0.60 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.59 | -0.23 | -0.57 |
| 2013 | -0.44 | -0.30 | -0.82 |
| 2014 | -0.82 | -0.70 | -1.22 |
| 2015 | -1.31 | -1.25 | -1.52 |
| 2016 | 0.55 | 1.64 | 1.34 |
| 2017 | -0.25 | -0.39 | -0.78 |
| 2018 | -0.52 | -0.75 | -1.08 |
| 2019 | -0.31 | 0.45 | 0.24 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | -0.54 | -0.49 |
