# dx_fda_approval_drift__h40_z

FDA approval drift: number of material approvals (original NDA/BLA, efficacy supplements) known in the last h sessions [h=40, z].

Family D, catalogue idea HC1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.07 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0039 / 0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.69 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, best half-life | 0.28 |
| **Sharpe, net of 5 bps/side** | **0.07** |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year | 1.51% / -0.65% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | 0.02 | 0.03 | 0.10 | -0.01 | -0.10 | 0.03 | -0.09 | 0.01 | 0.04 | 0.02 | 0.05 | 0.02 | -0.02 | 0.04 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.24 | -0.10% | 0.67% | 5.3% |
| 2 | 0.05 | 0.27 | 0.16% | 0.49% | 3.9% |
| 5 | 0.07 | 0.28 | 0.21% | 0.42% | 3.3% |
| 10 | 0.05 | 0.26 | 0.15% | 0.37% | 2.9% |
| 20 | 0.04 | 0.24 | 0.12% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.26 | -0.28 | -0.31 | -0.31 | -0.30 | -0.32 | -0.33 | -0.34 | -0.33 | -0.38 | -0.38 | -0.38 | -0.35 | -0.38 | -0.36 | -0.36 | -0.37 | -0.38 | -0.38 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.31 | 1.69 | 1.43 |
| 2013 | -0.14 | 0.18 | 0.01 |
| 2014 | -0.55 | -0.83 | -1.07 |
| 2015 | -1.01 | 0.78 | 0.54 |
| 2016 | 0.79 | 1.23 | 1.03 |
| 2017 | -0.55 | -0.79 | -1.00 |
| 2018 | -0.06 | 0.59 | 0.38 |
| 2019 | -0.11 | -0.44 | -0.64 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.52 | 0.03 | 0.05 |
