# dx_seasonal_reversal__k5_z

Minus the mean other-months return (the coming 252-session year minus its first 21 sessions) over years 2..K ago [last year=5, z].

Family D, catalogue idea C3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0054 |
| IC information ratio, annualised | -1.28 |
| IC t-stat (Newey-West, 10 lags) | -3.49 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, best half-life | -0.28 |
| **Sharpe, net of 5 bps/side** | **-0.52** |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -1.51% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year | -1.29% / 0.48% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 95% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.13 | -0.04 | 0.03 | -0.09 | -0.14 | -0.37 | -0.03 | -0.74 | 0.05 | 0.21 | 0.39 | 0.23 | 0.40 | -0.22 | 0.72 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | -0.18 | -2.04% | 1.27% | 10.1% |
| 2 | -0.53 | -0.24 | -1.55% | 0.61% | 4.8% |
| 5 | -0.52 | -0.28 | -1.51% | 0.44% | 3.5% |
| 10 | -0.54 | -0.33 | -1.55% | 0.36% | 2.9% |
| 20 | -0.56 | -0.37 | -1.62% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.54 | -0.55 | -0.56 | -0.60 | -0.62 | -0.59 | -0.61 | -0.62 | -0.61 | -0.63 | -0.63 | -0.63 | -0.63 | -0.63 | -0.66 | -0.68 | -0.68 | -0.70 | -0.70 | -0.71 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.29 | 0.86 | 0.54 |
| 2013 | 0.26 | 1.33 | 0.99 |
| 2014 | -0.16 | -0.63 | -0.93 |
| 2015 | -0.77 | -1.00 | -1.23 |
| 2016 | -0.18 | 0.93 | 0.76 |
| 2017 | -0.97 | -1.49 | -1.78 |
| 2018 | -0.68 | -0.50 | -0.75 |
| 2019 | -1.54 | -1.60 | -1.79 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.46 | -0.56 | -0.64 |
