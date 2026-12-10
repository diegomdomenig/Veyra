# mom_ind_12_1

Industry 12-1 month return (equal-weighted members).

Family C, catalogue idea C3; neutralisation: market+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0078 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 2.98 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, best half-life | 0.46 |
| **Sharpe, net of 5 bps/side** | **0.26** |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 1.06% |
| daily turnover | 4.7% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year | 1.15% / 0.75% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.14 | 0.11 | 0.01 | 0.05 | 0.03 | 0.71 | 0.02 | 0.31 | 0.00 | -0.20 | -0.24 | -0.25 | -0.22 | 0.14 | 0.55 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 0.50 | 0.44% | 1.34% | 10.6% |
| 2 | 0.26 | 0.46 | 1.06% | 0.59% | 4.7% |
| 5 | 0.24 | 0.41 | 1.00% | 0.41% | 3.3% |
| 10 | 0.20 | 0.34 | 0.82% | 0.34% | 2.7% |
| 20 | 0.13 | 0.27 | 0.55% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.78 | 0.74 | 0.73 | 0.69 | 0.71 | 0.72 | 0.68 | 0.68 | 0.62 | 0.64 | 0.63 | 0.60 | 0.66 | 0.64 | 0.62 | 0.60 | 0.56 | 0.55 | 0.54 | 0.55 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.19 | 1.39 | 1.15 |
| 2013 | 0.85 | 1.26 | 0.96 |
| 2014 | 0.31 | 0.33 | 0.09 |
| 2015 | 1.26 | 0.88 | 0.73 |
| 2016 | -0.11 | -0.74 | -0.97 |
| 2017 | 0.45 | -0.27 | -0.46 |
| 2018 | 1.10 | 0.49 | 0.25 |
| 2019 | 1.19 | 0.72 | 0.55 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.83 | 0.93 |
