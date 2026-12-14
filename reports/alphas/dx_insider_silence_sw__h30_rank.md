# dx_insider_silence_sw__h30_rank

IN3 (silent routine sellers minus silent routine buyers, summed over h) with the event weight scaled by size rank: 0 for the 100 largest universe names, rising to 1 at rank 300 (catalogue section 4, interaction 1) [h=30, rank].

Family D, catalogue idea IN3x4.1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0045 |
| IC information ratio, annualised | -0.85 |
| IC t-stat (Newey-West, 10 lags) | -2.68 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, best half-life | 0.77 |
| **Sharpe, net of 5 bps/side** | **0.44** |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.37 |
| annual return, net of 5 bps | 0.92% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year | 2.35% / -0.74% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | 0.03 | 0.03 | 0.00 | 0.07 | 0.06 | 0.04 | 0.14 | -0.02 | -0.11 | -0.24 | -0.05 | -0.23 | 0.10 | 0.10 | 0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.56 | 0.21% | 1.02% | 8.1% |
| 2 | 0.11 | 0.55 | 0.27% | 0.88% | 7.0% |
| 5 | 0.22 | 0.63 | 0.52% | 0.73% | 5.8% |
| 10 | 0.37 | 0.74 | 0.82% | 0.58% | 4.6% |
| 20 | 0.44 | 0.77 | 0.92% | 0.45% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.45 | -0.45 | -0.42 | -0.40 | -0.39 | -0.43 | -0.38 | -0.35 | -0.35 | -0.38 | -0.33 | -0.30 | -0.32 | -0.32 | -0.28 | -0.24 | -0.24 | -0.21 | -0.23 | -0.23 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.06 | 0.19 | -0.09 |
| 2013 | -0.62 | -0.41 | -0.72 |
| 2014 | -0.46 | 3.62 | 3.21 |
| 2015 | -0.42 | 1.74 | 1.36 |
| 2016 | -0.67 | -0.15 | -0.48 |
| 2017 | 0.11 | 0.80 | 0.42 |
| 2018 | -0.68 | 2.20 | 1.87 |
| 2019 | -0.89 | -0.89 | -1.22 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.46 | -0.66 |
