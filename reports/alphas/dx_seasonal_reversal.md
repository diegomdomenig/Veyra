# dx_seasonal_reversal

Minus the mean other-months return (the coming 252-session year minus its first 21 sessions) over years 2..K ago [last year=10, rank].

Family D, catalogue idea C3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.54 |
| IC t-stat (Newey-West, 10 lags) | -1.42 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, best half-life | -0.02 |
| **Sharpe, net of 5 bps/side** | **-0.39** |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.74% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year | -0.28% / 0.25% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.08 | -0.05 | 0.03 | -0.06 | -0.14 | -0.27 | -0.02 | -0.59 | 0.05 | 0.19 | 0.40 | 0.16 | 0.40 | -0.21 | 0.53 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | 0.17 | -1.32% | 1.39% | 11.0% |
| 2 | -0.41 | 0.06 | -0.77% | 0.64% | 5.1% |
| 5 | -0.39 | -0.02 | -0.74% | 0.46% | 3.6% |
| 10 | -0.43 | -0.11 | -0.81% | 0.36% | 2.8% |
| 20 | -0.49 | -0.20 | -0.91% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.23 | -0.26 | -0.28 | -0.31 | -0.30 | -0.30 | -0.32 | -0.33 | -0.33 | -0.36 | -0.37 | -0.37 | -0.36 | -0.37 | -0.38 | -0.40 | -0.44 | -0.44 | -0.46 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.03 | 0.38 | -0.03 |
| 2013 | 0.86 | 2.38 | 1.89 |
| 2014 | 0.16 | 0.52 | 0.07 |
| 2015 | -0.22 | -0.83 | -1.22 |
| 2016 | 0.41 | 1.80 | 1.49 |
| 2017 | -0.72 | -1.74 | -2.20 |
| 2018 | -0.78 | -0.62 | -0.98 |
| 2019 | -1.24 | -1.67 | -1.95 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.25 | -0.13 |
