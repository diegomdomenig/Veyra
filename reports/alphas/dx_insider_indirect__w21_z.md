# dx_insider_indirect__w21_z

Net open-market purchases (P - S value, no plan flag) through indirectly held accounts (family, trusts, foundations) over the last w sessions, over market cap [w=21, z].

Family D, catalogue idea IN10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.39 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, best half-life | -0.46 |
| **Sharpe, net of 5 bps/side** | **-0.81** |
| Sharpe, net, traded one session later | -0.77 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -1.95% |
| daily turnover | 4.6% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year | -0.31% / -0.78% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.10 | -0.08 | -0.02 | -0.04 | -0.11 | -0.43 | -0.03 | -0.19 | 0.01 | 0.13 | 0.25 | 0.16 | 0.24 | -0.11 | 0.25 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.21 | -0.26 | -3.53% | 2.53% | 20.1% |
| 2 | -1.08 | -0.46 | -3.04% | 1.49% | 11.8% |
| 5 | -1.07 | -0.56 | -2.86% | 1.10% | 8.7% |
| 10 | -1.03 | -0.61 | -2.61% | 0.82% | 6.5% |
| 20 | -0.81 | -0.46 | -1.95% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.11 | 0.04 | 0.03 | 0.03 | 0.00 | 0.01 | 0.05 | -0.02 | -0.00 | -0.03 | -0.04 | -0.13 | -0.19 | -0.08 | -0.18 | -0.18 | -0.19 | -0.17 | -0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.62 | -0.10 | -0.44 |
| 2013 | 0.01 | -1.25 | -1.66 |
| 2014 | -1.11 | -0.64 | -0.99 |
| 2015 | 0.13 | -1.73 | -2.03 |
| 2016 | -0.50 | 1.92 | 1.58 |
| 2017 | 0.10 | -2.38 | -2.77 |
| 2018 | 0.86 | -0.64 | -1.01 |
| 2019 | 0.50 | 0.54 | 0.24 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.25 | 0.07 |
