# dx_delay_gated_catchup__w63_rank

Conditioner K18: catch-up gap to the sector ETF today x (0.5 + rank of the SPY price delay over the previous W sessions) [W=63, rank].

Family D, catalogue idea K18; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 1.94 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, best half-life | 0.32 |
| **Sharpe, net of 5 bps/side** | **-1.36** |
| Sharpe, net, traded one session later | -1.51 |
| Sharpe, net of the cost model ($100M) | -2.28 |
| annual return, net of 5 bps | -3.06% |
| daily turnover | 28.0% |
| cost-model cost a year | 5.57% |
| long leg / short leg excess return a year | 0.29% / 0.43% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.26 | 0.10 | -0.13 | -0.03 | 0.16 | -0.29 | -0.49 | -0.09 | -0.17 | 0.08 | 0.17 | 0.06 | 0.18 | -0.01 | 0.39 | -2.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.76 | 0.53 | -15.46% | 16.15% | 128.2% |
| 2 | -4.21 | 0.78 | -8.60% | 9.95% | 79.0% |
| 5 | -2.49 | 0.83 | -5.27% | 6.77% | 53.7% |
| 10 | -1.74 | 0.63 | -3.77% | 4.90% | 38.9% |
| 20 | -1.36 | 0.32 | -3.06% | 3.53% | 28.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | -0.11 | 0.02 | -0.03 | -0.10 | -0.06 | 0.08 | 0.12 | 0.06 | -0.10 | 0.03 | 0.12 | -0.07 | -0.10 | -0.21 | -0.09 | 0.10 | 0.12 | -0.17 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.24 | 1.74 | 0.14 |
| 2013 | -0.10 | 2.04 | -0.18 |
| 2014 | 0.45 | -0.77 | -2.42 |
| 2015 | 0.75 | -0.14 | -1.59 |
| 2016 | 0.48 | 0.94 | -0.56 |
| 2017 | -0.00 | 0.08 | -2.04 |
| 2018 | 0.32 | -1.82 | -3.45 |
| 2019 | 0.54 | 0.88 | -0.84 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.21 | 0.73 |
