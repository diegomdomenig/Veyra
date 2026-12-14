# dx_jump_overnight_beta__w126_z

Jump beta: 5-minute beta on SPY over SPY jump buckets (to 15:30) in the last W sessions [W=126, z].

Family D, catalogue idea M3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.21 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.38 |
| Sharpe, gross, best half-life | -0.26 |
| **Sharpe, net of 5 bps/side** | **-0.53** |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -1.25% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year | -0.44% / -0.21% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 95% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.15 | 0.16 | -0.10 | 0.00 | 0.23 | 0.27 | -0.04 | 0.23 | -0.14 | -0.18 | -0.11 | -0.12 | -0.20 | 0.13 | 0.21 | -0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | -0.38 | -2.12% | 0.95% | 7.6% |
| 2 | -0.70 | -0.35 | -1.71% | 0.61% | 4.8% |
| 5 | -0.65 | -0.35 | -1.58% | 0.49% | 3.9% |
| 10 | -0.60 | -0.32 | -1.43% | 0.42% | 3.3% |
| 20 | -0.53 | -0.26 | -1.25% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.04 | -0.03 | -0.04 | -0.07 | -0.05 | -0.02 | -0.03 | -0.02 | -0.03 | -0.00 | -0.01 | -0.02 | -0.00 | -0.00 | -0.01 | -0.01 | -0.02 | -0.02 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.34 | 0.45 | 0.09 |
| 2013 | -0.34 | -0.77 | -1.12 |
| 2014 | 0.12 | 0.08 | -0.24 |
| 2015 | 0.05 | -0.21 | -0.46 |
| 2016 | -0.55 | -2.28 | -2.51 |
| 2017 | 0.39 | 0.60 | 0.40 |
| 2018 | 0.37 | 0.85 | 0.63 |
| 2019 | 0.02 | -0.72 | -1.05 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | 0.02 | 0.28 |
