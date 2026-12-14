# dx_vwap_twap_rev__w10_z

POST-HOC: minus the mean (VWAP - TWAP) / (high - low) to 15:30 over W sessions [W=10, z].

Family D, catalogue idea M11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.67 |
| IC t-stat (Newey-West, 10 lags) | 4.47 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, best half-life | 0.51 |
| **Sharpe, net of 5 bps/side** | **-0.34** |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.49% |
| daily turnover | 7.9% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year | 0.11% / 0.70% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | -0.08 | 0.03 | 0.07 | -0.06 | 0.20 | 0.04 | 0.14 | 0.10 | -0.03 | -0.07 | 0.09 | -0.10 | 0.03 | 0.09 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.39 | 0.50 | -4.69% | 5.14% | 40.8% |
| 2 | -1.66 | 0.35 | -2.30% | 2.54% | 20.2% |
| 5 | -1.09 | 0.38 | -1.52% | 1.80% | 14.3% |
| 10 | -0.65 | 0.47 | -0.92% | 1.34% | 10.7% |
| 20 | -0.34 | 0.51 | -0.49% | 0.99% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.23 | 0.16 | 0.17 | 0.16 | 0.16 | 0.16 | 0.15 | 0.13 | 0.15 | 0.14 | 0.14 | 0.20 | 0.17 | 0.17 | 0.16 | 0.16 | 0.20 | 0.18 | 0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.37 | 0.67 | -0.23 |
| 2013 | 0.20 | -1.87 | -2.84 |
| 2014 | 0.59 | 1.46 | 0.46 |
| 2015 | -0.02 | -0.57 | -1.45 |
| 2016 | 0.21 | 1.00 | 0.25 |
| 2017 | 0.53 | 1.43 | 0.56 |
| 2018 | 0.86 | 1.68 | 0.92 |
| 2019 | 0.18 | 0.03 | -0.74 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.46 | 0.27 |
