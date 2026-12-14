# dx_div_paydate_drip__k5_z

Dividend pay date: yield, long at the close before the pay date, short for the 5 sessions after it (pay date used from the session after the declaration) [k=5, z].

Family D, catalogue idea F11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.44 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, best half-life | 0.21 |
| **Sharpe, net of 5 bps/side** | **-0.74** |
| Sharpe, net, traded one session later | -0.80 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -1.20% |
| daily turnover | 10.3% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year | 0.02% / 0.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | 0.22 | -0.07 | 0.10 | 0.17 | 0.45 | -0.03 | 0.35 | -0.09 | -0.52 | -0.23 | -0.28 | -0.29 | 0.19 | 0.52 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.48 | 0.91 | -6.63% | 8.09% | 64.2% |
| 2 | -2.58 | 0.46 | -3.96% | 4.41% | 35.0% |
| 5 | -1.81 | 0.32 | -2.55% | 2.75% | 21.8% |
| 10 | -1.18 | 0.30 | -1.71% | 1.89% | 15.0% |
| 20 | -0.74 | 0.21 | -1.20% | 1.30% | 10.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.36 | 0.37 | 0.24 | 0.38 | 0.31 | 0.32 | 0.10 | -0.16 | 0.12 | -0.02 | 0.20 | 0.16 | 0.22 | 0.07 | 0.22 | 0.26 | 0.10 | -0.06 | 0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.26 | 0.72 | -0.44 |
| 2013 | 0.38 | 0.97 | -0.21 |
| 2014 | 1.12 | 0.35 | -1.00 |
| 2015 | -0.12 | 1.34 | 0.47 |
| 2016 | 0.19 | -3.39 | -4.21 |
| 2017 | -0.41 | 1.58 | 0.49 |
| 2018 | -0.14 | 0.87 | -0.01 |
| 2019 | -0.54 | 0.24 | -0.55 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.18 | -0.05 |
