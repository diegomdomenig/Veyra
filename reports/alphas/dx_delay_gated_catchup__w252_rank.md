# dx_delay_gated_catchup__w252_rank

Conditioner K18: catch-up gap to the sector ETF today x (0.5 + rank of the SPY price delay over the previous W sessions) [W=252, rank].

Family D, catalogue idea K18; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.55 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, best half-life | 0.41 |
| **Sharpe, net of 5 bps/side** | **-1.25** |
| Sharpe, net, traded one session later | -1.53 |
| Sharpe, net of the cost model ($100M) | -2.11 |
| annual return, net of 5 bps | -2.84% |
| daily turnover | 27.9% |
| cost-model cost a year | 5.47% |
| long leg / short leg excess return a year | 0.54% / 0.39% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 93% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.24 | 0.07 | -0.14 | -0.02 | 0.18 | -0.25 | -0.45 | -0.07 | -0.17 | 0.09 | 0.19 | 0.07 | 0.17 | -0.03 | 0.35 | -1.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.20 | 0.40 | -15.71% | 16.13% | 128.0% |
| 2 | -4.38 | 0.76 | -8.62% | 9.88% | 78.4% |
| 5 | -2.53 | 0.85 | -5.23% | 6.73% | 53.4% |
| 10 | -1.70 | 0.68 | -3.65% | 4.87% | 38.7% |
| 20 | -1.25 | 0.41 | -2.84% | 3.52% | 27.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | -0.09 | 0.06 | -0.04 | -0.11 | -0.09 | 0.11 | 0.08 | 0.02 | -0.10 | 0.07 | 0.12 | -0.05 | -0.04 | -0.23 | -0.06 | 0.07 | 0.05 | -0.19 | -0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.15 | 1.65 | 0.09 |
| 2013 | -0.24 | 2.37 | 0.12 |
| 2014 | 0.44 | -0.22 | -1.95 |
| 2015 | 0.55 | -0.22 | -1.70 |
| 2016 | 0.38 | 1.01 | -0.47 |
| 2017 | -0.11 | -0.46 | -2.57 |
| 2018 | 0.30 | -0.90 | -2.39 |
| 2019 | 0.54 | 0.40 | -1.26 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.14 | 0.63 |
