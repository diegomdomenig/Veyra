# dx_insider_silence_sw__h60_z

IN3 (silent routine sellers minus silent routine buyers, summed over h) with the event weight scaled by size rank: 0 for the 100 largest universe names, rising to 1 at rank 300 (catalogue section 4, interaction 1) [h=60, z].

Family D, catalogue idea IN3x4.1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0034 |
| IC information ratio, annualised | -0.81 |
| IC t-stat (Newey-West, 10 lags) | -2.38 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, best half-life | 0.72 |
| **Sharpe, net of 5 bps/side** | **0.37** |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year | 2.51% / -1.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.06 | 0.02 | 0.02 | 0.03 | 0.04 | 0.05 | 0.04 | 0.16 | -0.03 | -0.09 | -0.20 | -0.03 | -0.20 | 0.08 | 0.08 | 0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.62 | 0.31% | 0.72% | 5.7% |
| 2 | 0.32 | 0.71 | 0.64% | 0.54% | 4.3% |
| 5 | 0.37 | 0.72 | 0.75% | 0.45% | 3.6% |
| 10 | 0.37 | 0.70 | 0.72% | 0.40% | 3.2% |
| 20 | 0.28 | 0.60 | 0.53% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.34 | -0.37 | -0.40 | -0.39 | -0.37 | -0.36 | -0.35 | -0.33 | -0.32 | -0.33 | -0.30 | -0.28 | -0.30 | -0.32 | -0.27 | -0.27 | -0.26 | -0.25 | -0.24 | -0.26 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.07 | -0.01 | -0.30 |
| 2013 | -0.73 | 0.15 | -0.16 |
| 2014 | 0.20 | 2.80 | 2.34 |
| 2015 | -0.60 | 1.33 | 0.94 |
| 2016 | -0.54 | 0.51 | 0.15 |
| 2017 | -0.17 | 1.54 | 1.15 |
| 2018 | -0.58 | 1.49 | 1.13 |
| 2019 | -0.41 | -1.00 | -1.34 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.47 | -0.59 |
