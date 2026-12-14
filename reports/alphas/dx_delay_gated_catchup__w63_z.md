# dx_delay_gated_catchup__w63_z

Conditioner K18: catch-up gap to the sector ETF today x (0.5 + rank of the SPY price delay over the previous W sessions) [W=63, z].

Family D, catalogue idea K18; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 2.38 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, best half-life | 0.24 |
| **Sharpe, net of 5 bps/side** | **-1.04** |
| Sharpe, net, traded one session later | -1.14 |
| Sharpe, net of the cost model ($100M) | -2.10 |
| annual return, net of 5 bps | -2.86% |
| daily turnover | 25.9% |
| cost-model cost a year | 6.17% |
| long leg / short leg excess return a year | -0.08% / 0.73% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.26 | 0.12 | -0.15 | -0.04 | 0.16 | -0.26 | -0.49 | -0.08 | -0.15 | 0.08 | 0.16 | 0.03 | 0.17 | -0.02 | 0.38 | -1.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.72 | 0.58 | -16.48% | 17.66% | 140.2% |
| 2 | -3.13 | 0.65 | -8.11% | 9.55% | 75.8% |
| 5 | -1.80 | 0.70 | -4.72% | 6.30% | 50.0% |
| 10 | -1.26 | 0.53 | -3.37% | 4.52% | 35.9% |
| 20 | -1.04 | 0.24 | -2.86% | 3.26% | 25.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | -0.12 | 0.01 | -0.01 | -0.04 | -0.00 | 0.08 | 0.17 | 0.11 | -0.04 | 0.00 | 0.11 | -0.03 | -0.08 | -0.14 | -0.07 | 0.13 | 0.20 | -0.22 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.24 | 1.51 | 0.24 |
| 2013 | 0.12 | 1.71 | 0.09 |
| 2014 | 0.53 | -0.95 | -2.17 |
| 2015 | 0.71 | -0.12 | -1.14 |
| 2016 | 0.40 | 0.63 | -0.51 |
| 2017 | 0.03 | 0.28 | -1.34 |
| 2018 | 0.42 | -1.66 | -2.98 |
| 2019 | 0.46 | 0.95 | -0.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.25 | 0.73 |
