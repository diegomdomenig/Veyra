# dx_rule201_trigger__h2_z

Rule 201 trigger: +1 for names whose 15:30 low is >= 10% below the previous close, -1 for near misses (8-10%), held 2 sessions [h=2, z].

Family D, catalogue idea S6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.74 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0291 / -3.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.19 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.42 |
| Sharpe, gross, best half-life | -0.44 |
| **Sharpe, net of 5 bps/side** | **-0.87** |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -1.55 |
| annual return, net of 5 bps | -3.26% |
| daily turnover | 10.8% |
| cost-model cost a year | 3.97% |
| long leg / short leg excess return a year | -2.23% / 0.59% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.08 | -0.04 | 0.02 | -0.00 | -0.01 | -0.02 | -0.06 | 0.06 | 0.11 | 0.05 | 0.02 | 0.06 | 0.09 | -0.11 | 0.05 | -1.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.83 | -0.42 | -17.72% | 13.40% | 106.4% |
| 2 | -1.98 | -0.90 | -11.29% | 5.90% | 46.8% |
| 5 | -1.62 | -0.84 | -7.29% | 3.27% | 26.0% |
| 10 | -1.21 | -0.63 | -4.78% | 2.05% | 16.2% |
| 20 | -0.87 | -0.44 | -3.26% | 1.36% | 10.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | -0.15 | -0.06 | -0.09 | -0.35 | -0.32 | -0.16 | 0.12 | 0.06 | 0.12 | 0.26 | 0.30 | 0.07 | 0.12 | -0.07 | -0.04 | 0.13 | -0.16 | -0.03 | 0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.03 | -1.35 | -1.88 |
| 2013 | 0.25 | -0.92 | -1.35 |
| 2014 | -0.12 | 0.95 | 0.50 |
| 2015 | 1.27 | -0.77 | -1.14 |
| 2016 | 0.54 | 0.63 | 0.10 |
| 2017 | -0.60 | -1.73 | -2.12 |
| 2018 | 0.21 | 0.55 | 0.15 |
| 2019 | -0.11 | -0.96 | -1.39 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.28 | -0.02 |
