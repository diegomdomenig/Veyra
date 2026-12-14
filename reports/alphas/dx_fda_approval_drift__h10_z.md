# dx_fda_approval_drift__h10_z

FDA approval drift: number of material approvals (original NDA/BLA, efficacy supplements) known in the last h sessions [h=10, z].

Family D, catalogue idea HC1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.1182 |
| IC information ratio, annualised | -83.35 |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, best half-life | -0.10 |
| **Sharpe, net of 5 bps/side** | **-0.15** |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 0.2% |
| cost-model cost a year | 0.03% |
| long leg / short leg excess return a year | -0.03% / -0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 0% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.02 | 0.04 | 0.01 | -0.03 | -0.01 | 0.01 | -0.00 | -0.03 | 0.03 | -0.00 | 0.01 | 0.00 | -0.01 | 0.03 | 0.01 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | -0.06 | -0.02% | 0.01% | 0.1% |
| 2 | -0.15 | -0.10 | -0.11% | 0.02% | 0.2% |
| 5 | -0.15 | -0.10 | -0.11% | 0.02% | 0.2% |
| 10 | -0.15 | -0.10 | -0.11% | 0.02% | 0.2% |
| 20 | -0.15 | -0.10 | -0.11% | 0.02% | 0.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -11.82 | -7.81 | 10.67 | 6.11 | -7.44 | -4.23 | -7.59 | 0.54 | 0.70 | -1.53 | -1.13 | -10.30 | 0.87 | 1.59 | -2.26 | 12.68 | 6.32 | -0.10 | -3.13 | -1.55 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | nan | n/a | n/a |
| 2015 | nan | n/a | n/a |
| 2016 | nan | n/a | n/a |
| 2017 | nan | n/a | n/a |
| 2018 | nan | n/a | n/a |
| 2019 | -11.82 | -0.28 | -0.43 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -16.61 | 4.27 | 0.12 |
