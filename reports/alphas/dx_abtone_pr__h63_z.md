# dx_abtone_pr__h63_z

Abnormal release tone: minus the residual of the EX-99 earnings release's LM tone on ranks of SUE, revenue growth, the 63-session return and a loss dummy; held h sessions [h=63, z].

Family D, catalogue idea TX5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.56 |
| IC t-stat (Newey-West, 10 lags) | -1.55 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.33 |
| Sharpe, gross, best half-life | -0.14 |
| **Sharpe, net of 5 bps/side** | **-0.50** |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.72% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.36% |
| long leg / short leg excess return a year | 0.32% / -0.52% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 73% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.05 | -0.11 | 0.02 | -0.04 | -0.01 | -0.22 | -0.04 | -0.23 | 0.07 | 0.08 | 0.28 | 0.19 | 0.35 | -0.09 | 0.21 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.07 | -0.33 | -1.52% | 0.79% | 6.3% |
| 2 | -0.68 | -0.23 | -0.97% | 0.39% | 3.1% |
| 5 | -0.63 | -0.22 | -0.90% | 0.33% | 2.6% |
| 10 | -0.58 | -0.19 | -0.83% | 0.30% | 2.4% |
| 20 | -0.50 | -0.14 | -0.72% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.11 | -0.10 | -0.07 | -0.07 | -0.07 | -0.11 | -0.10 | -0.09 | -0.08 | -0.06 | -0.08 | -0.09 | -0.09 | -0.07 | -0.07 | -0.09 | -0.09 | -0.07 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.30 | 0.60 | 0.22 |
| 2013 | 0.06 | -0.16 | -0.56 |
| 2014 | 0.14 | 0.58 | 0.13 |
| 2015 | -0.53 | -1.04 | -1.34 |
| 2016 | 0.01 | 1.77 | 1.46 |
| 2017 | -0.69 | -2.07 | -2.46 |
| 2018 | -0.37 | -1.48 | -1.86 |
| 2019 | 0.05 | 0.37 | 0.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.14 | -0.14 |
