# dx_insider_silence_sw__h120_z

IN3 (silent routine sellers minus silent routine buyers, summed over h) with the event weight scaled by size rank: 0 for the 100 largest universe names, rising to 1 at rank 300 (catalogue section 4, interaction 1) [h=120, z].

Family D, catalogue idea IN3x4.1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0035 |
| IC information ratio, annualised | -0.97 |
| IC t-stat (Newey-West, 10 lags) | -2.75 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, best half-life | 0.25 |
| **Sharpe, net of 5 bps/side** | **-0.09** |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.48% |
| long leg / short leg excess return a year | 1.38% / -0.96% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.06 | 0.01 | 0.04 | 0.03 | 0.04 | 0.03 | 0.07 | 0.17 | -0.04 | -0.11 | -0.23 | -0.06 | -0.21 | 0.08 | 0.11 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.27 | -0.26% | 0.47% | 3.8% |
| 2 | -0.11 | 0.26 | -0.19% | 0.39% | 3.1% |
| 5 | -0.09 | 0.25 | -0.16% | 0.34% | 2.7% |
| 10 | -0.12 | 0.21 | -0.20% | 0.31% | 2.5% |
| 20 | -0.17 | 0.15 | -0.28% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.35 | -0.37 | -0.37 | -0.37 | -0.36 | -0.34 | -0.33 | -0.32 | -0.33 | -0.33 | -0.31 | -0.30 | -0.31 | -0.30 | -0.28 | -0.28 | -0.26 | -0.24 | -0.26 | -0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.27 | -1.52 | -1.84 |
| 2013 | -0.86 | -0.59 | -0.91 |
| 2014 | 0.25 | 2.37 | 1.96 |
| 2015 | -0.66 | 1.46 | 1.09 |
| 2016 | -0.44 | -0.25 | -0.58 |
| 2017 | -0.04 | 1.10 | 0.73 |
| 2018 | -0.52 | 1.03 | 0.69 |
| 2019 | -0.28 | -0.68 | -1.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.54 | -0.53 |
