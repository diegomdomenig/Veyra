# dx_feb_13g_dump__h21_z

13G stake changes: sum of percent-held changes (vs the filer's previous 13G, filers with <= 50 distinct 13G subjects so far) filed in the last 21 sessions [h=21, z].

Family D, catalogue idea O15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0065 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.14 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, best half-life | -0.04 |
| **Sharpe, net of 5 bps/side** | **-0.37** |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -1.69% |
| daily turnover | 10.1% |
| cost-model cost a year | 3.29% |
| long leg / short leg excess return a year | 0.21% / -0.34% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 70% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.02 | 0.01 | -0.02 | -0.01 | 0.04 | -0.14 | -0.01 | -0.06 | 0.05 | 0.02 | 0.05 | 0.02 | 0.08 | 0.01 | 0.03 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | -0.08 | -2.77% | 2.31% | 18.3% |
| 2 | -0.37 | -0.04 | -1.69% | 1.27% | 10.1% |
| 5 | -0.45 | -0.15 | -1.83% | 0.96% | 7.6% |
| 10 | -0.52 | -0.23 | -1.77% | 0.74% | 5.9% |
| 20 | -0.65 | -0.37 | -1.84% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.65 | 0.60 | 0.48 | 0.55 | 0.65 | 0.58 | 0.66 | 0.72 | 0.78 | 0.66 | 0.63 | 0.73 | 0.70 | 0.80 | 0.80 | 0.76 | 0.86 | 0.62 | 0.66 | 0.59 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.53 | 0.36 | -0.08 |
| 2013 | 0.10 | -1.08 | -1.56 |
| 2014 | 1.50 | -0.07 | -0.53 |
| 2015 | 1.20 | -0.34 | -0.64 |
| 2016 | -0.32 | -0.42 | -0.74 |
| 2017 | -0.44 | 0.81 | 0.39 |
| 2018 | -0.95 | 0.45 | 0.20 |
| 2019 | 1.01 | -0.13 | -0.33 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.86 | 0.47 | 0.43 |
