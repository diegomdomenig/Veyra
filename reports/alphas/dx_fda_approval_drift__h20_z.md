# dx_fda_approval_drift__h20_z

FDA approval drift: number of material approvals (original NDA/BLA, efficacy supplements) known in the last h sessions [h=20, z].

Family D, catalogue idea HC1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.74 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.70 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, best half-life | 0.19 |
| **Sharpe, net of 5 bps/side** | **-0.06** |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 4.7% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year | 1.05% / -0.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | 0.00 | 0.03 | 0.09 | -0.02 | -0.11 | 0.03 | -0.09 | 0.01 | 0.06 | 0.04 | 0.05 | 0.03 | -0.04 | 0.04 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.25 | -0.43% | 1.16% | 9.2% |
| 2 | -0.07 | 0.21 | -0.25% | 0.77% | 6.1% |
| 5 | -0.06 | 0.19 | -0.20% | 0.60% | 4.7% |
| 10 | -0.08 | 0.16 | -0.24% | 0.48% | 3.8% |
| 20 | -0.07 | 0.15 | -0.20% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.21 | -0.25 | -0.27 | -0.25 | -0.25 | -0.28 | -0.33 | -0.32 | -0.31 | -0.31 | -0.33 | -0.37 | -0.35 | -0.36 | -0.35 | -0.36 | -0.36 | -0.38 | -0.40 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.57 | 0.66 | 0.38 |
| 2013 | 0.09 | 0.11 | -0.09 |
| 2014 | -0.52 | -1.33 | -1.62 |
| 2015 | -0.78 | 0.83 | 0.56 |
| 2016 | 0.87 | 1.43 | 1.21 |
| 2017 | -0.34 | -0.99 | -1.28 |
| 2018 | -0.13 | 0.81 | 0.55 |
| 2019 | -0.05 | -0.14 | -0.36 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | 0.05 | 0.04 |
