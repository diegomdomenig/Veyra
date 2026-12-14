# dx_rule201_trigger

Rule 201 trigger: +1 for names whose 15:30 low is >= 10% below the previous close, -1 for near misses (8-10%), held 2 sessions [h=2, rank].

Family D, catalogue idea S6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.71 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0290 / -3.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.20 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.43 |
| Sharpe, gross, best half-life | -0.43 |
| **Sharpe, net of 5 bps/side** | **-0.86** |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -1.56 |
| annual return, net of 5 bps | -3.23% |
| daily turnover | 10.9% |
| cost-model cost a year | 3.99% |
| long leg / short leg excess return a year | -2.18% / 0.59% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.08 | -0.03 | 0.02 | -0.01 | -0.01 | -0.01 | -0.06 | 0.06 | 0.11 | 0.05 | 0.02 | 0.05 | 0.09 | -0.11 | 0.05 | -1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.84 | -0.43 | -17.77% | 13.40% | 106.4% |
| 2 | -1.98 | -0.90 | -11.36% | 5.94% | 47.2% |
| 5 | -1.62 | -0.84 | -7.32% | 3.30% | 26.2% |
| 10 | -1.21 | -0.62 | -4.78% | 2.06% | 16.4% |
| 20 | -0.86 | -0.43 | -3.23% | 1.37% | 10.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | -0.15 | -0.05 | -0.09 | -0.35 | -0.32 | -0.16 | 0.12 | 0.05 | 0.12 | 0.26 | 0.30 | 0.07 | 0.11 | -0.07 | -0.03 | 0.12 | -0.16 | -0.02 | 0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.02 | -1.35 | -1.89 |
| 2013 | 0.24 | -0.95 | -1.38 |
| 2014 | -0.14 | 0.94 | 0.49 |
| 2015 | 1.26 | -0.74 | -1.13 |
| 2016 | 0.54 | 0.65 | 0.13 |
| 2017 | -0.64 | -1.72 | -2.11 |
| 2018 | 0.20 | 0.56 | 0.16 |
| 2019 | -0.11 | -0.96 | -1.40 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.28 | -0.03 |
