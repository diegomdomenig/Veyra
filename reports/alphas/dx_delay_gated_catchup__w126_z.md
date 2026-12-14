# dx_delay_gated_catchup__w126_z

Conditioner K18: catch-up gap to the sector ETF today x (0.5 + rank of the SPY price delay over the previous W sessions) [W=126, z].

Family D, catalogue idea K18; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 1.53 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, best half-life | 0.48 |
| **Sharpe, net of 5 bps/side** | **-0.79** |
| Sharpe, net, traded one session later | -0.89 |
| Sharpe, net of the cost model ($100M) | -1.83 |
| annual return, net of 5 bps | -2.19% |
| daily turnover | 26.0% |
| cost-model cost a year | 6.14% |
| long leg / short leg excess return a year | 0.70% / 0.64% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.26 | 0.10 | -0.18 | -0.02 | 0.17 | -0.25 | -0.49 | -0.09 | -0.15 | 0.11 | 0.16 | 0.02 | 0.17 | -0.03 | 0.38 | -1.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.05 | 0.40 | -16.93% | 17.64% | 140.0% |
| 2 | -3.11 | 0.74 | -7.90% | 9.52% | 75.6% |
| 5 | -1.66 | 0.85 | -4.32% | 6.30% | 50.0% |
| 10 | -1.07 | 0.72 | -2.84% | 4.52% | 35.9% |
| 20 | -0.79 | 0.48 | -2.19% | 3.27% | 26.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | -0.02 | 0.02 | -0.03 | -0.03 | -0.03 | 0.07 | 0.15 | 0.10 | 0.02 | 0.05 | 0.08 | 0.00 | -0.06 | -0.16 | -0.05 | 0.16 | 0.13 | -0.24 | -0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.26 | 1.49 | 0.18 |
| 2013 | -0.09 | 2.45 | 0.77 |
| 2014 | 0.41 | -0.72 | -1.93 |
| 2015 | 0.64 | -0.28 | -1.29 |
| 2016 | 0.25 | 0.88 | -0.19 |
| 2017 | -0.12 | 0.09 | -1.56 |
| 2018 | 0.40 | -0.19 | -1.61 |
| 2019 | 0.35 | 0.74 | -0.57 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.17 | 0.56 |
