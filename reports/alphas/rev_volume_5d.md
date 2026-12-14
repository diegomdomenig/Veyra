# rev_volume_5d

Industry-relative 5-session reversal, stronger on high abnormal volume.

Family A, catalogue idea G8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 1.18 |
| IC t-stat (Newey-West, 10 lags) | 2.86 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, best half-life | 0.68 |
| **Sharpe, net of 5 bps/side** | **0.05** |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 13.5% |
| cost-model cost a year | 2.36% |
| long leg / short leg excess return a year | 1.31% / 0.79% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.31 | 0.01 | -0.12 | -0.05 | 0.12 | -0.52 | -0.40 | -0.17 | -0.15 | 0.17 | 0.28 | 0.19 | 0.23 | -0.10 | 0.53 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.36 | 0.79 | -5.55% | 7.15% | 56.8% |
| 2 | -0.86 | 0.95 | -2.08% | 4.15% | 32.9% |
| 5 | -0.22 | 1.05 | -0.57% | 3.01% | 23.9% |
| 10 | 0.04 | 0.96 | 0.12% | 2.27% | 18.0% |
| 20 | 0.05 | 0.68 | 0.15% | 1.70% | 13.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.12 | 0.19 | 0.25 | 0.26 | 0.26 | 0.19 | 0.19 | 0.14 | 0.09 | 0.01 | -0.09 | -0.06 | -0.06 | -0.09 | 0.07 | 0.18 | 0.07 | -0.10 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.42 | 2.94 | 2.23 |
| 2013 | 0.77 | 1.52 | 0.64 |
| 2014 | 0.60 | -0.66 | -1.24 |
| 2015 | 0.69 | -0.89 | -1.37 |
| 2016 | 0.11 | 1.74 | 1.06 |
| 2017 | 0.87 | 0.28 | -0.41 |
| 2018 | 0.65 | -0.24 | -0.86 |
| 2019 | -0.10 | 1.73 | 1.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.34 | 0.84 |
