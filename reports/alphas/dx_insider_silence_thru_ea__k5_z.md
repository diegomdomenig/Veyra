# dx_insider_silence_thru_ea__k5_z

IN3 silence events held through the name's next earnings release and exited k sessions after it (at most 126 sessions) instead of a fixed window (catalogue section 4, interaction 15) [k=5, z].

Family D, catalogue idea IN3x4.15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0056 |
| IC information ratio, annualised | -1.11 |
| IC t-stat (Newey-West, 10 lags) | -3.41 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.96 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, best half-life | 0.77 |
| **Sharpe, net of 5 bps/side** | **0.40** |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.35 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.50% |
| long leg / short leg excess return a year | 2.32% / -0.96% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | 0.01 | 0.00 | 0.02 | 0.06 | -0.00 | 0.06 | 0.10 | -0.04 | -0.08 | -0.19 | -0.01 | -0.18 | 0.06 | 0.07 | 0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.69 | 0.14% | 1.08% | 8.6% |
| 2 | 0.17 | 0.68 | 0.35% | 0.81% | 6.4% |
| 5 | 0.26 | 0.72 | 0.52% | 0.65% | 5.2% |
| 10 | 0.37 | 0.78 | 0.70% | 0.52% | 4.1% |
| 20 | 0.40 | 0.77 | 0.71% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.56 | -0.61 | -0.61 | -0.58 | -0.60 | -0.66 | -0.65 | -0.63 | -0.62 | -0.63 | -0.62 | -0.59 | -0.55 | -0.47 | -0.42 | -0.41 | -0.45 | -0.43 | -0.43 | -0.45 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.16 | 0.68 | 0.38 |
| 2013 | -0.55 | -0.28 | -0.61 |
| 2014 | -0.89 | 2.65 | 2.20 |
| 2015 | -0.63 | 1.73 | 1.33 |
| 2016 | -0.14 | 0.40 | 0.01 |
| 2017 | -0.05 | 0.71 | 0.30 |
| 2018 | -0.83 | 1.33 | 0.96 |
| 2019 | -1.20 | -0.50 | -0.88 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.48 | -0.58 | -0.54 |
