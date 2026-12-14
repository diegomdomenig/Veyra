# dx_rule201_trigger__h1_z

Rule 201 trigger: +1 for names whose 15:30 low is >= 10% below the previous close, -1 for near misses (8-10%), held 1 sessions [h=1, z].

Family D, catalogue idea S6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.65 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0214 / -1.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.52 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, best half-life | -0.38 |
| **Sharpe, net of 5 bps/side** | **-0.79** |
| Sharpe, net, traded one session later | -0.77 |
| Sharpe, net of the cost model ($100M) | -1.62 |
| annual return, net of 5 bps | -3.38% |
| daily turnover | 11.9% |
| cost-model cost a year | 5.10% |
| long leg / short leg excess return a year | -2.45% / 0.85% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 92% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.07 | -0.03 | 0.00 | 0.01 | -0.00 | -0.01 | -0.07 | 0.06 | 0.12 | 0.03 | 0.03 | 0.05 | 0.10 | -0.10 | 0.05 | -0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | 0.53 | -13.78% | 19.86% | 157.6% |
| 2 | -1.70 | -0.60 | -10.91% | 6.84% | 54.3% |
| 5 | -1.40 | -0.62 | -6.92% | 3.59% | 28.5% |
| 10 | -1.06 | -0.49 | -4.65% | 2.23% | 17.7% |
| 20 | -0.79 | -0.38 | -3.38% | 1.50% | 11.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.04 | -0.26 | 0.14 | -0.19 | -0.05 | -0.36 | 0.24 | 0.02 | 0.06 | 0.15 | 0.33 | 0.04 | 0.20 | 0.12 | -0.13 | 0.17 | -0.23 | 0.03 | 0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.23 | -1.25 | -1.80 |
| 2013 | 0.57 | -0.67 | -1.11 |
| 2014 | -0.31 | 1.08 | 0.62 |
| 2015 | 1.58 | -0.85 | -1.15 |
| 2016 | 1.26 | 0.92 | 0.41 |
| 2017 | 0.27 | -1.96 | -2.35 |
| 2018 | 0.01 | 0.80 | 0.36 |
| 2019 | 0.19 | -0.87 | -1.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.62 | 0.14 |
