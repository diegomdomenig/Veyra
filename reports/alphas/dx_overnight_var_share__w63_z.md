# dx_overnight_var_share__w63_z

Share of squared overnight log returns in the total over W sessions [W=63, z].

Family D, catalogue idea V7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.11 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, best half-life | 0.27 |
| **Sharpe, net of 5 bps/side** | **-0.10** |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year | 0.30% / 0.24% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.32 | -0.30 | -0.39 | 0.21 | -0.00 | 0.04 | -0.13 | 0.13 | -0.05 | 0.08 | 0.08 | -0.04 | 0.13 | -0.02 | -0.07 | 0.25 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | 0.05 | -1.27% | 1.12% | 8.9% |
| 2 | -0.40 | 0.10 | -0.74% | 0.66% | 5.2% |
| 5 | -0.29 | 0.15 | -0.52% | 0.53% | 4.2% |
| 10 | -0.17 | 0.23 | -0.31% | 0.46% | 3.7% |
| 20 | -0.10 | 0.27 | -0.18% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.12 | -0.10 | -0.07 | -0.07 | -0.09 | -0.06 | -0.07 | -0.05 | -0.05 | -0.05 | -0.07 | -0.06 | -0.05 | -0.05 | -0.01 | -0.01 | -0.02 | -0.02 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.19 | -0.13 | -0.51 |
| 2013 | -0.02 | 0.14 | -0.23 |
| 2014 | 0.15 | -0.18 | -0.56 |
| 2015 | 0.20 | 1.77 | 1.40 |
| 2016 | 0.14 | -0.24 | -0.57 |
| 2017 | -0.59 | -0.03 | -0.49 |
| 2018 | -0.66 | -0.23 | -0.59 |
| 2019 | -0.31 | 0.94 | 0.60 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.08 | -0.37 |
