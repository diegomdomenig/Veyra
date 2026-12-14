# dx_insider_silence_sw

IN3 (silent routine sellers minus silent routine buyers, summed over h) with the event weight scaled by size rank: 0 for the 100 largest universe names, rising to 1 at rank 300 (catalogue section 4, interaction 1) [h=60, rank].

Family D, catalogue idea IN3x4.1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0040 |
| IC information ratio, annualised | -0.90 |
| IC t-stat (Newey-West, 10 lags) | -2.71 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, best half-life | 0.83 |
| **Sharpe, net of 5 bps/side** | **0.46** |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.37 |
| annual return, net of 5 bps | 0.87% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year | 2.45% / -0.88% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.08 | 0.03 | 0.03 | 0.02 | 0.05 | 0.07 | 0.04 | 0.16 | -0.02 | -0.12 | -0.23 | -0.03 | -0.21 | 0.09 | 0.10 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.75 | 0.49% | 0.72% | 5.7% |
| 2 | 0.42 | 0.83 | 0.80% | 0.54% | 4.3% |
| 5 | 0.46 | 0.83 | 0.87% | 0.45% | 3.6% |
| 10 | 0.43 | 0.78 | 0.81% | 0.40% | 3.2% |
| 20 | 0.34 | 0.67 | 0.61% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.40 | -0.41 | -0.45 | -0.42 | -0.39 | -0.38 | -0.39 | -0.39 | -0.38 | -0.41 | -0.38 | -0.35 | -0.37 | -0.39 | -0.35 | -0.35 | -0.37 | -0.35 | -0.35 | -0.37 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.06 | 0.38 | 0.08 |
| 2013 | -0.45 | 0.06 | -0.28 |
| 2014 | 0.12 | 3.55 | 3.09 |
| 2015 | -0.92 | 1.67 | 1.26 |
| 2016 | -0.52 | -0.19 | -0.58 |
| 2017 | -0.05 | 0.97 | 0.57 |
| 2018 | -0.74 | 1.96 | 1.61 |
| 2019 | -0.70 | -1.03 | -1.40 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.52 | -0.61 |
