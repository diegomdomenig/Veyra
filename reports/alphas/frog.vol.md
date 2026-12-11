# frog.vol

12-1 momentum, favouring paths of many small moves (frog in the pan).

Family C, catalogue idea C8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0094 |
| IC information ratio, annualised | 1.58 |
| IC t-stat (Newey-West, 10 lags) | 4.51 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, best half-life | 0.45 |
| **Sharpe, net of 5 bps/side** | **0.15** |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 4.2% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year | 1.07% / 0.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.08 | 0.16 | 0.03 | -0.01 | -0.01 | 0.85 | 0.00 | 0.30 | 0.09 | -0.26 | -0.21 | -0.25 | -0.21 | 0.14 | 0.78 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.57 | -0.45% | 1.64% | 13.0% |
| 2 | 0.12 | 0.51 | 0.30% | 0.75% | 6.0% |
| 5 | 0.15 | 0.45 | 0.38% | 0.54% | 4.2% |
| 10 | 0.14 | 0.40 | 0.36% | 0.43% | 3.4% |
| 20 | 0.13 | 0.36 | 0.33% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.94 | 0.93 | 0.87 | 0.86 | 0.84 | 0.84 | 0.81 | 0.83 | 0.80 | 0.77 | 0.75 | 0.78 | 0.80 | 0.75 | 0.77 | 0.77 | 0.78 | 0.77 | 0.77 | 0.74 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.80 | 0.49 | 0.06 |
| 2013 | 0.76 | 0.22 | -0.21 |
| 2014 | 1.01 | 0.85 | 0.46 |
| 2015 | 1.71 | 1.43 | 1.14 |
| 2016 | -0.17 | -0.80 | -1.19 |
| 2017 | 1.43 | 1.20 | 0.89 |
| 2018 | 1.43 | 0.74 | 0.51 |
| 2019 | 0.55 | -0.26 | -0.48 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.76 | 1.06 | 1.03 |
