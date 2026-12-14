# dx_rule201_trigger__h4_z

Rule 201 trigger: +1 for names whose 15:30 low is >= 10% below the previous close, -1 for near misses (8-10%), held 4 sessions [h=4, z].

Family D, catalogue idea S6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.15 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0127 / -2.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.00 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, best half-life | -0.22 |
| **Sharpe, net of 5 bps/side** | **-0.66** |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -1.23 |
| annual return, net of 5 bps | -2.16% |
| daily turnover | 9.4% |
| cost-model cost a year | 3.07% |
| long leg / short leg excess return a year | -1.69% / 0.98% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.11 | -0.07 | 0.04 | -0.02 | -0.02 | -0.03 | -0.04 | 0.06 | 0.11 | 0.05 | 0.01 | 0.06 | 0.08 | -0.10 | 0.05 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.64 | -0.37 | -10.92% | 8.22% | 65.2% |
| 2 | -1.61 | -0.68 | -8.18% | 4.48% | 35.6% |
| 5 | -1.29 | -0.56 | -5.27% | 2.73% | 21.7% |
| 10 | -0.94 | -0.37 | -3.33% | 1.77% | 14.1% |
| 20 | -0.66 | -0.22 | -2.16% | 1.19% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.16 | -0.20 | -0.20 | -0.27 | -0.17 | -0.12 | 0.25 | 0.14 | 0.01 | -0.01 | 0.12 | 0.05 | -0.11 | -0.18 | -0.05 | -0.01 | -0.16 | 0.04 | 0.21 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.71 | -0.99 | -1.51 |
| 2013 | 0.05 | -0.83 | -1.27 |
| 2014 | 0.71 | 1.10 | 0.67 |
| 2015 | -0.05 | -0.52 | -0.94 |
| 2016 | -0.37 | 0.42 | -0.08 |
| 2017 | -0.04 | -0.97 | -1.39 |
| 2018 | -0.29 | 0.45 | 0.04 |
| 2019 | 0.97 | -0.63 | -1.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.09 | -0.06 |
