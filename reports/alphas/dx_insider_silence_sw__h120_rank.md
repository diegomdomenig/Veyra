# dx_insider_silence_sw__h120_rank

IN3 (silent routine sellers minus silent routine buyers, summed over h) with the event weight scaled by size rank: 0 for the 100 largest universe names, rising to 1 at rank 300 (catalogue section 4, interaction 1) [h=120, rank].

Family D, catalogue idea IN3x4.1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0046 |
| IC information ratio, annualised | -1.25 |
| IC t-stat (Newey-West, 10 lags) | -3.78 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, best half-life | 0.39 |
| **Sharpe, net of 5 bps/side** | **0.02** |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year | 1.44% / -0.83% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.08 | 0.00 | 0.05 | 0.01 | 0.05 | 0.06 | 0.07 | 0.18 | -0.03 | -0.12 | -0.25 | -0.06 | -0.22 | 0.08 | 0.12 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.40 | -0.07% | 0.45% | 3.6% |
| 2 | -0.01 | 0.39 | -0.01% | 0.38% | 3.0% |
| 5 | 0.02 | 0.39 | 0.03% | 0.33% | 2.6% |
| 10 | -0.01 | 0.34 | -0.02% | 0.30% | 2.4% |
| 20 | -0.09 | 0.25 | -0.15% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.46 | -0.47 | -0.47 | -0.46 | -0.44 | -0.42 | -0.41 | -0.41 | -0.43 | -0.42 | -0.41 | -0.39 | -0.39 | -0.39 | -0.38 | -0.39 | -0.38 | -0.36 | -0.38 | -0.39 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.23 | -0.96 | -1.28 |
| 2013 | -0.75 | -0.61 | -0.97 |
| 2014 | -0.08 | 3.38 | 2.96 |
| 2015 | -1.02 | 1.50 | 1.09 |
| 2016 | -0.38 | -0.56 | -0.94 |
| 2017 | -0.03 | 0.45 | 0.03 |
| 2018 | -0.68 | 1.65 | 1.30 |
| 2019 | -0.55 | -0.96 | -1.34 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.62 | -0.59 |
