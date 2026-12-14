# dx_constraining_lang__h252_z

Constraining language: minus the change in the constraining-word share of 10-K Item 7 against the previous 10-K, top leverage quintile only; held h sessions [h=252, z].

Family D, catalogue idea TX12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -0.58 |
| IC t-stat (Newey-West, 10 lags) | -1.45 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.44 |
| Sharpe, gross, best half-life | -0.44 |
| **Sharpe, net of 5 bps/side** | **-0.67** |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -2.39% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year | 0.74% / -2.30% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 12% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | -0.04 | 0.03 | -0.02 | -0.04 | 0.00 | -0.01 | 0.03 | 0.05 | 0.02 | 0.01 | 0.02 | 0.02 | 0.02 | 0.01 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | -0.44 | -2.39% | 0.58% | 4.6% |
| 2 | -0.97 | -0.75 | -2.71% | 0.36% | 2.8% |
| 5 | -1.02 | -0.81 | -2.87% | 0.33% | 2.6% |
| 10 | -1.06 | -0.86 | -2.96% | 0.32% | 2.5% |
| 20 | -1.07 | -0.87 | -2.99% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.29 | -0.32 | -0.33 | -0.36 | -0.34 | -0.35 | -0.34 | -0.35 | -0.32 | -0.32 | -0.30 | -0.31 | -0.27 | -0.25 | -0.30 | -0.32 | -0.31 | -0.33 | -0.29 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.38 | 0.86 | 0.63 |
| 2013 | -0.15 | -1.05 | -1.33 |
| 2014 | 0.46 | 1.04 | 0.78 |
| 2015 | -1.39 | -1.49 | -1.68 |
| 2016 | -0.32 | -1.43 | -1.64 |
| 2017 | -0.07 | 0.36 | 0.12 |
| 2018 | -0.67 | -0.14 | -0.40 |
| 2019 | -0.74 | -1.24 | -1.48 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | 2.94 |
