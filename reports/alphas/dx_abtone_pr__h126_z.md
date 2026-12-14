# dx_abtone_pr__h126_z

Abnormal release tone: minus the residual of the EX-99 earnings release's LM tone on ranks of SUE, revenue growth, the 63-session return and a loss dummy; held h sessions [h=126, z].

Family D, catalogue idea TX5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.47 |
| IC t-stat (Newey-West, 10 lags) | -1.29 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, best half-life | -0.13 |
| **Sharpe, net of 5 bps/side** | **-0.49** |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.36% |
| long leg / short leg excess return a year | 0.29% / -0.49% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 76% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.05 | -0.11 | 0.02 | -0.04 | -0.01 | -0.21 | -0.04 | -0.22 | 0.07 | 0.08 | 0.28 | 0.19 | 0.36 | -0.08 | 0.21 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | -0.28 | -1.21% | 0.55% | 4.4% |
| 2 | -0.65 | -0.21 | -0.93% | 0.38% | 3.0% |
| 5 | -0.61 | -0.20 | -0.87% | 0.33% | 2.6% |
| 10 | -0.56 | -0.18 | -0.81% | 0.30% | 2.4% |
| 20 | -0.49 | -0.13 | -0.71% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.10 | -0.10 | -0.08 | -0.07 | -0.08 | -0.09 | -0.10 | -0.08 | -0.08 | -0.06 | -0.07 | -0.08 | -0.06 | -0.06 | -0.06 | -0.07 | -0.07 | -0.07 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.29 | 0.60 | 0.22 |
| 2013 | 0.08 | -0.08 | -0.48 |
| 2014 | 0.15 | 0.47 | 0.02 |
| 2015 | -0.45 | -0.96 | -1.26 |
| 2016 | 0.02 | 1.74 | 1.43 |
| 2017 | -0.65 | -2.00 | -2.37 |
| 2018 | -0.29 | -1.48 | -1.86 |
| 2019 | 0.01 | 0.34 | -0.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.14 | -0.12 |
