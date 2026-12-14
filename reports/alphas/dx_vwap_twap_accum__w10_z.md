# dx_vwap_twap_accum__w10_z

Mean of (VWAP - TWAP) / (high - low) to 15:30 over W sessions (volume concentrated at high prices = accumulation) [W=10, z].

Family D, catalogue idea M11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0037 |
| IC information ratio, annualised | -1.67 |
| IC t-stat (Newey-West, 10 lags) | -4.47 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.50 |
| Sharpe, gross, best half-life | -0.51 |
| **Sharpe, net of 5 bps/side** | **-1.37** |
| Sharpe, net, traded one session later | -1.30 |
| Sharpe, net of the cost model ($100M) | -1.56 |
| annual return, net of 5 bps | -2.00% |
| daily turnover | 7.9% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year | -0.70% / -0.11% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.07 | 0.08 | -0.03 | -0.07 | 0.06 | -0.20 | -0.04 | -0.14 | -0.10 | 0.03 | 0.07 | -0.09 | 0.10 | -0.03 | 0.09 | -1.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.40 | -0.50 | -6.09% | 5.14% | 40.8% |
| 2 | -2.36 | -0.35 | -3.29% | 2.54% | 20.2% |
| 5 | -1.85 | -0.38 | -2.58% | 1.80% | 14.3% |
| 10 | -1.59 | -0.47 | -2.26% | 1.34% | 10.7% |
| 20 | -1.37 | -0.51 | -2.00% | 0.99% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.37 | -0.23 | -0.16 | -0.17 | -0.16 | -0.16 | -0.16 | -0.15 | -0.13 | -0.15 | -0.14 | -0.14 | -0.20 | -0.17 | -0.17 | -0.16 | -0.16 | -0.20 | -0.18 | -0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.37 | -0.67 | -1.57 |
| 2013 | -0.20 | 1.87 | 0.89 |
| 2014 | -0.59 | -1.46 | -2.47 |
| 2015 | 0.02 | 0.57 | -0.32 |
| 2016 | -0.21 | -1.00 | -1.75 |
| 2017 | -0.53 | -1.43 | -2.31 |
| 2018 | -0.86 | -1.68 | -2.44 |
| 2019 | -0.18 | -0.03 | -0.81 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | -0.46 | -0.27 |
