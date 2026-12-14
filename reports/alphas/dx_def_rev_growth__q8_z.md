# dx_def_rev_growth__q8_z

Deferred-revenue growth: (change in current + non-current deferred revenue / contract liabilities over q quarters) / TTM revenue, minus TTM revenue growth over the same q quarters; comparisons straddling 2018-01-01 (ASC 606) dropped [q=8, z].

Family D, catalogue idea FN2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0045 |
| IC information ratio, annualised | -0.88 |
| IC t-stat (Newey-West, 10 lags) | -2.38 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.32 |
| Sharpe, gross, best half-life | -0.15 |
| **Sharpe, net of 5 bps/side** | **-0.29** |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -1.23% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year | 1.55% / -2.13% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 24% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | -0.17 | 0.13 | -0.08 | -0.20 | -0.19 | 0.03 | -0.19 | 0.13 | 0.09 | 0.21 | 0.20 | 0.23 | -0.32 | 0.24 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | -0.32 | -2.77% | 0.58% | 4.6% |
| 2 | -0.34 | -0.19 | -1.48% | 0.40% | 3.2% |
| 5 | -0.31 | -0.16 | -1.33% | 0.37% | 3.0% |
| 10 | -0.30 | -0.15 | -1.27% | 0.36% | 2.9% |
| 20 | -0.29 | -0.15 | -1.23% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.45 | -0.43 | -0.37 | -0.37 | -0.36 | -0.34 | -0.35 | -0.32 | -0.27 | -0.29 | -0.29 | -0.27 | -0.28 | -0.33 | -0.35 | -0.34 | -0.39 | -0.34 | -0.36 | -0.38 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.18 | -0.10 | -0.26 |
| 2013 | 0.80 | 0.77 | 0.61 |
| 2014 | -0.57 | -0.49 | -0.63 |
| 2015 | -0.92 | -0.47 | -0.60 |
| 2016 | 0.48 | 0.96 | 0.84 |
| 2017 | -1.32 | 0.75 | 0.59 |
| 2018 | -1.61 | -1.48 | -1.64 |
| 2019 | nan | -1.22 | -1.34 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.18 | -0.29 | -0.00 |
