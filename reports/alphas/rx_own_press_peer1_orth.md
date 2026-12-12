# rx_own_press_peer1_orth

13F holder-portfolio graph (active filers): holders' 1-session peer return, cross-sectionally orthogonalised to own 1/5-session and SIC2 5-session returns.

Family B, catalogue idea B12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 1.59 |
| IC t-stat (Newey-West, 10 lags) | 3.97 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.25 |
| Sharpe, gross, best half-life | 1.55 |
| **Sharpe, net of 5 bps/side** | **-0.22** |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -1.25 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 26.9% |
| cost-model cost a year | 5.50% |
| long leg / short leg excess return a year | 1.49% / 1.68% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.13 | 0.03 | -0.01 | 0.05 | 0.02 | 0.16 | 0.14 | 0.08 | -0.05 | -0.10 | -0.15 | -0.13 | -0.13 | 0.08 | 0.08 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.59 | 1.25 | -14.67% | 16.82% | 133.5% |
| 2 | -3.77 | 1.22 | -7.66% | 9.89% | 78.5% |
| 5 | -1.95 | 1.38 | -4.03% | 6.63% | 52.6% |
| 10 | -0.92 | 1.50 | -1.90% | 4.75% | 37.7% |
| 20 | -0.22 | 1.55 | -0.45% | 3.39% | 26.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.17 | 0.03 | -0.06 | 0.06 | 0.14 | 0.07 | 0.06 | 0.06 | 0.13 | -0.00 | -0.08 | 0.06 | 0.21 | 0.18 | 0.10 | 0.01 | 0.12 | 0.13 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.12 | 1.69 | -0.33 |
| 2013 | 0.61 | 1.87 | -0.70 |
| 2014 | 1.55 | 2.78 | 0.83 |
| 2015 | 0.55 | 1.46 | -0.17 |
| 2016 | -0.21 | 0.26 | -1.54 |
| 2017 | -0.16 | 0.65 | -1.01 |
| 2018 | 0.50 | 1.90 | 0.39 |
| 2019 | 1.32 | 2.19 | 0.65 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.54 | 0.64 |
