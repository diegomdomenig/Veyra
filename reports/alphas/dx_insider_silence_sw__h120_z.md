# dx_insider_silence_sw__h120_z

IN3 (silent routine sellers minus silent routine buyers, summed over h) with the event weight scaled by size rank: 0 for the 100 largest universe names, rising to 1 at rank 300 (catalogue section 4, interaction 1) [h=120, z].

Family D, catalogue idea IN3x4.1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0035 |
| IC information ratio, annualised | -0.94 |
| IC t-stat (Newey-West, 10 lags) | -2.71 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.24 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, best half-life | 0.43 |
| **Sharpe, net of 5 bps/side** | **0.09** |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.16% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.49% |
| long leg / short leg excess return a year | 1.49% / -0.74% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.07 | 0.01 | 0.04 | 0.02 | 0.06 | 0.03 | 0.07 | 0.16 | -0.04 | -0.10 | -0.23 | -0.05 | -0.22 | 0.09 | 0.11 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.45 | 0.08% | 0.48% | 3.8% |
| 2 | 0.09 | 0.45 | 0.15% | 0.40% | 3.2% |
| 5 | 0.09 | 0.43 | 0.16% | 0.35% | 2.8% |
| 10 | 0.06 | 0.38 | 0.10% | 0.32% | 2.5% |
| 20 | 0.00 | 0.31 | 0.01% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.35 | -0.37 | -0.37 | -0.36 | -0.35 | -0.33 | -0.32 | -0.31 | -0.32 | -0.31 | -0.30 | -0.29 | -0.30 | -0.30 | -0.27 | -0.28 | -0.26 | -0.24 | -0.25 | -0.27 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.33 | -1.19 | -1.50 |
| 2013 | -0.75 | -0.52 | -0.83 |
| 2014 | 0.18 | 2.93 | 2.55 |
| 2015 | -0.74 | 1.61 | 1.25 |
| 2016 | -0.41 | -0.32 | -0.64 |
| 2017 | -0.08 | 1.02 | 0.65 |
| 2018 | -0.40 | 1.45 | 1.12 |
| 2019 | -0.29 | -0.69 | -1.03 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.52 | -0.53 |
