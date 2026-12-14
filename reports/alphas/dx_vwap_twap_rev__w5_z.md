# dx_vwap_twap_rev__w5_z

POST-HOC: minus the mean (VWAP - TWAP) / (high - low) to 15:30 over W sessions [W=5, z].

Family D, catalogue idea M11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.79 |
| IC t-stat (Newey-West, 10 lags) | 5.05 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, best half-life | 0.58 |
| **Sharpe, net of 5 bps/side** | **-0.52** |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -0.76% |
| daily turnover | 10.8% |
| cost-model cost a year | 1.82% |
| long leg / short leg excess return a year | 0.22% / 0.69% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.08 | -0.08 | 0.03 | 0.07 | -0.06 | 0.19 | 0.04 | 0.13 | 0.09 | -0.02 | -0.07 | 0.09 | -0.10 | 0.04 | 0.09 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.98 | 0.63 | -6.87% | 7.48% | 59.4% |
| 2 | -2.59 | 0.41 | -3.58% | 3.90% | 30.9% |
| 5 | -1.63 | 0.42 | -2.29% | 2.64% | 20.9% |
| 10 | -0.99 | 0.51 | -1.42% | 1.90% | 15.1% |
| 20 | -0.52 | 0.58 | -0.76% | 1.37% | 10.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.21 | 0.12 | 0.15 | 0.13 | 0.13 | 0.13 | 0.09 | 0.13 | 0.09 | 0.05 | 0.08 | 0.11 | 0.06 | 0.11 | 0.11 | 0.10 | 0.19 | 0.20 | 0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.29 | 0.56 | -0.61 |
| 2013 | 0.72 | -1.68 | -2.91 |
| 2014 | 0.33 | 1.54 | 0.28 |
| 2015 | 0.00 | -0.49 | -1.63 |
| 2016 | 0.37 | 0.96 | -0.00 |
| 2017 | 0.37 | 1.18 | 0.07 |
| 2018 | 0.68 | 2.24 | 1.24 |
| 2019 | 0.43 | 0.02 | -0.99 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.45 | 0.21 |
