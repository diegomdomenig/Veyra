# dx_insider_silence_sw__h30_z

IN3 (silent routine sellers minus silent routine buyers, summed over h) with the event weight scaled by size rank: 0 for the 100 largest universe names, rising to 1 at rank 300 (catalogue section 4, interaction 1) [h=30, z].

Family D, catalogue idea IN3x4.1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0037 |
| IC information ratio, annualised | -0.73 |
| IC t-stat (Newey-West, 10 lags) | -2.22 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.57 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, best half-life | 0.79 |
| **Sharpe, net of 5 bps/side** | **0.46** |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.38 |
| annual return, net of 5 bps | 1.00% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year | 2.44% / -0.73% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | 0.01 | 0.02 | 0.01 | 0.06 | 0.03 | 0.04 | 0.13 | -0.02 | -0.09 | -0.22 | -0.03 | -0.21 | 0.09 | 0.09 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 0.57 | 0.32% | 1.03% | 8.2% |
| 2 | 0.15 | 0.57 | 0.41% | 0.88% | 7.0% |
| 5 | 0.25 | 0.65 | 0.63% | 0.73% | 5.8% |
| 10 | 0.39 | 0.75 | 0.91% | 0.58% | 4.6% |
| 20 | 0.46 | 0.79 | 1.00% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.37 | -0.41 | -0.38 | -0.37 | -0.37 | -0.39 | -0.35 | -0.33 | -0.34 | -0.36 | -0.32 | -0.30 | -0.30 | -0.28 | -0.25 | -0.22 | -0.19 | -0.17 | -0.18 | -0.20 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.13 | 0.18 | -0.09 |
| 2013 | -0.57 | -0.20 | -0.50 |
| 2014 | -0.45 | 3.36 | 2.95 |
| 2015 | -0.20 | 1.46 | 1.11 |
| 2016 | -0.74 | 0.43 | 0.10 |
| 2017 | 0.22 | 1.09 | 0.74 |
| 2018 | -0.54 | 1.83 | 1.49 |
| 2019 | -0.81 | -0.83 | -1.15 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.45 | -0.57 |
