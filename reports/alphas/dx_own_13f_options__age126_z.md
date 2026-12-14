# dx_own_13f_options__age126_z

Disclosed 13F options of active filers: (call notional - naked put notional) over market cap, used for 126 sessions after the quarter's snapshot [age=126, z].

Family D, catalogue idea O4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.74 |
| IC t-stat (Newey-West, 10 lags) | -2.28 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, best half-life | 0.32 |
| **Sharpe, net of 5 bps/side** | **0.04** |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year | -0.44% / 1.15% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.03 | 0.09 | -0.08 | -0.05 | 0.15 | -0.15 | -0.08 | -0.07 | -0.02 | 0.03 | 0.06 | -0.10 | 0.09 | 0.01 | 0.09 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.06 | -0.59% | 0.47% | 3.7% |
| 2 | -0.23 | 0.09 | -0.49% | 0.43% | 3.4% |
| 5 | -0.15 | 0.15 | -0.33% | 0.40% | 3.2% |
| 10 | -0.05 | 0.24 | -0.11% | 0.37% | 3.0% |
| 20 | 0.04 | 0.32 | 0.10% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.22 | -0.24 | -0.23 | -0.23 | -0.23 | -0.22 | -0.23 | -0.22 | -0.22 | -0.21 | -0.20 | -0.17 | -0.16 | -0.16 | -0.15 | -0.17 | -0.17 | -0.19 | -0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.07 | -1.02 | -1.28 |
| 2013 | 0.11 | 2.31 | 1.99 |
| 2014 | -0.08 | 0.29 | 0.01 |
| 2015 | -0.50 | -0.90 | -1.17 |
| 2016 | 0.00 | 0.66 | 0.39 |
| 2017 | -0.35 | 0.38 | 0.03 |
| 2018 | -0.53 | -1.82 | -2.07 |
| 2019 | -0.18 | 2.92 | 2.67 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.17 | -0.39 |
