# dx_ftd_constraint__n21_z

Minus fails-to-deliver over shares outstanding (latest SEC publication, mean over its settlement dates), 21-session mean [n=21, z].

Family D, catalogue idea S7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.35 |
| IC t-stat (Newey-West, 10 lags) | -1.03 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, best half-life | 0.70 |
| **Sharpe, net of 5 bps/side** | **0.37** |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 0.94% |
| daily turnover | 4.6% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year | 0.29% / 1.47% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.03 | -0.15 | 0.23 | 0.08 | -0.36 | 0.09 | -0.02 | 0.12 | 0.15 | -0.02 | -0.01 | 0.19 | -0.00 | -0.01 | 0.24 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 0.60 | 0.27% | 0.97% | 7.7% |
| 2 | 0.27 | 0.70 | 0.67% | 0.81% | 6.5% |
| 5 | 0.35 | 0.73 | 0.87% | 0.70% | 5.6% |
| 10 | 0.37 | 0.70 | 0.94% | 0.58% | 4.6% |
| 20 | 0.36 | 0.65 | 0.94% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.15 | -0.15 | -0.14 | -0.14 | -0.13 | -0.12 | -0.11 | -0.09 | -0.08 | -0.09 | -0.08 | -0.09 | -0.10 | -0.12 | -0.12 | -0.12 | -0.12 | -0.11 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.68 | -0.11 | -0.39 |
| 2013 | -0.39 | -0.26 | -0.60 |
| 2014 | 0.00 | 2.48 | 2.16 |
| 2015 | -0.25 | 2.10 | 1.77 |
| 2016 | 0.41 | -0.41 | -0.70 |
| 2017 | 0.11 | 0.94 | 0.59 |
| 2018 | -0.52 | 0.44 | 0.01 |
| 2019 | 0.06 | 0.68 | 0.33 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.11 | -0.05 |
