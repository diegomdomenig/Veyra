# mom_ind_1m

Industry 1-month return (industries continue at 1 month).

Family C, catalogue idea C3; neutralisation: market+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -0.39 |
| IC t-stat (Newey-West, 10 lags) | -1.22 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, best half-life | 0.12 |
| **Sharpe, net of 5 bps/side** | **-0.14** |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | -0.59% |
| daily turnover | 6.5% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year | -0.17% / 0.65% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.21 | -0.02 | 0.03 | 0.03 | 0.44 | 0.22 | 0.24 | 0.02 | -0.17 | 0.25 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.22 | -0.10 | -4.56% | 3.93% | 31.2% |
| 2 | -0.71 | -0.17 | -2.64% | 1.78% | 14.1% |
| 5 | -0.55 | -0.14 | -2.08% | 1.29% | 10.2% |
| 10 | -0.36 | -0.04 | -1.43% | 1.03% | 8.2% |
| 20 | -0.14 | 0.12 | -0.59% | 0.82% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.28 | -0.21 | -0.36 | -0.34 | -0.25 | -0.18 | -0.10 | -0.18 | -0.19 | -0.15 | -0.16 | -0.10 | -0.05 | -0.08 | -0.04 | -0.07 | 0.06 | 0.17 | 0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.49 | -0.55 | -0.85 |
| 2013 | 0.67 | 1.53 | 1.19 |
| 2014 | -0.03 | 1.45 | 1.25 |
| 2015 | -0.98 | -0.09 | -0.32 |
| 2016 | -1.29 | -0.62 | -0.89 |
| 2017 | -0.36 | -0.01 | -0.26 |
| 2018 | 0.27 | -0.29 | -0.58 |
| 2019 | -1.12 | -0.56 | -0.83 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.43 | -0.28 |
