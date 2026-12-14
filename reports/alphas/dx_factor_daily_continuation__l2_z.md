# dx_factor_daily_continuation__l2_z

Style-factor part of the last L sessions' return (continues) minus the stock-specific part (reverts) [L=2, z].

Family D, catalogue idea X2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0077 |
| IC information ratio, annualised | 2.23 |
| IC t-stat (Newey-West, 10 lags) | 4.98 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.21 |
| Sharpe, gross, best half-life | 0.50 |
| **Sharpe, net of 5 bps/side** | **-0.38** |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | -1.14% |
| daily turnover | 19.1% |
| cost-model cost a year | 4.25% |
| long leg / short leg excess return a year | 0.69% / 0.82% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.30 | 0.09 | -0.16 | -0.06 | 0.14 | -0.35 | -0.44 | -0.12 | -0.19 | 0.15 | 0.23 | 0.10 | 0.20 | -0.09 | 0.43 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.85 | 1.21 | -9.71% | 12.52% | 99.3% |
| 2 | -1.69 | 1.02 | -4.38% | 6.78% | 53.8% |
| 5 | -0.81 | 0.96 | -2.17% | 4.50% | 35.7% |
| 10 | -0.46 | 0.80 | -1.29% | 3.26% | 25.9% |
| 20 | -0.38 | 0.50 | -1.14% | 2.41% | 19.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.77 | 0.11 | 0.05 | 0.03 | -0.02 | 0.13 | 0.32 | 0.22 | -0.01 | -0.19 | -0.13 | 0.05 | -0.01 | -0.08 | -0.07 | 0.10 | -0.03 | -0.10 | -0.16 | -0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.73 | 2.71 | 1.72 |
| 2013 | 0.64 | 1.19 | 0.13 |
| 2014 | 1.06 | -0.53 | -1.33 |
| 2015 | 1.28 | -0.60 | -1.41 |
| 2016 | 0.42 | 2.10 | 1.29 |
| 2017 | 0.48 | 0.05 | -0.92 |
| 2018 | 0.91 | -0.73 | -1.57 |
| 2019 | 0.60 | 0.26 | -0.64 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 0.61 | 1.13 |
