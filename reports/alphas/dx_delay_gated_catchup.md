# dx_delay_gated_catchup

Conditioner K18: catch-up gap to the sector ETF today x (0.5 + rank of the SPY price delay over the previous W sessions) [W=126, rank].

Family D, catalogue idea K18; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 1.50 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, best half-life | 0.45 |
| **Sharpe, net of 5 bps/side** | **-1.22** |
| Sharpe, net, traded one session later | -1.33 |
| Sharpe, net of the cost model ($100M) | -2.12 |
| annual return, net of 5 bps | -2.75% |
| daily turnover | 28.0% |
| cost-model cost a year | 5.53% |
| long leg / short leg excess return a year | 0.62% / 0.41% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.26 | 0.09 | -0.16 | -0.01 | 0.18 | -0.27 | -0.49 | -0.10 | -0.16 | 0.11 | 0.16 | 0.06 | 0.17 | -0.02 | 0.39 | -1.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.96 | 0.44 | -15.62% | 16.14% | 128.1% |
| 2 | -4.23 | 0.84 | -8.50% | 9.93% | 78.8% |
| 5 | -2.43 | 0.92 | -5.09% | 6.76% | 53.6% |
| 10 | -1.64 | 0.75 | -3.53% | 4.89% | 38.8% |
| 20 | -1.22 | 0.45 | -2.75% | 3.52% | 28.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | -0.02 | 0.01 | -0.03 | -0.10 | -0.07 | 0.08 | 0.10 | 0.05 | -0.07 | 0.07 | 0.10 | -0.06 | -0.07 | -0.22 | -0.07 | 0.11 | 0.05 | -0.19 | -0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.22 | 1.67 | 0.05 |
| 2013 | -0.28 | 2.89 | 0.63 |
| 2014 | 0.41 | -0.72 | -2.38 |
| 2015 | 0.66 | -0.25 | -1.68 |
| 2016 | 0.47 | 1.22 | -0.23 |
| 2017 | -0.14 | -0.34 | -2.50 |
| 2018 | 0.33 | -1.02 | -2.73 |
| 2019 | 0.49 | 0.60 | -1.04 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.15 | 0.66 |
