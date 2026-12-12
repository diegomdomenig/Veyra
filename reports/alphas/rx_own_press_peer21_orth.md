# rx_own_press_peer21_orth

13F holder-portfolio graph (active filers): holders' 21-session peer return, cross-sectionally orthogonalised to own 5/21-session and SIC2 21-session returns.

Family B, catalogue idea B12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 1.43 |
| IC t-stat (Newey-West, 10 lags) | 3.96 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.67 |
| Sharpe, gross, best half-life | 1.40 |
| **Sharpe, net of 5 bps/side** | **0.85** |
| Sharpe, net, traded one session later | 0.77 |
| Sharpe, net of the cost model ($100M) | 0.71 |
| annual return, net of 5 bps | 1.62% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year | 1.54% / 1.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.08 | 0.00 | 0.01 | 0.01 | -0.00 | 0.06 | 0.12 | -0.01 | -0.03 | 0.00 | -0.09 | -0.08 | -0.09 | 0.06 | 0.04 | 0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 1.67 | -0.93% | 3.96% | 31.4% |
| 2 | 0.38 | 1.44 | 0.73% | 1.80% | 14.3% |
| 5 | 0.63 | 1.43 | 1.20% | 1.29% | 10.2% |
| 10 | 0.77 | 1.44 | 1.47% | 1.02% | 8.1% |
| 20 | 0.85 | 1.40 | 1.62% | 0.80% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.42 | 0.33 | 0.30 | 0.28 | 0.27 | 0.23 | 0.28 | 0.29 | 0.26 | 0.26 | 0.26 | 0.25 | 0.29 | 0.29 | 0.28 | 0.21 | 0.22 | 0.18 | 0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.38 | 1.76 | 1.11 |
| 2013 | 0.96 | 1.86 | 1.15 |
| 2014 | 0.98 | 2.16 | 1.55 |
| 2015 | 0.08 | -0.13 | -0.70 |
| 2016 | 0.35 | 1.61 | 1.16 |
| 2017 | -0.15 | 1.54 | 0.97 |
| 2018 | 0.95 | 1.65 | 1.16 |
| 2019 | 0.44 | 1.03 | 0.52 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.58 | 0.49 |
