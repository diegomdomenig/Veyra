# dx_fda_approval_drift__h20_z

FDA approval drift: number of material approvals (original NDA/BLA, efficacy supplements) known in the last h sessions [h=20, z].

Family D, catalogue idea HC1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0179 |
| IC information ratio, annualised | -2.78 |
| IC t-stat (Newey-West, 10 lags) | -1.72 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, best half-life | -0.16 |
| **Sharpe, net of 5 bps/side** | **-0.30** |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.76% |
| daily turnover | 1.6% |
| cost-model cost a year | 0.26% |
| long leg / short leg excess return a year | -0.21% / -0.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 3% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.04 | 0.06 | 0.02 | 0.09 | 0.00 | 0.01 | 0.04 | 0.02 | -0.01 | -0.03 | -0.04 | 0.01 | -0.03 | 0.01 | 0.02 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | -0.24 | -0.28% | 0.16% | 1.3% |
| 2 | -0.34 | -0.19 | -0.87% | 0.21% | 1.7% |
| 5 | -0.30 | -0.16 | -0.78% | 0.20% | 1.6% |
| 10 | -0.30 | -0.16 | -0.76% | 0.20% | 1.6% |
| 20 | -0.30 | -0.16 | -0.75% | 0.20% | 1.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.79 | -1.56 | -0.29 | -0.94 | -2.03 | -2.07 | -2.93 | -1.27 | -2.02 | -1.74 | -0.30 | -2.39 | -1.56 | -2.10 | -1.93 | -2.94 | -1.64 | -3.04 | -2.76 | -1.89 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | 6.71 | 0.16 | 0.08 |
| 2015 | nan | 1.62 | 1.44 |
| 2016 | nan | -0.93 | -1.09 |
| 2017 | -1.52 | -2.42 | -2.62 |
| 2018 | -2.15 | 1.30 | 1.13 |
| 2019 | -3.12 | -0.85 | -1.04 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.36 | 0.80 | -1.03 |
