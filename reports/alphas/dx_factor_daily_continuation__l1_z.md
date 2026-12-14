# dx_factor_daily_continuation__l1_z

Style-factor part of the last L sessions' return (continues) minus the stock-specific part (reverts) [L=1, z].

Family D, catalogue idea X2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0103 |
| IC information ratio, annualised | 3.01 |
| IC t-stat (Newey-West, 10 lags) | 6.45 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.72 |
| Sharpe, gross, best half-life | 0.68 |
| **Sharpe, net of 5 bps/side** | **-0.52** |
| Sharpe, net, traded one session later | -0.84 |
| Sharpe, net of the cost model ($100M) | -1.51 |
| annual return, net of 5 bps | -1.58% |
| daily turnover | 26.8% |
| cost-model cost a year | 6.38% |
| long leg / short leg excess return a year | 1.05% / 0.99% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.29 | 0.08 | -0.16 | -0.05 | 0.14 | -0.33 | -0.46 | -0.12 | -0.18 | 0.14 | 0.22 | 0.09 | 0.19 | -0.08 | 0.41 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.66 | 1.72 | -13.94% | 17.92% | 142.2% |
| 2 | -2.28 | 1.47 | -5.95% | 9.54% | 75.7% |
| 5 | -1.14 | 1.29 | -3.09% | 6.31% | 50.1% |
| 10 | -0.67 | 1.05 | -1.89% | 4.58% | 36.4% |
| 20 | -0.52 | 0.68 | -1.58% | 3.38% | 26.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.03 | 0.12 | 0.05 | 0.05 | -0.03 | -0.05 | 0.20 | 0.26 | 0.02 | -0.07 | -0.18 | 0.05 | 0.01 | 0.01 | -0.03 | 0.02 | 0.03 | -0.06 | -0.07 | -0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.43 | 2.61 | 1.30 |
| 2013 | 0.66 | 1.38 | -0.06 |
| 2014 | 1.58 | -0.29 | -1.39 |
| 2015 | 1.61 | -0.72 | -1.85 |
| 2016 | 1.15 | 2.27 | 1.18 |
| 2017 | 0.33 | 0.27 | -1.04 |
| 2018 | 0.74 | -0.40 | -1.53 |
| 2019 | 1.72 | 0.61 | -0.61 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.78 | 1.05 | 1.36 |
