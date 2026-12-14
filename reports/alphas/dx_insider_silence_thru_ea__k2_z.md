# dx_insider_silence_thru_ea__k2_z

IN3 silence events held through the name's next earnings release and exited k sessions after it (at most 126 sessions) instead of a fixed window (catalogue section 4, interaction 15) [k=2, z].

Family D, catalogue idea IN3x4.15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0062 |
| IC information ratio, annualised | -1.22 |
| IC t-stat (Newey-West, 10 lags) | -3.69 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, best half-life | 0.65 |
| **Sharpe, net of 5 bps/side** | **0.28** |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year | 2.42% / -1.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | 0.01 | -0.01 | 0.04 | 0.07 | 0.01 | 0.06 | 0.11 | -0.05 | -0.09 | -0.18 | -0.03 | -0.18 | 0.06 | 0.07 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.64 | 0.01% | 1.20% | 9.5% |
| 2 | 0.07 | 0.59 | 0.16% | 0.86% | 6.9% |
| 5 | 0.14 | 0.59 | 0.28% | 0.68% | 5.4% |
| 10 | 0.24 | 0.65 | 0.47% | 0.53% | 4.2% |
| 20 | 0.28 | 0.65 | 0.51% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.62 | -0.66 | -0.59 | -0.61 | -0.62 | -0.70 | -0.66 | -0.68 | -0.67 | -0.69 | -0.65 | -0.62 | -0.60 | -0.55 | -0.49 | -0.47 | -0.49 | -0.47 | -0.50 | -0.50 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.31 | 0.31 | 0.02 |
| 2013 | -0.68 | -0.32 | -0.64 |
| 2014 | -1.05 | 2.17 | 1.72 |
| 2015 | -0.55 | 1.64 | 1.23 |
| 2016 | 0.06 | 0.58 | 0.19 |
| 2017 | -0.09 | 0.97 | 0.54 |
| 2018 | -0.97 | 1.01 | 0.64 |
| 2019 | -1.35 | -0.44 | -0.81 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.60 | -0.57 | -0.62 |
