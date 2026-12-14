# dx_insider_silence_thru_ea__k10_z

IN3 silence events held through the name's next earnings release and exited k sessions after it (at most 126 sessions) instead of a fixed window (catalogue section 4, interaction 15) [k=10, z].

Family D, catalogue idea IN3x4.15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0064 |
| IC information ratio, annualised | -1.32 |
| IC t-stat (Newey-West, 10 lags) | -4.01 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, best half-life | 0.65 |
| **Sharpe, net of 5 bps/side** | **0.28** |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | 2.28% / -1.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.06 | 0.01 | -0.00 | 0.04 | 0.06 | 0.00 | 0.07 | 0.11 | -0.04 | -0.09 | -0.19 | -0.03 | -0.18 | 0.06 | 0.07 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.64 | 0.06% | 0.94% | 7.4% |
| 2 | 0.07 | 0.57 | 0.13% | 0.72% | 5.7% |
| 5 | 0.15 | 0.60 | 0.28% | 0.59% | 4.7% |
| 10 | 0.26 | 0.67 | 0.47% | 0.47% | 3.7% |
| 20 | 0.28 | 0.65 | 0.48% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.64 | -0.68 | -0.65 | -0.67 | -0.68 | -0.68 | -0.67 | -0.63 | -0.62 | -0.60 | -0.56 | -0.52 | -0.51 | -0.47 | -0.45 | -0.43 | -0.44 | -0.46 | -0.49 | -0.50 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.37 | 0.28 | -0.02 |
| 2013 | -0.78 | -0.40 | -0.73 |
| 2014 | -0.98 | 2.26 | 1.80 |
| 2015 | -0.48 | 1.72 | 1.31 |
| 2016 | -0.35 | 0.47 | 0.08 |
| 2017 | -0.10 | 0.89 | 0.46 |
| 2018 | -0.98 | 1.22 | 0.85 |
| 2019 | -1.10 | -0.53 | -0.92 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.59 | -0.57 | -0.64 |
