# dx_fda_approval_drift__h10_rank

FDA approval drift: number of material approvals (original NDA/BLA, efficacy supplements) known in the last h sessions [h=10, rank].

Family D, catalogue idea HC1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.09 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, best half-life | 0.12 |
| **Sharpe, net of 5 bps/side** | **-0.11** |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year | 0.82% / -0.49% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.03 | -0.00 | 0.03 | 0.13 | -0.03 | -0.13 | 0.03 | -0.12 | 0.02 | 0.06 | 0.02 | 0.08 | 0.03 | -0.04 | 0.06 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | -0.18 | -3.17% | 2.11% | 16.7% |
| 2 | -0.29 | 0.04 | -1.28% | 1.21% | 9.6% |
| 5 | -0.14 | 0.14 | -0.55% | 0.83% | 6.6% |
| 10 | -0.12 | 0.14 | -0.39% | 0.60% | 4.8% |
| 20 | -0.11 | 0.12 | -0.33% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.07 | -0.11 | -0.27 | -0.27 | -0.28 | -0.30 | -0.29 | -0.25 | -0.24 | -0.30 | -0.32 | -0.28 | -0.13 | -0.21 | -0.23 | -0.29 | -0.50 | -0.35 | -0.43 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.21 | 1.14 | 0.87 |
| 2013 | 0.43 | -0.10 | -0.29 |
| 2014 | -0.18 | -0.95 | -1.22 |
| 2015 | -0.66 | 0.50 | 0.25 |
| 2016 | 0.87 | 1.20 | 0.99 |
| 2017 | -0.11 | -1.30 | -1.55 |
| 2018 | -0.18 | 1.09 | 0.86 |
| 2019 | 0.17 | -0.68 | -0.91 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.40 | 0.18 |
