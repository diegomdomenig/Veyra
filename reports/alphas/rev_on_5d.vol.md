# rev_on_5d.vol

Minus the 5-session overnight return (expected weak).

Family A, catalogue idea A1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 0.90 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.23 |
| Sharpe, gross, best half-life | 0.07 |
| **Sharpe, net of 5 bps/side** | **-0.84** |
| Sharpe, net, traded one session later | -0.81 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | -1.56% |
| daily turnover | 11.4% |
| cost-model cost a year | 1.56% |
| long leg / short leg excess return a year | 0.40% / -0.27% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.18 | -0.09 | -0.04 | -0.06 | -0.04 | -0.62 | -0.15 | -0.31 | -0.04 | 0.23 | 0.24 | 0.22 | 0.24 | -0.16 | 0.47 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.27 | -0.23 | -7.70% | 7.12% | 56.5% |
| 2 | -2.84 | -0.04 | -4.28% | 3.97% | 31.5% |
| 5 | -1.85 | 0.06 | -2.92% | 2.77% | 22.0% |
| 10 | -1.26 | 0.09 | -2.12% | 2.02% | 16.0% |
| 20 | -0.84 | 0.07 | -1.56% | 1.44% | 11.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | -0.04 | -0.02 | 0.00 | -0.02 | -0.03 | -0.07 | -0.06 | -0.05 | -0.03 | -0.25 | -0.27 | -0.27 | -0.27 | -0.32 | -0.00 | 0.06 | 0.17 | 0.15 | 0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.11 | 1.80 | 0.51 |
| 2013 | 0.40 | -1.78 | -3.04 |
| 2014 | 0.21 | -0.32 | -1.39 |
| 2015 | -0.25 | -2.01 | -2.62 |
| 2016 | 0.45 | 2.25 | 1.29 |
| 2017 | 0.21 | -0.19 | -1.06 |
| 2018 | 0.54 | 1.31 | 0.38 |
| 2019 | -0.53 | 0.34 | -0.55 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.15 | 0.23 |
