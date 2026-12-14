# dx_analyst_down_drift__h10_z

Minus the number of brokers downgrading (Benzinga analyst headlines, 15:30 rule) when the previous session's residual was within 2 sigma and no earnings release was known that session or the one before; linear decay over h sessions [h=10, z].

Family D, catalogue idea AN1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -1.83 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, best half-life | 0.81 |
| **Sharpe, net of 5 bps/side** | **-0.60** |
| Sharpe, net, traded one session later | -1.02 |
| Sharpe, net of the cost model ($100M) | -1.92 |
| annual return, net of 5 bps | -1.45% |
| daily turnover | 25.1% |
| cost-model cost a year | 6.37% |
| long leg / short leg excess return a year | -0.08% / 2.04% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.07 | 0.04 | -0.01 | 0.08 | 0.01 | 0.18 | 0.04 | 0.14 | -0.11 | -0.09 | -0.09 | -0.08 | -0.09 | 0.08 | 0.09 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | 0.81 | -1.45% | 3.17% | 25.1% |
| 2 | -0.62 | 0.49 | -1.36% | 2.20% | 17.5% |
| 5 | -0.65 | 0.25 | -1.31% | 1.55% | 12.3% |
| 10 | -0.73 | 0.01 | -1.31% | 1.08% | 8.6% |
| 20 | -0.73 | -0.14 | -1.23% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.25 | -0.33 | -0.30 | -0.27 | -0.24 | -0.18 | -0.19 | -0.29 | -0.28 | -0.26 | -0.27 | -0.34 | -0.16 | -0.15 | -0.23 | -0.29 | -0.30 | -0.41 | -0.49 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.40 | 0.91 | -0.49 |
| 2013 | 0.47 | 2.38 | 0.81 |
| 2014 | -0.43 | 1.65 | 0.26 |
| 2015 | -1.04 | 1.80 | 0.54 |
| 2016 | -0.95 | -1.18 | -2.58 |
| 2017 | 0.27 | 0.76 | -0.67 |
| 2018 | -0.32 | -0.28 | -1.74 |
| 2019 | 0.07 | 0.47 | -0.93 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.43 | -0.35 |
