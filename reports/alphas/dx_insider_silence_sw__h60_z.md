# dx_insider_silence_sw__h60_z

IN3 (silent routine sellers minus silent routine buyers, summed over h) with the event weight scaled by size rank: 0 for the 100 largest universe names, rising to 1 at rank 300 (catalogue section 4, interaction 1) [h=60, z].

Family D, catalogue idea IN3x4.1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0035 |
| IC information ratio, annualised | -0.81 |
| IC t-stat (Newey-West, 10 lags) | -2.39 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.09 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, best half-life | 0.81 |
| **Sharpe, net of 5 bps/side** | **0.46** |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | 0.36 |
| annual return, net of 5 bps | 0.93% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year | 2.44% / -0.80% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.06 | 0.01 | 0.02 | 0.02 | 0.04 | 0.03 | 0.04 | 0.15 | -0.03 | -0.08 | -0.21 | -0.02 | -0.20 | 0.08 | 0.08 | 0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.72 | 0.52% | 0.73% | 5.8% |
| 2 | 0.41 | 0.80 | 0.84% | 0.55% | 4.4% |
| 5 | 0.46 | 0.81 | 0.93% | 0.46% | 3.7% |
| 10 | 0.45 | 0.78 | 0.89% | 0.41% | 3.2% |
| 20 | 0.36 | 0.68 | 0.69% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.35 | -0.37 | -0.40 | -0.38 | -0.37 | -0.34 | -0.35 | -0.34 | -0.33 | -0.35 | -0.30 | -0.28 | -0.30 | -0.32 | -0.28 | -0.27 | -0.28 | -0.26 | -0.25 | -0.27 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.10 | 0.18 | -0.12 |
| 2013 | -0.70 | 0.26 | -0.05 |
| 2014 | 0.11 | 3.08 | 2.64 |
| 2015 | -0.72 | 1.44 | 1.06 |
| 2016 | -0.58 | 0.61 | 0.25 |
| 2017 | -0.18 | 1.45 | 1.07 |
| 2018 | -0.46 | 1.37 | 1.01 |
| 2019 | -0.35 | -1.00 | -1.35 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.47 | -0.59 |
